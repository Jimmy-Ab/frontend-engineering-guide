# Feature Definition of Done

Use this as a review aid, not a mechanical checklist. Mark an item not applicable only with a clear reason.

## Product and behavior

- [ ] User goal, acceptance criteria, and out-of-scope items are written down.
- [ ] Primary path and the alternate paths implied by the requirements work.
- [ ] Business rules, permissions, and validation are enforced on the server.
- [ ] No dead controls, placeholder data, or fabricated success.

## States and resilience

- [ ] Loading, empty, error, success, and disabled states are handled where they can occur.
- [ ] Empty state distinguishes "nothing yet" from "no results for these filters".
- [ ] Retry, cancellation, timeout, and recovery are handled where relevant.
- [ ] Duplicate submissions and race conditions are prevented.
- [ ] User input is preserved after recoverable errors.
- [ ] Destructive actions have confirmation or undo.

## Data integrity

- [ ] Writes are confirmed by the server before success is shown.
- [ ] Other views of the same data update after a change.
- [ ] Optimistic updates roll back on failure.
- [ ] Concurrent edits are detected or the overwrite behavior is a deliberate choice.

## Interface and accessibility

- [ ] Layout verified at narrow (about 360 px) and wide viewports, and at 200% zoom.
- [ ] Semantic controls with accessible names; keyboard path and visible focus work.
- [ ] Status changes (saved, failed, results updated) are announced to assistive technology.
- [ ] Long, missing, and unusual content does not break the layout.
- [ ] Reloading or sharing the URL restores the expected view.

## Engineering

- [ ] Existing patterns and components reused where appropriate.
- [ ] Types and runtime validation at data boundaries are sound.
- [ ] No secrets or sensitive data exposed to the client or logs.
- [ ] Performance impact checked for large data sets and slow networks.

## Verification

- [ ] Relevant automated tests added or updated, and passing.
- [ ] Lint, typecheck, and production build pass where available.
- [ ] Primary path and at least one failure path exercised in the running app.
- [ ] Unverified areas and known limitations documented.
