# Frontend Engineering Guide

A framework-aware engineering and design standard for building excellent frontend products with developers and AI agents.

Frontend Engineering Guide helps teams build applications that are **usable, accessible, secure, maintainable, performant, visually polished, and functionally complete**. It provides a shared philosophy, practical engineering standards, framework-specific guidance, and 17 composable [Agent Skills](https://agentskills.io/specification).

## What this project is

- A reusable source of truth for frontend engineering and product-quality standards.
- A collection of independently usable Agent Skills: copy one folder and it works.
- A framework-agnostic core with framework-specific guidance for Next.js, React, Vue, Nuxt, Angular, and Svelte/SvelteKit.
- A practical guide for developers and AI coding agents.

It is not a UI template, a mandatory technology stack, or a collection of arbitrary rules.

## Quick start

```bash
git clone --depth 1 https://github.com/Jimmy-Ab/frontend-engineering-guide.git /tmp/frontend-engineering-guide
mkdir -p .agents/skills   # use .claude/skills for Claude Code
cp -R /tmp/frontend-engineering-guide/skills/{frontend-engineering,feature-completeness} .agents/skills/
```

Then merge [`templates/agent-instructions/AGENTS.md`](templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md`. Full instructions: [Quick start](docs/getting-started/quick-start.md).

## Skills

| Area | Skills |
|---|---|
| Workflow | `frontend-engineering`, `feature-completeness` |
| Design | `premium-ui-ux`, `visual-quality-review` |
| Architecture | `component-architecture`, `frontend-state-management` |
| Specialist | `frontend-forms`, `frontend-accessibility`, `frontend-security`, `frontend-performance`, `frontend-testing` |
| Frameworks | `nextjs-development`, `react-development`, `vue-development`, `nuxt-development`, `angular-development`, `svelte-development` |

Descriptions are in the [skill catalog](docs/SKILL_CATALOG.md). Agents can activate skills automatically from their descriptions, or manually by name (`/frontend-forms` in Claude Code and Antigravity, `$frontend-forms` in Codex). How reliably they activate automatically differs by agent; see [Agent support](#agent-support).

## Agent support

| Agent | Skills directory | Status |
|---|---|---|
| Claude Code | `.claude/skills/` | Tested with 2.1.339 (headless); see [test record](docs/agent-integrations/claude-code-test-report.md) |
| Codex | `.agents/skills/` | Partially tested with 0.179.0 and 0.179.0-alpha.5.1; see [test record](docs/agent-integrations/codex-test-report.md). Automatic activation was inconsistent; invoke skills with `$skill-name`. |
| Antigravity | `.agents/skills/` | Tested with `agy` 1.6.2 (headless); see [test record](docs/agent-integrations/antigravity-test-report.md) |

Cursor is not tested or supported in this release. See the [integration overview](docs/agent-integrations/overview.md) for details and known limitations.

## Core principles

1. Understand the user journey before implementation.
2. Prefer the simplest architecture that supports the real requirements.
3. Reuse established patterns before introducing new abstractions.
4. Make accessibility, security, and performance part of implementation.
5. Treat every meaningful state and interaction as part of the feature.
6. Design for clarity and consistency, not decoration.
7. Verify behavior in the running application whenever possible.
8. Never claim completion without evidence.

## Technology baseline

For React and Next.js projects, the preferred starting point is TypeScript, the Next.js App Router, Tailwind CSS, shadcn/ui on accessible primitives, React Hook Form with Zod for complex forms, Zustand only when shared client state needs it, TanStack Query when client-side server-state management is justified, Vitest and Playwright for testing, and Lucide icons.

These are recommendations, not mandates. Existing project choices take precedence; choose tools based on constraints, team capability, accessibility, and operational needs.

## Repository map

- [`docs/`](docs) — vision, philosophy, architecture, framework overviews, and integration notes.
- [`skills/`](skills) — self-contained Agent Skills, each with `SKILL.md` and `references/`.
- [`integrations/`](integrations) — per-agent discovery paths and install steps.
- [`templates/`](templates) — agent instructions, design tokens, and a project guide template.
- [`scripts/`](scripts) — validation, link checking, and catalog generation.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Before opening a pull request, run:

```bash
python3 scripts/validate_skills.py
python3 scripts/check_links.py
python3 scripts/build_catalog.py
python3 -m unittest discover -s scripts
```

## License

- Skills, scripts, templates, and other reusable code: [MIT](LICENSE).
- Documentation in `docs/`: [CC BY 4.0](LICENSE-DOCS).

See [licensing](docs/contributing/licensing.md) for contributor terms.
