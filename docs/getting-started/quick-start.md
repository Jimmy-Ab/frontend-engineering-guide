# Quick Start

## 1. Choose how to use the guide

- **Install skills into a project** so AI agents apply them (most common).
- **Read the standards** as a team reference: start with the [engineering philosophy](../ENGINEERING_PHILOSOPHY.md) and the [skill catalog](../SKILL_CATALOG.md).
- **Open this repository with an agent** to contribute to the guide itself (see [CONTRIBUTING](../../CONTRIBUTING.md)).

## 2. Install skills

Each skill is a self-contained folder. Copy the ones you need into your agent's skills directory:

```bash
git clone --depth 1 https://github.com/Jimmy-Ab/frontend-engineering-guide.git /tmp/frontend-engineering-guide
cd your-project

# Pick the skills directory for your agent:
#   Codex, Antigravity: .agents/skills
#   Claude Code:        .claude/skills
SKILLS_DIR=.agents/skills
mkdir -p "$SKILLS_DIR"

# Selected skills (each skill works on its own)
cp -R /tmp/frontend-engineering-guide/skills/{frontend-engineering,feature-completeness,frontend-accessibility} "$SKILLS_DIR"/

# Or every skill
cp -R /tmp/frontend-engineering-guide/skills/* "$SKILLS_DIR"/
```

Then merge [`templates/agent-instructions/AGENTS.md`](../../templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md`. If the project already has a `CLAUDE.md` and you use Claude Code, also add `@AGENTS.md` to it. See the [integration overview](../agent-integrations/overview.md) for each agent's details and current test status.

## 3. Select skills by task

| Task | Skills |
|---|---|
| General frontend feature | `frontend-engineering`, `feature-completeness` |
| New screen or redesign | `premium-ui-ux`, `visual-quality-review`, `frontend-accessibility` |
| Shared component or folder structure | `component-architecture` |
| Form, sign-up, checkout, wizard | `frontend-forms` |
| Search, filters, pagination, caching | `frontend-state-management` |
| Slow page, large bundle, laggy interaction | `frontend-performance` |
| Auth, user content, uploads, secrets | `frontend-security` |
| Keyboard, screen reader, contrast fixes | `frontend-accessibility` |
| Test strategy or flaky tests | `frontend-testing` |
| Pre-release UI check | `visual-quality-review` |
| Next.js app | `nextjs-development` + `react-development` |
| React (non-Next.js) | `react-development` |
| Vue / Nuxt app | `vue-development` (+ `nuxt-development`) |
| Angular app | `angular-development` |
| Svelte / SvelteKit app | `svelte-development` |

A sensible starting set for most web apps: `frontend-engineering`, `feature-completeness`, `frontend-accessibility`, `premium-ui-ux`, `visual-quality-review`, plus your framework skill.

## 4. Adapt to the codebase

The skills tell agents to inspect your stack before changing anything and to prefer existing patterns. Document deliberate deviations in a project guide (see [`templates/project-setup/PROJECT_GUIDE.example.md`](../../templates/project-setup/PROJECT_GUIDE.example.md)).

## 5. Verify

Run the project's lint, typecheck, tests, and production build. For UI changes, inspect the running app at narrow and wide viewports and with the keyboard. The skills ask agents to report what they verified and what they did not; read that section of their reports.

## 6. Update or remove

Skills are plain copies, so they do not update themselves.

- **Update:** pull the guide (`git -C /tmp/frontend-engineering-guide pull`), then replace each installed skill folder: `rm -rf "$SKILLS_DIR/frontend-forms" && cp -R /tmp/frontend-engineering-guide/skills/frontend-forms "$SKILLS_DIR"/`. Keep project-specific changes in your own instructions, not inside skill folders, so updates do not overwrite them.
- **Remove a skill:** delete its folder, for example `rm -rf "$SKILLS_DIR/frontend-forms"`. In Claude Code, run `/reload-skills` or start a new session.
- **Remove the guide entirely:** delete the installed skill folders, remove the "Frontend standards" section you merged into `AGENTS.md`, and remove the `@AGENTS.md` line from `CLAUDE.md` if you added it only for this guide.
