"""Reference delivery must leave the accepted captures and comparison data intact."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from PIL import Image


SKILL = Path(__file__).resolve().parents[1] / "skills" / "mobile-screenshots"
EXPORT = SKILL / "scripts" / "export_webp.py"
LIBRARY = SKILL / "scripts" / "library.py"


def command(*args, success=True):
    result = subprocess.run([sys.executable, "-B", *args], text=True, capture_output=True)
    if (result.returncode == 0) != success:
        raise AssertionError(result.stderr or result.stdout)


def snapshot(folder):
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest()
            for f in folder.rglob("*") if f.is_file()}


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.src = self.root / "approved"
        self.src.mkdir()
        self.file = self.src / "example.png"
        self.image = Image.new("RGBA", (256, 512), "#152943")
        self.image.paste((240, 150, 8, 190), (20, 34, 199, 99))
        self.image.putpixel((0, 0), (42, 23, 5, 0))
        self.write_png()

    def write_png(self):
        self.image.save(self.file, compress_level=0)

    def test_formats(self):
        for flag, mode, quality in [((), "lossy", 92), (("--quality", "80"), "lossy", 80),
                                    (("--lossless",), "lossless", None), (("--png",), "png", None)]:
            dest = self.root / f"{mode}-{quality}"
            command(EXPORT, self.src, dest, "--png-folder", "--confirmed", *flag)
            manifest = json.loads((dest / "references.json").read_bytes())
            self.assertEqual(manifest["quality"], quality)
            item = manifest["images"]["example"]
            self.assertEqual(item["mode"], mode)
            data = dest / item["image"]
            self.assertEqual(item["sha256"], hashlib.sha256(data.read_bytes()).hexdigest())
            if mode == "png":
                self.assertEqual(data.read_bytes(), self.file.read_bytes())
            else:
                self.assertLess(data.stat().st_size, self.file.stat().st_size)
            with Image.open(data) as result:
                decoded = result.convert("RGBA")
                self.assertEqual(decoded.size, self.image.size)
                self.assertEqual(decoded.getchannel("A").tobytes(), self.image.getchannel("A").tobytes())
                if mode != "lossy":
                    self.assertEqual(decoded.tobytes(), self.image.tobytes())

    def test_rejects_unconfirmed_invalid_or_existing_destination(self):
        dest = self.root / "gallery"
        for flags in [(), ("--confirmed", "--quality", "0"), ("--confirmed", "--png", "--lossless")]:
            command(EXPORT, self.src, dest, "--png-folder", *flags, success=False)
            self.assertFalse(dest.exists())
        dest.mkdir()
        command(EXPORT, self.src, dest, "--confirmed", "--png-folder", success=False)
        self.file.write_bytes(b"broken")
        command(EXPORT, self.src, self.root / "failed", "--confirmed", "--png-folder", success=False)
        self.assertFalse((self.root / "failed").exists())

    def test_fallback(self):
        checker = Image.new("RGB", (32, 32))
        checker.putdata([(255, 0, 0) if (x+y) % 2 else (0, 255, 0)
                         for y in range(32) for x in range(32)])
        checker.save(self.file)
        dest = self.root / "small"
        command(EXPORT, self.src, dest, "--confirmed", "--png-folder", "--quality", "100")
        item = json.loads((dest / "references.json").read_bytes())["images"]["example"]
        self.assertLessEqual(item["bytes"], item["source_bytes"])
        self.assertEqual(item["mode"], "png")
        self.assertEqual(self.file.read_bytes(), (dest / item["image"]).read_bytes())

    def test_only_complete_verified_runs_and_original_diffs(self):
        plan = json.loads((SKILL / "assets" / "plan.example.json").read_bytes())
        plan["profile"].update(width=256, height=512)
        plan["approved"] = True
        plan["cases"] = plan["cases"][:1]
        config = self.root / "plan.json"
        config.write_text(json.dumps(plan), encoding="utf8")
        baseline = self.root / "before"
        current = self.root / "after"
        dest = self.root / "bundle"
        for run in (baseline, current):
            command(LIBRARY, "start", config, run)
            command(EXPORT, run, dest, "--confirmed", success=False)
            if run == current:
                self.image.putpixel((100, 300), (22, 41, 67, 255))
                self.write_png()
            command(LIBRARY, "accept", config, run, "--id", plan["cases"][0]["id"],
                    "--png", self.file, "--note", "Synthetic test")
        original = snapshot(current), snapshot(baseline)
        for mode in [(), ("--lossless",), ("--png",)]:
            output = self.root / ("bundle-" + (mode[0] if mode else "default"))
            command(EXPORT, current, output, "--confirmed", "--baseline", baseline, *mode)
            row = json.loads((output / "coverage.json").read_bytes())["cases"][0]
            self.assertEqual(row["comparison"], "1 pixel changed")
            self.assertTrue((output / row["diff"]).exists())
            self.assertIn(row["image"], (output / "index.html").read_text(encoding="utf8"))
            self.assertEqual((snapshot(current), snapshot(baseline)), original)
        next((current / "images").glob("*.png")).write_bytes(b"changed")
        command(EXPORT, current, dest, "--confirmed", success=False)
        self.assertFalse(dest.exists())
