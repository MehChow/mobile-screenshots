# Portable tools

Resolve paths relative to the extracted skill directory and quote absolute paths when working elsewhere. Use Python 3.10+ (or python3 / py -3 on the host). The host probe, plan check, ledger status and report without pixel comparison use the standard library. Accepting PNGs and comparing pixels need Pillow. Check with `python -c "from PIL import Image, ImageChops"`. If needed and authorized, create an isolated environment outside source and use its interpreter with `-m pip install Pillow`. Use the project's equivalents if preferable. These scripts perform no installs or device operations.

## Plan and start

Run `python scripts/doctor.py "/path/to/app"` to read top-level project hints and check the host. Use [environment](environment.md) for the remaining live checks. For example, a missing local iOS tool on an Android job is irrelevant.

Copy [plan.example.json](../assets/plan.example.json) into a private work directory when using this ledger. Replace every example value. Set the app ID, actual dev build and reproducible source fingerprint including dirty inputs. Include the fixture digest, actual OS, device profile, exact PNG dimensions in pixels, language, theme and rendering settings. Use one plan per configuration and orientation. Use an additional case field for any variant, selector, source owner or recovery detail. IDs must be stable lowercase letters, digits or hyphens starting with a letter or digit, up to 96 characters. Methods are navigation, deep-link, staged and manual. Record actual journey results separately.

Set `approved` to true only after coverage agreement or explicit delegation. For scoped runs create a filtered copy before starting. Preserve a copy of each approved plan. Example commands below assume the skill directory as current directory and an existing private work directory represented by WORK. Substitute actual absolute paths for WORK. Run them serially.

```text
python scripts/library.py check WORK/plan.json
python scripts/library.py start WORK/plan.json WORK/run-01
python scripts/library.py status WORK/plan.json WORK/run-01
```

## Drive and record

Use the pending list from status as a queue. Avoid re-reading the full set of files after each frame. For every pending ID, let the selected driver reach and verify the state, capture a fresh PNG outside the run directory, inspect it, then call accept. Provide the actual non-sensitive observation as evidence. Use block for a failed or unsafe case with its reason. A later successful accept can resolve that blocker. Replace the examples with observed outcomes.

```text
python scripts/library.py accept WORK/plan.json WORK/run-01 --id browse-ready --png WORK/fresh.png --note "Browse selected, Featured and a book tile visible"
python scripts/library.py block WORK/plan.json WORK/run-01 --id search-offline --note "Offline fixture unavailable, restore the test service"
python scripts/library.py report WORK/plan.json WORK/run-01
```

For resume, independently recompute the current inputs and compare them with the plan, then run status against the same directory. It checks the saved plan and all accepted file hashes. Restart changed work in a new directory. Never start over in an existing directory or hand-edit the ledger. One writer per run. The tool cannot infer if a file came from the correct screen or whether a user agreed.

## Export confirmed references

Review the final screenshots before using `--confirmed`. This flag records that the caller has confirmed the images. It is separate from plan approval. Check [Pillow WebP support](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#webp) with `python -c "from PIL import features; print(features.check('webp'))"`. Keep the PNG gallery available if WebP is unavailable.

Run one of these from the skill directory with absolute paths. Choose a fresh destination outside the source and baseline. The parent directory must exist.

```text
python scripts/export_webp.py WORK/run-01 WORK/references --confirmed
python scripts/export_webp.py WORK/run-01 WORK/lossless --confirmed --lossless
python scripts/export_webp.py WORK/run-01 WORK/originals --confirmed --png
python scripts/export_webp.py WORK/approved-pngs WORK/design-assets --confirmed --png-folder
```

- **Complete run** — Verify every original against its checkpoint. Export a standalone index.html, coverage.json, images and references.json. Pass an original run as `--baseline` to include difference masks computed from the PNGs.
- **Other runners** — Use `--png-folder` with a flat, curated folder of confirmed PNGs only. This exports images and references.json. It cannot verify an external ledger. Exclude thumbnails, diff masks and private captures.
- **Quality** — Default to WebP quality 92. Use `--quality N` for another lossy setting from 1 to 100, `--lossless` for pixel-verified WebP or `--png` for byte-identical PNGs. Choose only one option. Quality 100 still uses lossy compression. Inspect small type, colored icons, one-pixel dividers and gradients at native size.

The exporter retains full dimensions and checks alpha and embedded ICC profiles. It keeps a PNG in the bundle when WebP would be as large or larger. Use the per-ID paths, format, hashes and byte counts in references.json. Report actual image savings, including any PNG fallbacks. The original run is still required for resume and future baselines. Deliver the whole reference folder so its links work offline.

## Compare

```text
python scripts/library.py report WORK/plan-02.json WORK/run-02 --baseline WORK/run-01
```

Report writes index.html, coverage.json and a white-on-black changed-pixel mask for each pixel difference. View the HTML locally alongside its images directory. Only compare on a new run, pointing the baseline flag at the previous run. Baseline-only means outside this selection until confirmed retired. Comparisons require matching app ID, profile and case definition. Every differing RGBA pixel counts once. No thresholds are hidden. Duplicates use decoded RGBA hashes. Recheck visual identity even if hashes match.

A report exits 2 for a partial inventory, 0 for fully captured IDs and 1 on operational errors. A complete report can still have visual differences and unverified transitions. Run status to list unresolved work. To transfer an interrupted run, use the [session handoff](sessions.md) and the existing plan and run directory on the same host. Keep notes free of personal details. Local outputs include all plan fields.
