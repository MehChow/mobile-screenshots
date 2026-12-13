"""Single-writer local ledger for externally driven mobile UI captures."""
import argparse
from collections import Counter, defaultdict
import hashlib
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def save(path, data):
    write(path, (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fields(obj, keys):
    for key in keys.split():
        require(isinstance(obj.get(key), str) and obj[key].strip(), "Missing text field " + key)


def validate(plan):
    fields(plan, "app build source")
    profile = plan["profile"]
    fields(profile, "platform device os locale theme fixtures")
    for key in ("width", "height"):
        require(type(profile[key]) is int and profile[key] > 0, "Invalid " + key)
    require(isinstance(plan["cases"], list) and plan["cases"], "Plan has no cases")
    cases = {}
    for case in plan["cases"]:
        fields(case, "id flow method action expect")
        key = case["id"]
        require(re.fullmatch("[a-z0-9][a-z0-9-]{0,95}", key) and key not in cases,
                "Invalid or duplicate case ID " + key)
        require(case["method"] in ("navigation", "staged", "deep-link", "manual"), "Unknown method")
        cases[key] = case
    return cases


def decode(raw, profile):
    from PIL import Image
    with Image.open(io.BytesIO(raw)) as src:
        require(src.format == "PNG" and not getattr(src, "is_animated", False), "Expected a single PNG")
        require(src.size == (profile["width"], profile["height"]), "Unexpected dimensions")
        src.verify()
    with Image.open(io.BytesIO(raw)) as src:
        image = src.convert("RGBA")
    require(any(a != b for a, b in image.getextrema()[:3]) and image.getextrema()[3][1] > 0,
            "Blank or fully transparent capture")
    return image


def image_path(root, key):
    return root / "images" / ("shot-" + key + ".png")


def read_run(root, verify_files=True):
    state = load(root / "run.json")
    cases = validate(state["plan"])
    require(state["plan"].get("approved") is True, "Unapproved plan")
    require(set(state["results"]) <= set(cases), "Unexpected result IDs")
    for key, item in state["results"].items():
        require(item["status"] in ("blocked", "captured"), "Unknown status")
        if verify_files and item["status"] == "captured":
            path = image_path(root, key)
            require(path.is_file() and digest(path.read_bytes()) == item["sha256"],
                    "Missing or changed checkpoint " + key + ". Restore the original or start a new run.")
    return state, cases


def compare(current, baseline, root, other, key, output):
    from PIL import ImageChops
    if key not in baseline["cases"]:
        return "added"
    if baseline["results"].get(key, {}).get("status") != "captured":
        return "no reference"
    old, new = baseline["plan"], current["plan"]
    if (old["app"], old["profile"]) != (new["app"], new["profile"]):
        return "incompatible profile"
    if baseline["cases"][key] != current["cases"][key]:
        return "case changed"
    def pixels(folder):
        return decode(image_path(folder, key).read_bytes(), new["profile"])
    delta = ImageChops.difference(pixels(root), pixels(other))
    mask = delta.getchannel("A")
    for channel in "RGB":
        mask = ImageChops.lighter(mask, delta.getchannel(channel))
    count = mask.width * mask.height - mask.histogram()[0]
    if not count:
        return "identical"
    path = output / ("diff-" + key + ".png")
    data = io.BytesIO()
    mask.point([0] + [255] * 255).save(data, format="PNG")
    write(path, data.getvalue())
    return "1 pixel changed" if count == 1 else f"{count} pixels changed"


def report(root, state, other, *, output=None, references=None):
    from html import escape
    output = output or root
    baseline = None
    if other:
        require(root.resolve() != other.resolve(), "Select a different baseline")
        baseline, baseline_cases = read_run(other)
        baseline["cases"] = baseline_cases
    totals, methods, hashes = Counter(), Counter(), defaultdict(list)
    rows, cards = [], []
    for key, case in state["cases"].items():
        result = state["results"].get(key, {"status": "pending"})
        status = result["status"]
        totals[status] += 1
        row = {**case, "result": result}
        photo, diff, change = "", "", ""
        if status == "captured":
            methods[case["method"]] += 1
            hashes[result["pixels"]].append(key)
            src = image_path(root, key).relative_to(root).as_posix()
            if references is not None:
                row["reference"] = references["images"][key]
                src = row["reference"]["image"]
            row["image"] = src
            photo = f'<a href="{src}"><img loading="lazy" alt="{key}" src="{src}"></a>'
            if baseline:
                change = compare(state, baseline, root, other, key, output)
                row["comparison"] = change
                if change.endswith(("pixel changed", "pixels changed")):
                    row["diff"] = "diff-" + key + ".png"
                    diff = f'<a href="{row["diff"]}">View changed pixels</a>'
        rows.append(row)
        label = escape(case["flow"] + " / " + case["method"])
        observed = escape(result.get("note", ""))
        cards.append(f'<article><small>{label}</small><h2>{key}</h2><b>{status} {change}</b>'
                     f'<p>{escape(case["expect"])}</p>{photo}<p>{observed}</p>{diff}</article>')
    summary = {"baseline_build": baseline["plan"]["build"] if baseline else None,
               "app": state["plan"]["app"], "build": state["plan"]["build"],
               "profile": state["plan"]["profile"], "total": len(rows), "counts": dict(totals),
               "captured_by_method": dict(methods),
               "duplicates": [ids for ids in hashes.values() if len(ids) > 1],
               "baseline_only": sorted(set(baseline["cases"]) - set(state["cases"])) if baseline else [],
               "cases": rows}
    save(output / "coverage.json", summary)
    template = (Path(__file__).resolve().parent.parent / "assets" / "gallery.html").read_text(encoding="utf-8")
    title = escape(state["plan"]["app"] + " · " + state["plan"]["build"])
    caption = f'{totals["captured"]} / {len(rows)} captured · {totals["blocked"]} blocked · {totals["pending"]} pending'
    if baseline:
        caption += " · Compared with " + escape(baseline["plan"]["build"])
    if references is not None:
        counts = references["counts"]
        if "lossy" in counts:
            caption += f' · WebP quality {references["quality"]}'
        if "lossless" in counts:
            caption += " · Lossless WebP"
        if "png" in counts:
            caption += f' · {counts["png"]} original PNGs'
        if baseline:
            caption += " · Differences measured on original PNGs"
    html = template.replace("@@SUMMARY@@", caption).replace("@@CARDS@@", "".join(cards)).replace("@@TITLE@@", title)
    write(output / "index.html", html.encode())
    print(caption)
    return 0 if totals["captured"] == len(rows) else 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "start", "status", "accept", "block", "report"])
    parser.add_argument("plan", type=Path)
    parser.add_argument("run", type=Path, nargs="?")
    parser.add_argument("--id")
    parser.add_argument("--png", type=Path)
    parser.add_argument("--note")
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    require(not args.baseline or args.action == "report", "Only report accepts --baseline")
    plan, root = load(args.plan), args.run
    cases = validate(plan)
    if args.action == "check":
        print(json.dumps({"total": len(cases), "by_flow": dict(Counter(c["flow"] for c in cases.values())),
                          "approved": plan.get("approved") is True}))
        return 0
    require(root, "Supply a run directory")
    if args.action == "start":
        require(plan.get("approved") is True, "Record scope approval before starting")
        root.mkdir(parents=True, exist_ok=False)
        (root / "images").mkdir()
        save(root / "run.json", {"plan": plan, "results": {}, "attempts": []})
        return 0
    # Hash the entire set on resume and delivery, not after each frame.
    state, _ = read_run(root, verify_files=args.action in ("status", "report"))
    require(state["plan"] == plan, "Run inputs differ. Use a fresh run.")
    results = state["results"]
    if args.action == "status":
        print(json.dumps({"pending": [k for k in cases if k not in results],
                          "blocked": {k: v["note"] for k,v in results.items() if v["status"] == "blocked"},
                          "captured": sum(v["status"] == "captured" for v in results.values())}, indent=2))
        return 0
    if args.action == "report":
        state["cases"] = cases
        return report(root, state, args.baseline)
    key = args.id
    require(key in cases, "Unknown case ID")
    require(not args.png or args.action == "accept", "Only accept takes a PNG")
    require(args.note and args.note.strip(), "Supply an observed assertion or blocker with --note")
    require(results.get(key, {}).get("status") != "captured", "Preserve accepted evidence. Use a new run.")
    item = {"status": "blocked", "note": args.note}
    if args.action == "accept":
        require(args.png, "Supply a verified capture with --png")
        raw = args.png.read_bytes()
        image = decode(raw, plan["profile"])
        item.update(status="captured", sha256=digest(raw), pixels=digest(image.tobytes()))
        write(image_path(root, key), raw)
    results[key] = item
    state["attempts"].append({"id": key, **item})
    save(root / "run.json", state)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except ImportError as exc:
        sys.exit("PNG operations require Pillow in this Python environment. " + str(exc))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit("Capture ledger error: " + str(exc))
