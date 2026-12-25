# Antigravity Integration

**Status:** tested with Antigravity CLI `agy` 1.6.2 (model `gemini-helium-high`) in headless print mode on 2026-12-22. Discovery, automatic activation, manual invocation, reference loading, `AGENTS.md` loading, and `AGENTS.md`/`GEMINI.md` coexistence passed. The Antigravity IDE UI and interactive `/skills reload` were not exercised. See the [test record](../../docs/agent-integrations/antigravity-test-report.md) and [compatibility table](../../docs/agent-integrations/overview.md).

## Where Antigravity looks

| Scope | Skills | Instructions |
|---|---|---|
| Workspace | `.agents/skills/<skill-folder>/` (and in parent folders up to the repository root) | `AGENTS.md` or `GEMINI.md`, `.agents/rules/*.md` |
| Global | `~/.gemini/config/skills/`, `~/.agents/skills/` (App and CLI); `~/.gemini/config/skills/` (IDE) | `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md` |

Antigravity reads `AGENTS.md` directly and keeps it always active, so no separate `GEMINI.md` is needed. In testing, when both `AGENTS.md` and `GEMINI.md` were present, Antigravity loaded both without one shadowing the other. Antigravity scans `skills/` one level deep.

Sources: [Antigravity skills](https://antigravity.google/docs/skills), [Antigravity rules](https://antigravity.google/docs/rules).

## Install

From your workspace root, follow the [quick start](../../docs/getting-started/quick-start.md#2-install-skills) with `SKILLS_DIR=.agents/skills` (the default there). It covers installing selected or all skills, verifying the installation, adding the shared section to `AGENTS.md`, [updating](../../docs/getting-started/quick-start.md#6-update), and [removing](../../docs/getting-started/quick-start.md#7-remove).

## Activation

- **Automatic:** the agent sees each skill's name and description on every turn and reads the full skill when relevant. This guide's descriptions include "Don't use for…" clauses, which Antigravity recommends to reduce over-triggering. In testing with `gemini-helium-high`, Antigravity often loaded **multiple** matching skills and their `references/` files automatically for broad tasks (for example, 7 skills on a search/filter/pagination task on a Next.js page).
- **Manual:** type `/<skill-name>` (for example `/frontend-accessibility components/SignupForm.tsx`).

## Verify

1. Open the **Customizations** menu (IDE) or run `/skills reload` (CLI) and confirm the skills are listed (interactive UI not tested in this report).
2. Ask for a task matching one description and confirm the skill pill appears (IDE) or, in headless CLI mode, run:

```bash
agy -p "Review app/api/upload/route.ts for security problems. Do not edit files, write artifacts, or run shell commands." \
  --model gemini-helium-high --no-server --output-format stream-json --print-timeout 180s
```

Inspect `init.expanded_commands` for manual `/<skill-name>` expansion, and `step_update` `read_file` tool events for automatic reads of `.agents/skills/<name>/SKILL.md` and `references/` files.

## Known limitations

- All user skills (workspace and global `~/.agents/skills/` / `~/.gemini/config/skills/`) share a 20,000-token customization budget with workflows, subagents, and MCP tools. When it is exceeded, the largest descriptions are evicted first. Install only the skills you need.
- With all 17 skills installed, broad frontend tasks can automatically pull in 5–7 skills plus references, increasing latency and token usage.
- In headless print mode (`agy -p`), unapproved shell commands are auto-denied and can produce an empty stdout response; `--mode plan` also activates the built-in `/plan` workflow, which writes plan artifacts even for simple text questions.
- Each file read returns at most 800 lines; this guide's skill files are well under that.
