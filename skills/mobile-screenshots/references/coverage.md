# Agree on coverage

## Discover

Start with project instructions, any existing gallery or manifest, routing and the test suite. Map real entry points such as fresh install, returning user, saved draft, deep link and signed-out session. Follow branches through screens, reusable dialogs and sheets, nested tabs, back, cancel, confirm and return destinations. Inspect hooks, stores, localization keys and error handlers for variants sharing a route. Include feature flags and entitlement gates. For a binary-only app, describe what can be observed and mark internal branches unknown.

Count meaningful visual states, including validation, disabled actions, keyboard, long or scrolled content, empty, pending, error, retry, success, permission and offline states when applicable. Sample distinct layout boundaries for sliders and gestures. Document which combinations are equivalent. Avoid multiplying every state by every flag. A shared sheet may need a second capture if its content or available actions change by caller.

## Offer the decision

Show totals after expanding selected languages, themes, orientations, device sizes and data variants. Give each combination a unique stable ID. Count journey checks separately. For example, a library app might start with this scope.

| Flow | States | Staged | External or blocked |
|---|---:|---:|---|
| Browse | 4 | 1 loading | None |
| Search | 5 | 1 network error | None |
| Loans | 3 | 1 overdue | Test member needed |

With one language and one theme the proposal has 12 captures and two real journeys, borrow and return. Explain the effect of alternatives. Offer comprehensive coverage of meaningful states first, an essentials-only subset, expanded coverage across configurations, or edits by flow and ID. Ask about unresolved test inputs, account access, pilot review and deliverables only where they affect the run. State what is excluded, such as other apps, system permissions or unobservable startup transitions. Allow explicit approvals in natural language. Record approved scope, exclusions, date and decisions separately from the list of discoveries.

## Prepare reusable inputs

Keep a stable concept ID when copy changes. Record the flow, user action, visible marker plus a disambiguating assertion, preconditions, target variant, expected outcome, safe setup method, source owner and exit. Record transitions as ordered steps with assertions at each destination. Store no credentials in an inventory. Keep genuinely blocked cases in the denominator until the user changes the scope.

Prefer local fixtures with a stable seed, fixed clock and deterministic ordering. For image editing use representative orientation, aspect ratio, focal point and placement anchors. Check the composed result visually. For services use a sandbox with realistic short, long, missing and error data. Ask the user to complete sensitive sign-in directly when needed.

For refresh, diff the inventory against changed routes, state owners, guards, shared components and error strings. Trace shared changes into all affected flows, including the paths that skip a step. Keep renamed and retired IDs mapped to their previous evidence. Identify uncovered changes even when the user requests just a subset. Preserve previous runs and disclose any uncertain mapping.
