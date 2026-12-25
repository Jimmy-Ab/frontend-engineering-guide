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

From your project root, in a POSIX shell (bash, zsh, or sh on macOS or Linux). Use `SKILLS_DIR=.claude/skills` for Claude Code.

```sh
GUIDE_VERSION=v1.1.1
GUIDE_DIR="$HOME/.local/share/frontend-engineering-guide"
SKILLS_DIR=.agents/skills
```

```sh
if [ -d "${GUIDE_DIR:?Set GUIDE_DIR first}/.git" ]; then
  git -C "$GUIDE_DIR" fetch --quiet --tags origin
else
  git clone --quiet https://github.com/Jimmy-Ab/frontend-engineering-guide.git "$GUIDE_DIR"
fi
git -C "$GUIDE_DIR" -c advice.detachedHead=false checkout --quiet "${GUIDE_VERSION:?Set GUIDE_VERSION first}"
```

```sh
mkdir -p "${SKILLS_DIR:?Set SKILLS_DIR first}"
for skill in frontend-engineering feature-completeness frontend-accessibility; do
  if [ ! -d "${GUIDE_DIR:?Set GUIDE_DIR first}/skills/$skill" ]; then echo "Unknown skill: $skill"; continue; fi
  rm -rf "${SKILLS_DIR:?Set SKILLS_DIR first}/$skill"
  cp -R "$GUIDE_DIR/skills/$skill" "$SKILLS_DIR/"
done
```

Then add the shared instructions to `AGENTS.md`. The [quick start](docs/getting-started/quick-start.md) has every step:

- [Install all skills](docs/getting-started/quick-start.md#install-all-skills) and [verify the installation](docs/getting-started/quick-start.md#verify-the-installation)
- [Add the shared instructions to AGENTS.md](docs/getting-started/quick-start.md#add-the-shared-instructions-to-agentsmd)
- [Update](docs/getting-started/quick-start.md#6-update) to a new release
- [Remove](docs/getting-started/quick-start.md#7-remove) one skill or the whole guide

## Install with the skills CLI

The third-party [`skills` CLI](https://github.com/vercel-labs/skills) installs straight from this repository in one command. Each set below contains the 11 universal skills (workflow, design, architecture, forms, state, accessibility, security, performance, testing) plus the framework skills listed. Run it from your project root.

By default the commands install for **Claude Code** into the **current project** (`.claude/skills/`). Change the flags to install elsewhere:

| Install for | Replace `--agent claude-code --project` with | Skills go to |
|---|---|---|
| Claude Code, this project | (default) | `.claude/skills/` |
| Claude Code, all your projects | `--agent claude-code -g` | `~/.claude/skills/` |
| Codex, this project | `--agent codex --project` | `.agents/skills/` |
| Codex, all your projects | `--agent codex -g` | `~/.agents/skills/` |
| Claude Code and Codex, all your projects | `--agent claude-code --agent codex -g` | both folders above |

**Next.js** (framework skills: nextjs-development, react-development)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude vue-development \
  --exclude nuxt-development \
  --exclude angular-development \
  --exclude svelte-development
```

**React (without Next.js)** (framework skills: react-development)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude nextjs-development \
  --exclude vue-development \
  --exclude nuxt-development \
  --exclude angular-development \
  --exclude svelte-development
```

**Vue** (framework skills: vue-development)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude nextjs-development \
  --exclude react-development \
  --exclude nuxt-development \
  --exclude angular-development \
  --exclude svelte-development
```

**Nuxt** (framework skills: vue-development, nuxt-development)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude nextjs-development \
  --exclude react-development \
  --exclude angular-development \
  --exclude svelte-development
```

**Angular** (framework skills: angular-development)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude nextjs-development \
  --exclude react-development \
  --exclude vue-development \
  --exclude nuxt-development \
  --exclude svelte-development
```

**Svelte / SvelteKit** (framework skills: svelte-development)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude nextjs-development \
  --exclude react-development \
  --exclude vue-development \
  --exclude nuxt-development \
  --exclude angular-development
```

**Universal only (no framework skill)** (framework skills: none)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*' \
  --exclude nextjs-development \
  --exclude react-development \
  --exclude vue-development \
  --exclude nuxt-development \
  --exclude angular-development \
  --exclude svelte-development
```

**All 17 skills** (framework skills: all six)

```sh
npx skills add Jimmy-Ab/frontend-engineering-guide --agent claude-code --project --copy -y --no-telemetry --skill '*'
```

Notes:

- `--copy` writes real files (not symlinks) so you can commit them; also commit the `skills-lock.json` the CLI creates. `--no-telemetry` turns off the CLI's usage reporting.
- The CLI installs from the default branch, not a release tag. For a pinned release, use the [quick start](docs/getting-started/quick-start.md) commands.
- The CLI does not add the shared `AGENTS.md` section; use the quick start's [AGENTS.md command](docs/getting-started/quick-start.md#add-the-shared-instructions-to-agentsmd).
- Remove one skill: `npx skills remove frontend-forms --agent claude-code -y`.
- This CLI is not part of this project; review installed skills before use. Tested with `skills` 1.12.2 (project and global installs, `--exclude`, and removal).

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
