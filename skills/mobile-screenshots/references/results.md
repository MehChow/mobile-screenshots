# Review and delivery

Use the existing runner's reports when available. Otherwise see [tools](tools.md). Keep raw images, test inputs, logs and HTML local, outside tracked source by default. Inspect the final outputs for personal data, notifications, account names, device addresses, fixtures containing network names and other sensitive details. Never publish to a shared file, host or repository unless the user requested that destination.

## Import existing images

For a folder of already captured images without a ledger, work from copies. Establish the intended inventory from the user or existing manifest before counting coverage. Map each file to its exact case and profile, check ambiguous matches visually, and keep missing entries pending. Use a separate plan and new run directory for each set. Use the manual method when the navigation path is unknown. Label imported evidence and any missing provenance explicitly. Do not invent a build, source revision or fixture match. If provenance is insufficient for regression claims, limit the report to visual observations and disclose the uncertainty.

## Acceptance

- Reconcile exact approved IDs and variants against valid files. Report captured, pending, blocked and corrupted entries separately by flow. Count navigated, deep-linked, staged and manual evidence separately. Give individual reasons and next actions for incomplete states.
- Review a contact sheet for misplaced screens. Inspect at full scale on small text, gestures, cutouts, scroll endpoints, keyboards, dialogs, errors, unusual duplicates and differences. Report the actual extent of visual inspection. Same pixels may be appropriate for different paths. Verify each path independently before accepting a duplicate.
- For comparisons, match stable IDs and compatible profiles. Compare fixture hashes, fonts, renderer, OS, scale, theme, dimensions and locale. Review changed setup or expected-state definitions. Separate added, missing, incomparable and changed images. Inspect the actual differences, including subtle shifts. Keep raw evidence and document masks or thresholds. Avoid dismissing spinners or time changes without confirming their source. For a new baseline, repeat representative states or a full pass to quantify drift when feasible.
- Deliver the local gallery and machine-readable report, scope and exclusions, successful and unverified journeys, comparison summary and the smallest recovery or refresh instruction. Never promote a baseline implicitly.

## Optional editable gallery

When the user asks for OpenPencil, use the available OpenPencil MCP tools and the specified editable file. Confirm the intended document and page from live metadata. Respect other pages, selections and unsaved work. If editing is unavailable, deliver the local gallery and a mapping plan and describe the missing capability. Do not report a design edit.

1. Read the app's glossary, journey definitions and source owners. Create a clearly labeled reference page for a new gallery or update the requested existing page. Keep previous reviewed versions unless replacement was requested.
2. Start with the user goal, vocabulary, entry points and a map of first visits, returning users and exits. Mark the build, device profile, languages, staged data and exclusions. Identify where the current visual design lives.
3. Use named groups for journey, phase and step. Place a compact behavior note beside each row of states with triggers, validation, cancellation, next destinations and source pointers. Align equivalent steps across related journeys. Add a dialog directory, cross-flow lookup and transition checklist where helpful.
4. For confirmed images, read the paths from [the reference export](tools.md#export-confirmed-references). Use OpenPencil MCP `set_image_fill` with the encoded bytes and `FIT` when available. When using WebP, test one first. Some versions reject WebP in `figma.createImage`. Use the original PNG if the available tool cannot store or render WebP. Keep one fill per screenshot and preserve aspect ratio. Record document, page, row, layer, stable source ID, original hash and embedded hash in a local index. On refresh match by ID, retain unchanged nodes and flag retired states for review.
5. Inspect the hierarchy and export the overview and representative sections at readable size. Check image fills, counts, searchability, clipping and unintended changes to other pages. Save through the authorized editor and verify persistence. Distinguish a written checklist from executed tests.
6. If reducing an existing file, preserve an untouched copy and compare the saved file sizes. Verify the reopened image fills and inspect the saved assets for re-encoding or retained PNGs. Report measured document savings separately from image savings. Never remove an asset still used elsewhere.
