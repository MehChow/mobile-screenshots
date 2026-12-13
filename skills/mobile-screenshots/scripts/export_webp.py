"""Export confirmed screenshots as WebP (quality 92 by default), lossless WebP or PNG."""
import argparse
from collections import Counter
from io import BytesIO
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from library import digest, image_path, read_run, report, require, save


def convert(path, destination, mode, quality, expected=None):
    from PIL import Image

    raw = path.read_bytes()
    original_hash = digest(raw)
    require(expected is None or original_hash == expected, f"Changed capture: {path.name}")
    with Image.open(BytesIO(raw)) as source:
        require(source.format == "PNG" and not source.is_animated, f"Expected one PNG: {path.name}")
        size = source.size
        if mode == "png":
            source.verify()
            data = raw
        else:
            require(source.getexif().get(274, 1) == 1, f"Normalize orientation first: {path.name}")
            data = encode_webp(source, mode == "lossless", quality)
    if len(data) >= len(raw):
        data, mode = raw, "png"
    name = path.name if mode == "png" else path.with_suffix(".webp").name
    target = destination / "images" / name
    with target.open("xb") as out:
        out.write(data)
    return {"image": target.relative_to(destination).as_posix(), "mode": mode,
            "width": size[0], "height": size[1], "source_sha256": original_hash,
            "sha256": digest(data), "source_bytes": len(raw), "bytes": len(data)}


def encode_webp(source, lossless, quality):
    from PIL import Image

    rgba = source.convert("RGBA")
    profile = source.info.get("icc_profile", b"")
    encoded = BytesIO()
    rgba.save(encoded, "WEBP", lossless=lossless, quality=90 if lossless else quality,
              method=4, exact=True, icc_profile=profile)
    data = encoded.getvalue()
    with Image.open(BytesIO(data)) as check:
        require(check.format == "WEBP" and check.size == rgba.size, "WebP geometry mismatch")
        require(check.info.get("icc_profile", b"") == profile, "Color profile mismatch")
        decoded = check.convert("RGBA")
        if lossless:
            require(decoded.tobytes() == rgba.tobytes(), "Lossless pixel mismatch")
        else:
            require(decoded.getchannel("A").tobytes() == rgba.getchannel("A").tobytes(),
                    "Alpha mismatch")
    return data


def export(args):
    from PIL import features
    mode = "png" if args.png else "lossless" if args.lossless else "lossy"
    quality = args.quality if mode == "lossy" else None
    require(args.png or features.check("webp"), "Install Pillow with WebP support or select --png")
    root = args.source.resolve(strict=True)
    dest = args.destination.resolve()
    require(root.is_dir() and not dest.exists() and root not in dest.parents,
            "Use a new output directory outside the input directory")
    require(dest.parent.is_dir(), "Create the output parent first")
    if args.png_folder:
        require(not args.baseline, "A baseline requires a capture ledger")
        require(not (root / "run.json").exists(), "Use ledger mode for a run directory")
        files = sorted(p for p in root.iterdir() if p.suffix.lower() == ".png")
        require(files and all(p.is_file() and not p.is_symlink() for p in files),
                "Supply a flat folder of confirmed PNG files")
        shots = [(p.stem, p, None) for p in files]
    else:
        state, cases = read_run(root)
        require(all(state["results"].get(k, {}).get("status") == "captured" for k in cases),
                "Resolve pending and blocked cases before exporting a run")
        state["cases"] = cases
        shots = [(k, image_path(root, k), state["results"][k]["sha256"]) for k in cases]
        if args.baseline:
            require(args.baseline.resolve() not in dest.parents, "Keep exports outside the baseline")
    require(len({key.casefold() for key, _, _ in shots}) == len(shots), "Duplicate image names")
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "bundle"
        (stage / "images").mkdir(parents=True)
        items = {key: convert(path, stage, mode, quality, sha) for key, path, sha in shots}
        before = sum(item["source_bytes"] for item in items.values())
        after = sum(item["bytes"] for item in items.values())
        manifest = {"confirmed": True, "requested": mode, "quality": quality, "source_bytes": before,
                    "bytes": after, "counts": dict(Counter(r["mode"] for r in items.values())),
                    "images": items}
        save(stage / "references.json", manifest)
        if not args.png_folder:
            report(root, state, args.baseline, output=stage, references=manifest)
        stage.rename(dest)
    print(f"{len(items)} references: {before:,} -> {after:,} bytes "
          f"({1 - after / before:.1%} saved). {manifest['counts']}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Verified run directory or flat PNG folder")
    parser.add_argument("destination", type=Path, help="New folder for the portable references")
    parser.add_argument("--confirmed", action="store_true", required=True,
                        help="The final set has been reviewed and confirmed")
    parser.add_argument("--png-folder", action="store_true", help="Export a curated folder without a ledger")
    formats = parser.add_mutually_exclusive_group()
    formats.add_argument("--quality", type=int, default=92, help="WebP quality 1-100 (default 92)")
    formats.add_argument("--lossless", action="store_true", help="Verify lossless WebP pixel for pixel")
    formats.add_argument("--png", action="store_true", help="Copy original PNGs byte for byte")
    parser.add_argument("--baseline", type=Path, help="Compare original PNGs with this run")
    args = parser.parse_args()
    if not 1 <= args.quality <= 100:
        parser.error("--quality must be between 1 and 100")
    try:
        export(args)
    except (OSError, KeyError, ValueError, ImportError, TypeError, AttributeError, SyntaxError) as exc:
        parser.exit(1, f"Reference export failed: {exc}\n")


if __name__ == "__main__":
    main()
