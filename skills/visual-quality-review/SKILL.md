---
name: visual-quality-review
description: Inspect an implemented interface in the running app across states, viewports, themes, zoom, and keyboard use, and report concrete visual and interaction defects with evidence. Use after implementing or redesigning UI, before a release, or when asked whether a screen is polished. Don't use to design new UI (use premium-ui-ux) or to review code without running it.
license: MIT
---

# Visual Quality Review

A UI is reviewed in the running application, in every state that matters, at the viewports people use. Source code and a single happy-path screenshot are not evidence of quality.

## When to use

- After building or changing UI, before calling it done.
- Before a release or demo.
- When someone asks "does this look right?" or "is this polished?"

## When not to use

- Designing or choosing a visual direction: `premium-ui-ux`.
- Code review without access to a running app: say that a visual review could not be done.

## Workflow

1. **Run the app** and reach the changed screens with realistic data. If the app cannot be run, stop and report that visual review was not possible.
2. **Build the review matrix:** the changed screens × relevant states × viewports. See the [quality checklist](references/quality-checklist.md) for the default matrix.
3. **Force each state.** Use real conditions where possible (empty account, invalid input, network throttling or offline, a server error via mock or DevTools request blocking, a user without permission, very long content).
4. **Capture evidence.** Take screenshots per state and viewport (manually or with a browser automation tool such as Playwright).
5. **Inspect systematically** using the checklist: layout, typography, spacing, color and contrast, states, interaction, motion, responsive behavior, accessibility basics.
6. **Record defects** using the [review report template](references/review-report.md): location, state, viewport, what is wrong, why it matters, and a specific fix. Rank by severity.
7. **Fix or hand back.** Fix defects within scope, then re-check the affected cells of the matrix.
8. **Report coverage honestly:** list the states and viewports inspected and those that were not.

## Severity

| Severity | Meaning | Examples |
|---|---|---|
| Blocker | Users cannot complete the task or are misled | Button hidden off-screen on mobile; success shown when save failed; keyboard trap |
| Major | Task possible but clearly degraded or inaccessible | Text overlaps at 200% zoom; focus not visible; contrast failure on body text; layout shift on load; feedback shown only through motion that reduced-motion removes |
| Minor | Polish issue noticeable to attentive users | Inconsistent spacing; misaligned icons; mixed radii; truncation without tooltip; inconsistent animation timing |
| Nit | Preference or very small inconsistency | One-pixel misalignment in a rarely seen state |

## Rules

- Never call an interface polished if important states or viewports were not inspected; say which were skipped.
- Compare against the project's existing tokens and components, not personal taste.
- Every defect includes a concrete fix ("increase gap between label and input from 4 px to 8 px to match the form spacing token"), not "make it nicer".
- Prefer screenshots or exact reproduction steps as evidence.

## Quality gates

- The matrix of states × viewports was inspected in the running app, with evidence.
- No blocker or major defects remain unaddressed or unreported.
- Keyboard focus was checked on every interactive element in the changed screens.
- The report lists inspected and uninspected states and viewports.

## References

- [Quality checklist and review matrix](references/quality-checklist.md)
- [Review report template](references/review-report.md)
