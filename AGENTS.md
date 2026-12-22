# Frontend Engineering Guide — Agent Instructions

Use this repository as the source of truth for frontend engineering and product-quality guidance.

## Operating rules

1. Inspect the existing project, instructions, dependencies, and conventions before changing anything.
2. Identify the actual user goal, complete workflow, constraints, and acceptance criteria.
3. Prefer existing project patterns and dependencies. Do not introduce a library or abstraction without a concrete benefit.
4. Follow the applicable skill(s) in `skills/`. Read their referenced documents when relevant; do not load every skill indiscriminately.
5. Preserve the existing architecture unless a change is justified and scoped.
6. Build complete behavior, including loading, empty, error, success, disabled, permission, and recovery states where applicable.
7. Keep accessibility, security, responsive behavior, and performance in the implementation rather than treating them as later polish.
8. Do not invent APIs, data, permissions, or successful outcomes. Surface uncertainty and blockers.
9. Verify with the strongest practical checks: tests, lint, typecheck, build, browser inspection, and responsive/accessibility checks.
10. Report what changed, what was verified, what was not verified, and any remaining risks.

## Skill selection

- Product-wide or cross-cutting work: `frontend-engineering`.
- Visual design and interaction work: `premium-ui-ux`; verify with `visual-quality-review`.
- New or modified features: `feature-completeness`.
- Shared components or architecture: `component-architecture`.
- Framework-specific work: use the relevant framework skill.
- Security, performance, accessibility, forms, state, and tests: load the corresponding specialist skill when relevant.

## Non-negotiable

Never use fake functionality, dead controls, silent failure, fabricated success, inaccessible interactions, or production placeholders. Do not over-engineer. Thoroughness means completing the agreed scope, not expanding it without permission.

## Working on this repository

When you change the guide itself (not a consuming project):

- Skills must stay self-contained: link only to files inside the skill's own folder and refer to other skills by name.
- Every file in a skill's `references/` must be linked from its `SKILL.md`.
- Keep each standard in one place; `docs/` links to skill references instead of repeating them.
- Do not claim an agent integration is tested unless it was, and record the agent version.
- Before finishing, run:

```bash
python3 scripts/validate_skills.py
python3 scripts/check_links.py
python3 scripts/build_catalog.py
python3 -m unittest discover -s scripts
```
