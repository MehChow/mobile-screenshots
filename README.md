# MehChow’s skills

Reusable agent skills for Codex and Antigravity. Start with [mobile-screenshots](skills/mobile-screenshots/SKILL.md) to build a visual record of an Android or iOS app, then refresh it as the UI changes.

## Mobile Screenshots

Ask your agent to inventory a feature before it starts tapping through the app. Review the proposed screens, dialogs and states, choose a device and try a small sample. Once you approve coverage, the agent can capture the rest, resume an interrupted run and show what changed.

### Install

With Node.js 22.20 or newer and `npx`, use [the skills CLI](https://github.com/vercel-labs/skills) to install the skill for both agents across your projects.

```sh
npx skills add MehChow/skills --skill mobile-screenshots -g -a codex antigravity
```

For one agent, keep only its name after `-a`. To try it in just the current project, omit `-g`.

**Manual installation without Node.js** — [Download the ZIP](https://github.com/MehChow/skills/archive/refs/heads/main.zip), extract it and copy the entire `skills/mobile-screenshots` folder into the appropriate parent directory. Start a fresh local session.

| Agent | Global parent directory | Invoke |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$mobile-screenshots` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `/mobile-screenshots` |

### Try it

Open your mobile app project. In Codex, try this prompt. In Antigravity, use `/mobile-screenshots` on the first line.

```text
$mobile-screenshots
Check my development environment and propose coverage for the search flow.
Include loading, empty results, keyboard, errors and retry.
Show me what needs test data and wait for my approval before capture.
```

Once you approve the plan, try these follow-ups.

- **Pilot** — “Capture four representative states using the development build. Let me review them first.”
- **Full run** — “Finish the approved inventory. Verify the journeys and give me a local gallery and coverage report.”
- **Refresh** — “Recapture Search, compare it with the last approved run and investigate unexpected differences.”
- **Resume** — “Check my saved plan and run folder. Resume verified progress and list anything still blocked.”

### What you get

| Output | What to review |
| --- | --- |
| PNG captures and searchable offline gallery | Screens and states grouped by flow, with the expected UI and observed evidence |
| Coverage report | Captured, pending and blocked IDs, duplicate images and how each state was reached |
| Pixel differences | A changed-pixel count and a black-and-white mask for comparable captures |
| Optional OpenPencil page | An annotated flow reference when requested and a compatible MCP connection is available |

A pixel difference flags an area to inspect. An animation can change pixels without breaking anything. Likewise, a simulated error screen demonstrates its appearance, while a separate navigation check verifies how users reach it.

### What you need

- An agent with access to the app source and an authorized development or test build. You can plan coverage without a connected device.
- For live capture, a compatible device driver and reachable phone or emulator. The agent reuses existing automation or, with your permission, creates the app-specific navigation and test setup. The bundled scripts handle checks and reports. They do not drive the phone themselves.
- For the bundled helpers, Python 3.10+ and Pillow for PNG validation and pixel comparison. The [tools guide](skills/mobile-screenshots/references/tools.md) covers setup and commands.

The helpers have been tested with synthetic PNGs. Live capture depends on the app, platform, permissions and local tools. Use isolated test data and keep real screenshots, device logs and credentials out of public repositories. Review sensitive content before sharing any gallery.

### Guides

[Coverage planning](skills/mobile-screenshots/references/coverage.md) · [Environment checks](skills/mobile-screenshots/references/environment.md) · [Capture workflow](skills/mobile-screenshots/references/capture.md) · [Session handoff](skills/mobile-screenshots/references/sessions.md) · [Review and delivery](skills/mobile-screenshots/references/results.md)

[MIT License](LICENSE) · Copyright © 2026 MehChow
