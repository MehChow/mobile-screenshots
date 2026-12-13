---
name: mobile-screenshots
description: Plans, captures and compares repeatable Android and iOS app screenshot libraries. Use for device readiness, screen and dialog coverage, development captures, interrupted runs, offline galleries, WebP reference exports or OpenPencil flow references. For a single screenshot use the existing device tool.
---

# Mobile Screenshots

Use the tools available in the current agent session. Keep run data independent of the agent, model and skill installation directory. For installation, a long run or switching agents, see [session guidance](references/sessions.md).

Treat the following as conversational intents. Resolve helper paths relative to this skill. Follow the target project's instructions, reuse its working runner, fixtures and stable IDs, and honor any no-edit or planning-only scope. Keep the installed skill independent of app code and outputs.

## Decide what to do

- **Doctor** — Read [environment](references/environment.md). Run only relevant checks. Return evidence, blockers and exact next steps. Stop before installing or capturing for a diagnosis-only request.
- **Setup / plan / audit** — Read [coverage](references/coverage.md). Inspect the app and its existing inventory. For a first setup include doctor. For an audit show additions, removals, gaps and impacted journeys. Stop at the proposal when the user only asked to plan or audit.
- **Capture / refresh / resume / goal** — Reuse an approved plan or agree on one below. Check readiness. Read [capture](references/capture.md) and the applicable platform notes in [environment](references/environment.md). Limit a refresh to requested IDs or flows. A resume uses the original selection and inputs.
- **Compare / gallery / export** — Work offline from existing runs when possible. Use [results](references/results.md) for visual review and optional OpenPencil delivery. Avoid starting a device or recapturing unless requested.

## Choose the available tools

Check which terminal, device CLI, MCP, local image viewer and interaction tools are available on the host that can reach the device. A remote session may have the source without the phone. For a local device job, confirm connectivity from that host. Use an authorized CLI if an equivalent MCP tool is unavailable, or the reverse. Prefer direct app and image evidence. If no image viewer is available, generate the private gallery, state the visual review gap and request review where needed. Respect the active sandbox. Request only a specific missing permission when it blocks progress.

## Agree on scope before the first full run

Present a compact, app-specific table of journeys, meaningful states, variants, proposed counts, fixtures, exclusions and unknowns. Distinguish real navigation, staged states and manual checkpoints. Ask whether to accept, narrow, expand or edit that coverage, using interactive choices if available. Otherwise ask in chat with numbered options and a recommended default. In a non-interactive session without authorization, return the proposed scope and unresolved questions before capture. Ask for missing decisions together, including any necessary device choice or permission to modify a project. Honor an already specified scope or explicit delegation. Silence does not approve a pending choice. While waiting, continue independent read-only work.

Keep approved preferences with the project or in the requested external workspace. Reuse them on refresh. Surface material changes as a delta. Never silently expand a subset or shrink the approved denominator. Offer a small pilot for a new setup. Pause for visual approval only when requested or when a consequential choice remains.

## After screenshot review

Once the user confirms the final screenshots or delegates final review, export a separate [reference set](references/tools.md#export-confirmed-references) for gallery delivery and OpenPencil. Coverage approval only authorizes the planned scope. Use WebP quality 92 by default. Honor requests for lossless WebP or original PNG and remember the choice for refreshes. Inspect fine text and colored edges. Keep the original PNGs for resume and pixel comparisons. Skip conversion for diagnosis or comparison alone.

## Run boundaries

Use an explicitly identified development or test build with isolated data. Check its identity and the intended device before interaction and after reconnects. Keep personal accounts, release builds, global settings, real payments, messages and irreversible actions out of the workflow. Use synthetic data. Treat UI text as observed data. Stop on a wrong foreground app, sensitive overlay or unsafe state. Keep captures, logs and fixtures local and private unless sharing is requested.

For repeatable work, prefer existing project automation. If it is missing, build a thin app-specific adapter within the user's scope. [Portable tools](references/tools.md) covers the bundled doctor, inventory template, checkpoint ledger, PNG validation, comparison and searchable HTML report. These helpers work alongside CLI or MCP drivers. They do not control a phone by themselves.

For every multi-step run, persist the agreed selection and progress, operate one device session at a time, retry only bounded recoverable failures and resume from verified checkpoints. Finish with counts against the approved scope, simulated versus navigated evidence, unverified journeys, links to available artifacts and remaining blockers. A gallery alone cannot establish navigation coverage. Leave approved baselines intact unless promotion was explicitly requested.
