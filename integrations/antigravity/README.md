# Antigravity Integration

**Status:** paths verified against the official documentation on 2026-12-22. Skill discovery and activation have not yet been tested by the maintainers; see [the compatibility table](../../docs/agent-integrations/overview.md).

## Where Antigravity looks

| Scope | Skills | Instructions |
|---|---|---|
| Workspace | `.agents/skills/<skill-folder>/` (and in parent folders up to the repository root) | `AGENTS.md` or `GEMINI.md`, `.agents/rules/*.md` |
| Global | `~/.gemini/config/skills/`, `~/.agents/skills/` (App and CLI); `~/.gemini/config/skills/` (IDE) | `~/.gemini/AGENTS.md`, `~/.gemini/GEMINI.md` |

Antigravity reads `AGENTS.md` directly and keeps it always active, so no separate `GEMINI.md` is needed. Antigravity scans `skills/` one level deep.

Sources: [Antigravity skills](https://antigravity.google/docs/skills), [Antigravity rules](https://antigravity.google/docs/rules).

## Install

From your workspace root, with this repository cloned at `<guide>`:

```bash
mkdir -p .agents/skills
cp -R <guide>/skills/frontend-engineering <guide>/skills/feature-completeness .agents/skills/
# add the other skills your project needs
```

Then merge [`templates/agent-instructions/AGENTS.md`](../../templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md`.

## Activation

- **Automatic:** the agent sees each skill's name and description on every turn and reads the full skill when relevant. This guide's descriptions include "Don't use for…" clauses, which Antigravity recommends to reduce over-triggering.
- **Manual:** type `/<skill-name>`.

## Verify

1. Open the **Customizations** menu (IDE) or run `/skills reload` (CLI) and confirm the skills are listed.
2. Ask for a task matching one description and confirm the skill pill appears.

## Known limitations

- All user skills share a 20,000-token customization budget with workflows, subagents, and MCP tools. When it is exceeded, the largest descriptions are evicted first. Install only the skills you need.
- Each file read returns at most 800 lines; this guide's skill files are well under that.
