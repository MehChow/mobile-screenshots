# Installation and agent sessions

## Installation and discovery

Use the same `mobile-screenshots` folder with agents that support [Agent Skills](https://agentskills.io/). For a manual install, copy the whole folder into your agent’s skills directory. Verify the resulting path ends in `mobile-screenshots/SKILL.md`. Keep the scripts, assets and references together.

These examples cover local, user-level installs. Other agents may use different directories or invocation shortcuts.

| Agent | Global parent directory | Explicit invocation |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$mobile-screenshots` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `/mobile-screenshots` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/mobile-screenshots` |
| [Cursor](https://cursor.com/docs/context/skills) | `~/.cursor/skills/` | `/mobile-screenshots` |

Start a fresh local session. If your agent discovers skills automatically, ask it to “Use the mobile-screenshots skill to check readiness and propose coverage.” Check for an existing installation before copying the skill into another directory your agent also reads. Remote sessions need access to both the skill and the intended device for live capture.

## Interactive planning and continued execution

Use the host's available choice picker or ordinary chat. When the agent offers a reviewable plan, put the compact coverage table there and summarize the decisions in chat. Keep live device identifiers and private images out of shared artifacts. In a plan-only session, stop at the proposal. For example, ask “Approve these 38 English states on the selected test phone? 1. Approve all 38. 2. Pilot four first. 3. Adjust scope.” A pilot-only choice authorizes just that subset.

After approval, continue in the current session. If the user chose a long-running goal, follow the agent’s goal controls and preserve the active task. In a regular session, process the same queue and save progress after each case. Use a completion request like this one.

> Use mobile-screenshots to finish the agreed plan in the named local run folder, verify every accepted PNG, run the approved journeys, and deliver a gallery and coverage report. Report unresolved cases separately.

Respect the current session’s permissions and time limits. Report what actually ran and what still needs attention when the session ends.

## Hand off between sessions or agents

Use existing project checkpoints when present. With the portable tools, the private plan file plus the run directory containing run.json and images are the durable record. Never store run-specific details in the shared skill. At a pause, stop the previous writer safely and provide a local handoff with these details.

- Project and working directory, approved plan path, run directory, baseline if any, adapter entry point, and any outstanding approval.
- Build and fixture fingerprint, expected target profile, status counts, last verified journey assertion, unresolved cases and any resources still owned by the run. Exclude credentials, pairing codes, personal identifiers and raw UI trees.
- Next action, such as restoring test data or opening the correct development build. Distinguish blocked from pending work.

To resume, give the next agent this message with the real local paths.

> Use mobile-screenshots to resume the approved plan at PLAN in RUN. Check that the previous writer stopped, recheck the live inputs and verify checkpoints before continuing. Keep the current scope and baseline.

The receiving agent must check local access, permissions, active device and test build again. Inspect the project runner's resume requirements or run `python scripts/library.py status PLAN RUN` relative to the loaded skill. Status verifies saved hashes and the supplied plan. Recompute actual source, fixture and device fingerprints independently. Recover changed inputs in a new run. Continue pending IDs and revisit blocked IDs only after their causes are resolved. Recreate UI selectors and sessions locally. A transferred ledger cannot restore an in-memory app state. Never let two agents write one run.
