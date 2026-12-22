# Frontend Engineering — Quality Checklist

Use selectively. Mark an item not applicable only with a reason.

## Before implementation

- [ ] Project instructions, framework, installed version, and scripts inspected.
- [ ] User goal, acceptance criteria, and out-of-scope items written down.
- [ ] Existing components, utilities, API clients, and tokens searched for reuse.
- [ ] Rendering and data-fetching approach chosen per affected route.
- [ ] Unknown APIs, data shapes, or permissions surfaced instead of assumed.

## During implementation

- [ ] One path works end to end before the scope broadens.
- [ ] Loading, empty, error, unauthorized, and success outcomes handled where they can occur.
- [ ] Stale or out-of-order responses cannot overwrite newer state.
- [ ] No secrets or privileged data serialized to the client.
- [ ] No new dependency or abstraction without a stated benefit.
- [ ] Unrelated code is left unchanged.

## Verification

- [ ] Lint, typecheck, tests, and production build run (list the commands).
- [ ] Changed flow exercised in the running app at narrow and wide viewports.
- [ ] Keyboard path through the changed UI works with visible focus.
- [ ] Failure path exercised (offline, server error, or invalid input).

## Report template

```markdown
## Summary
<one or two sentences: what the user can now do>

## Changes
- <file or area>: <what and why>

## Verification
- `<command>`: <result>
- Manual: <flows, viewports, and states checked in the running app>

## Not verified
- <what was not checked and why>

## Risks and follow-ups
- <known limitations, assumptions, decisions the reviewer should confirm>
```
