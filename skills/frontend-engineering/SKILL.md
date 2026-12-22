---
name: frontend-engineering
description: Universal workflow for planning, implementing, and reporting frontend work in an existing codebase, including architecture, rendering strategy, data fetching, and SEO decisions. Use for broad or cross-cutting frontend tasks or when several concerns intersect. Don't use when one focused concern dominates (use the matching specialist or framework skill).
license: MIT
---

# Frontend Engineering

The entry-point workflow for frontend work. It sequences the task and tells you when to pull in a specialist skill; it does not repeat their content.

## When to use

- A frontend task touches several concerns (UI, data, state, routing, accessibility, performance).
- You are planning an implementation or choosing rendering and data-fetching strategies.
- You are starting work in an unfamiliar frontend codebase.

## When not to use

- The task is clearly one concern: forms (`frontend-forms`), state ownership (`frontend-state-management`), visual design (`premium-ui-ux`), and so on.
- Framework-specific API questions: use the framework skill (`nextjs-development`, `react-development`, `vue-development`, `nuxt-development`, `angular-development`, `svelte-development`).

## Workflow

1. **Orient.** Read project instructions (`AGENTS.md`, `CLAUDE.md`, `README`, contributing docs), `package.json` or equivalent, the framework and its installed version, lint/test/build scripts, the routing layout, and the existing design system. Do not propose architecture before doing this.
2. **Define the outcome.** State the user goal, the acceptance criteria, the affected routes and components, the data sources, the permissions, and what is explicitly out of scope. If a requirement is ambiguous and the answer changes the implementation, ask; otherwise choose the conventional option and say so.
3. **Find what exists.** Search for components, hooks/composables, utilities, API clients, tokens, and patterns that already solve part of the task. Reuse them in the way the surrounding code does.
4. **Decide the shape.** Choose the rendering and data-fetching approach (see [rendering, data, and SEO](references/rendering-data-seo.md)), where state lives, and the component boundaries. Prefer the simplest design that meets the real requirements.
5. **Load specialists only as needed.** Pull in the specialist skill for each concern the task actually has (table below).
6. **Implement in vertical slices.** Get one path working end to end (data → UI → states → tests) before broadening. Keep diffs focused; do not refactor unrelated code.
7. **Verify.** Run the project's own lint, typecheck, tests, and production build. Exercise the changed flow in the running app at a narrow and a wide viewport, and with the keyboard.
8. **Report.** Use the report format in the [quality checklist](references/quality-checklist.md): what changed, what was verified (with the commands), what was not verified, and remaining risks.

## Specialist routing

| The task involves | Load |
|---|---|
| A feature or user journey end to end | `feature-completeness` |
| New or refactored shared components, project structure | `component-architecture` |
| Layout, typography, visual hierarchy, interaction design | `premium-ui-ux`, then `visual-quality-review` |
| Data entry, validation, submission | `frontend-forms` |
| Where state lives, caching, URL state, search/filter/pagination | `frontend-state-management` |
| Auth, user input, uploads, rich content, secrets | `frontend-security` |
| Load time, bundle size, slow interactions | `frontend-performance` |
| Keyboard, screen readers, focus, contrast | `frontend-accessibility` |
| Test strategy, regressions | `frontend-testing` |

## Engineering rules

- Follow the project's architecture and framework conventions. Deviate only with a stated reason.
- Keep UI, domain logic, data access, and infrastructure separable where it aids testing or change. Do not add layers for their own sake.
- Make data contracts explicit (types or schemas at the boundary) and validate external data where it enters the app.
- Every asynchronous flow has defined loading, error, and empty behavior. Never swallow errors or show success before the operation has succeeded.
- Do not add a dependency for something the platform, the framework, or an existing dependency already does.
- Never invent API endpoints, response shapes, permissions, or data. If they are unknown, stop and surface the gap.
- Consider SEO, analytics, localization, and observability only when the product needs them, but do not break existing ones.

## Quality gates

- The change works in the running app, not only in type checks.
- No dead controls, placeholder data in production paths, silent failures, or fabricated success.
- No new dependency or abstraction without a concrete benefit stated in the report.
- Protected operations are authorized on the server, not only hidden in the UI.
- The report separates verified facts from assumptions.

## References

- [Rendering, data fetching, and SEO](references/rendering-data-seo.md): strategy selection, fetching rules, and SEO essentials.
- [Quality checklist and report template](references/quality-checklist.md)
