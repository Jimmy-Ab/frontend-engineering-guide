# Frontend standards

This project follows the Frontend Engineering Guide skills installed in the agent skills directory (for example `.agents/skills/` or `.claude/skills/`). Merge this section into the project's existing `AGENTS.md`; do not replace existing instructions.

## Rules

1. Inspect the project's instructions, dependencies, framework version, and conventions before changing anything.
2. Identify the user goal, acceptance criteria, and what is out of scope.
3. Reuse existing components, utilities, and dependencies. Add a library or abstraction only with a concrete benefit.
4. Implement complete behavior: loading, empty, error, success, disabled, permission, and recovery states where they can occur.
5. Build accessibility, security, responsive behavior, and performance in from the start.
6. Never invent APIs, data, permissions, or successful outcomes. Surface uncertainty and blockers.
7. Verify with the project's lint, typecheck, tests, and build, and inspect the running app for UI changes.
8. Report what changed, what was verified, what was not, and remaining risks.

## Skill selection

- Broad or cross-cutting frontend work: `frontend-engineering`.
- Features and user journeys: `feature-completeness`.
- Visual design: `premium-ui-ux`, then verify with `visual-quality-review`.
- Shared components and structure: `component-architecture`.
- Specialist concerns: `frontend-forms`, `frontend-state-management`, `frontend-security`, `frontend-performance`, `frontend-accessibility`, `frontend-testing`.
- Framework work: `nextjs-development`, `react-development`, `vue-development`, `nuxt-development`, `angular-development`, `svelte-development`.

Load only the skills relevant to the task.

Where a project-specific instruction conflicts with this section or a skill, the project-specific instruction wins.
