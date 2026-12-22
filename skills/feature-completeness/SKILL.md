---
name: feature-completeness
description: Deliver an agreed feature as a complete user journey, covering every state, alternate path, permission case, and failure, without expanding scope. Use when implementing, extending, or reviewing a feature or user flow, or checking a definition of done. Don't use for visual polish alone (use premium-ui-ux) or architecture-only work (use component-architecture).
license: MIT
---

# Feature Completeness

A feature is complete when a real user can finish the job it exists for, recover when something goes wrong, and trust what the interface tells them. Completeness is about **depth within the agreed scope**, not about adding features.

## When to use

- Implementing or extending a feature, page, or flow.
- Reviewing whether a feature is ready to ship.
- Turning a vague request into acceptance criteria.

## When not to use

- Pure visual refinement of an already-complete flow: `premium-ui-ux`.
- Restructuring components without behavior change: `component-architecture`.

## Workflow

1. **Write the journey.** In one or two sentences: who the user is, what they start with, and what "done" means for them. List the acceptance criteria. List what is out of scope.
2. **Map the paths.** The primary path, then the alternate paths that the requirements imply: first use (no data yet), returning use, invalid input, no permission, conflict with another user's change, slow or failed network, cancel or undo midway.
3. **Build the state matrix.** For every asynchronous or interactive element, decide what each relevant state looks like and how the user leaves it. Use the [state matrix](references/state-matrix.md). Mark states that cannot occur as not applicable; do not build them.
4. **Trace the data.** Where data is read from, where it is written to, what validates it, what happens on partial failure, and what other screens show the same data and need to update.
5. **Implement the primary path end to end,** then the alternate paths and states in order of likelihood and impact.
6. **Close the loop on every control.** Each button, link, and menu item does something real, or it is not rendered. Each destructive action has confirmation or undo. Each success is shown only after the server confirms it.
7. **Verify against the [definition of done](references/quality-checklist.md)** in the running app, including at least one failure path.
8. **Report** what is done, what was deliberately left out (and why), and anything that needs a product decision.

## Scope discipline

- Implement what was asked thoroughly. Do not add settings, filters, exports, or variants nobody requested.
- If completeness needs something outside the agreed scope (for example a missing API endpoint, or a permission model that does not exist), stop and surface it. Do not fake it with client-only logic or placeholder data.
- "Not applicable" is a valid answer for a state when you can say why.

## Common gaps to check

| Gap | What complete looks like |
|---|---|
| Empty state | Explains why it is empty and offers the next action (create, import, clear filters). Distinguishes "nothing yet" from "no results for this filter". |
| Error state | Plain-language cause, what the user can do, retry where it can help, and input preserved. |
| Loading | Appears only if the wait is perceptible (roughly over 300 ms); layout does not jump when content arrives. |
| Pending mutation | Control shows progress and cannot be triggered twice; navigation away is safe or warned. |
| Success | Confirmed by the server; the UI reflects the new data everywhere it appears. |
| Permissions | UI hides or disables what the user cannot do, and explains why when that would confuse; the server enforces it regardless. |
| Concurrency | Stale writes are detected or last-write-wins is a deliberate, documented choice. |
| Long and unusual content | Long names, many items, missing optional fields, right-to-left text, and large numbers do not break the layout. |
| Deep links | Reloading or sharing the URL restores the same view, including filters and selection where users expect it. |

## Quality gates

- Every acceptance criterion is demonstrably met in the running app.
- No dead control, fake data, or optimistic success that is not reconciled with the server.
- Every relevant state from the matrix is implemented or marked not applicable with a reason.
- At least one failure path was exercised, not just reasoned about.
- Out-of-scope items and open product questions are listed in the report.

## References

- [Definition of done](references/quality-checklist.md): the release checklist for a feature.
- [State matrix](references/state-matrix.md): template and worked example for per-element states.
