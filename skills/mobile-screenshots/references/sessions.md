# One skill for Codex and Antigravity

## Installation and discovery

Keep the single extracted `mobile-screenshots` folder intact. Use one discovery location per app. These are local, user-level locations outside the project.

| Host | Parent directory | First prompt |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$mobile-screenshots Check readiness and propose coverage. Wait before capture.` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` | `/mobile-screenshots Check readiness and propose coverage. Wait before capture.` |

For a single physical copy, place the real folder in the Antigravity parent and link the Codex skill folder to it using a directory symlink where permitted. Otherwise extract the same version into each parent. Avoid duplicate installations within either host. Check that `mobile-screenshots/SKILL.md` sits directly below each parent. Start a fresh local conversation after installation. In Antigravity CLI, `/skills reload` also refreshes discovery. If slash commands are unavailable, request the skill by name. Codex UI metadata in `agents/openai.yaml` is optional for the workflow. Keep the shared instructions in SKILL.md.

## Interactive planning and continued execution

Use the host's available choice picker or ordinary chat. When Antigravity offers a reviewable planning artifact, put the compact coverage table there and summarize the decisions in chat. Keep live device identifiers and private images out of shared artifacts. In a plan-only session, stop at the proposal. For example, ask “Approve these 38 English states on the selected test phone? 1. Approve all 38. 2. Pilot four first. 3. Adjust scope.” A pilot-only choice authorizes just that subset.

After agreement, use an active goal if the user chose one. In the Antigravity App or CLI a user can start a [goal](https://antigravity.google/docs/commands/goal/) with a separate prompt such as the following.

> /goal Use mobile-screenshots to finish the agreed plan in the named local run folder, verify every accepted PNG, run the approved journeys, and deliver a gallery and coverage report. Report unresolved cases separately.

A new Antigravity goal replaces an existing goal. Continue an existing task when appropriate. In Codex follow the active goal and its completion criteria when available. In either host, an ordinary agent session can process the same queue and save progress after each case. Do not assume unattended execution, ask for broad permissions or claim background work after a session ends.

## Hand off between sessions or agents

Use existing project checkpoints when present. With the portable tools, the private plan file plus the run directory containing run.json and images are the durable record. Never store run-specific details in the shared skill. At a pause, stop the previous writer safely and provide a local handoff with these details.

- Project and working directory, approved plan path, run directory, baseline if any, adapter entry point, and any outstanding approval.
- Build and fixture fingerprint, expected target profile, status counts, last verified journey assertion, unresolved cases and any resources still owned by the run. Exclude credentials, pairing codes, personal identifiers and raw UI trees.
- Next action, such as restoring test data or opening the correct development build. Distinguish blocked from pending work.

To resume, give the next agent this message with the real local paths.

> Use mobile-screenshots to resume the approved plan at PLAN in RUN. Check that the previous writer stopped, recheck the live inputs and verify checkpoints before continuing. Keep the current scope and baseline.

The receiving agent must check local access, permissions, active device and test build again. Inspect the project runner's resume requirements or run `python scripts/library.py status PLAN RUN` relative to the loaded skill. Status verifies saved hashes and the supplied plan. Recompute actual source, fixture and device fingerprints independently. Recover changed inputs in a new run. Continue pending IDs and revisit blocked IDs only after their causes are resolved. Recreate UI selectors and sessions locally. A transferred ledger cannot restore an in-memory app state. Never let two agents write one run.
