# Mobile Screenshots

[Mobile Screenshots](skills/mobile-screenshots/SKILL.md) helps your coding agent capture the screens, dialogs and UI states of an Android or iOS app. Build a searchable reference gallery, then refresh it to see what changed between builds.

Use it with Codex, Antigravity, Claude Code, Cursor or another agent that supports [Agent Skills](https://agentskills.io/).

## Install

Install for your preferred agent with [the skills CLI](https://github.com/vercel-labs/skills). Run this in your project with Node.js 22.20 or newer.

```sh
npx skills add MehChow/mobile-screenshots
```

Choose your agent when prompted. Add `-g` to use the skill across projects. To target a specific agent, add `-a` and its CLI name, such as `-a cursor` or `-a claude-code`.

**Prefer a manual install?** [Download the ZIP](https://github.com/MehChow/mobile-screenshots/archive/refs/heads/main.zip) and copy the entire `skills/mobile-screenshots` folder into [your agent’s skills directory](skills/mobile-screenshots/references/sessions.md#installation-and-discovery).

## Capture your first feature

Open your mobile app project in a fresh session and ask your agent to use the skill by name.

```text
Use the mobile-screenshots skill for this app.
Check my development environment and propose coverage for the search flow.
Include loading, empty results, keyboard, errors and retry.
Show me what needs test data and wait for my approval before capture.
```

Review the proposed states, choose a device and check which cases need simulated data. Once you approve the plan, try these follow-ups.

- **Pilot** — “Capture four representative states using the development build. Let me review them first.”
- **Full run** — “Finish the approved inventory. Verify the journeys and give me a local gallery and coverage report.”
- **Compact gallery** — “I’ve reviewed these screenshots. Export the references for OpenPencil.”
- **Refresh** — “Recapture Search, compare it with the last approved run and investigate unexpected differences.”
- **Resume** — “Check my saved plan and run folder. Resume verified progress and list anything still blocked.”

## What you get

| Output | What to review |
| --- | --- |
| PNG captures and searchable offline gallery | Screens and states grouped by flow, with the expected UI and observed evidence |
| Reference export after review | Full-resolution images for a lighter gallery or OpenPencil file, with measured size savings |
| Coverage report | Captured, pending and blocked IDs, duplicate images and how each state was reached |
| Pixel differences | A changed-pixel count and a black-and-white mask for comparable captures |
| Optional OpenPencil page | An annotated flow reference when requested and a compatible MCP connection is available |

A pixel difference flags an area to inspect. An animation can change pixels without breaking anything. Likewise, a simulated error screen demonstrates its appearance, while a separate navigation check verifies how users reach it.

## Smaller reference files

After you confirm the screenshots, the agent [exports a separate reference gallery](skills/mobile-screenshots/references/tools.md#export-confirmed-references). Choose a format in plain language.

| Format | Best for |
| --- | --- |
| **WebP quality 92 (default)** | Compact galleries and OpenPencil files. Fine details may change slightly. |
| Lossless WebP | Pixel-accurate review of text, icons and thin lines. |
| Original PNG | Tools that require PNG or the original file bytes. |

WebP exports keep the PNG when conversion would increase its size. The original captures stay local for resuming runs and comparing pixels. Only the reference gallery and compatible design files get smaller.

## What you need

- An agent with access to the app source and an authorized development or test build. You can plan coverage without a connected device.
- For live capture, a compatible device driver and reachable phone or emulator. The agent reuses existing automation or, with your permission, creates the app-specific navigation and test setup. The bundled scripts handle checks and reports. They do not drive the phone themselves.
- For the bundled helpers, Python 3.10+ and Pillow for PNG validation and pixel comparison. The [tools guide](skills/mobile-screenshots/references/tools.md) covers setup and commands.

The helpers have been tested with synthetic PNGs. Live capture depends on the app, platform, permissions and local tools. Use isolated test data and keep real screenshots, device logs and credentials out of public repositories. Review sensitive content before sharing any gallery.

## Guides

[Coverage planning](skills/mobile-screenshots/references/coverage.md) · [Environment checks](skills/mobile-screenshots/references/environment.md) · [Capture workflow](skills/mobile-screenshots/references/capture.md) · [Session handoff](skills/mobile-screenshots/references/sessions.md) · [Review and delivery](skills/mobile-screenshots/references/results.md)

[MIT License](LICENSE) · Copyright © 2026 MehChow
