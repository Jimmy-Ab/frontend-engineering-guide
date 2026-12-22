# AI Agent Integrations

The canonical skills live in [`skills/`](../../skills). Integrations explain where each agent discovers skills and instructions; they never redefine the standards.

## Compatibility

"Paths verified" means the discovery locations were checked against the agent's official documentation on the date shown. "Tested" means a maintainer installed the skills in that agent and confirmed discovery, automatic activation, manual activation, and reference loading. Do not change a cell to "Yes" without doing that test and recording the agent version.

| Agent | Project skills directory | Reads `AGENTS.md` | Paths verified | Tested |
|---|---|---|---|---|
| [Claude Code](../../integrations/claude-code/README.md) | `.claude/skills/` | Only without a `CLAUDE.md`, or via `@AGENTS.md` import | 2026-12-22 | Yes: 2.1.339, headless mode ([record](claude-code-test-report.md)) |
| [Codex](../../integrations/codex/README.md) | `.agents/skills/` | Yes | 2026-12-22 | Partial: 0.179.0-alpha.5.1; discovery/manual/reference passed, automatic activation inconsistent ([record](codex-test-report.md)) |
| [Antigravity](../../integrations/antigravity/README.md) | `.agents/skills/` | Yes | 2026-12-22 | Yes: `agy` 1.6.2, headless mode ([record](antigravity-test-report.md)) |
| [Cursor](../../integrations/cursor/README.md) | `.agents/skills/`, `.cursor/skills/` | Yes | 2026-12-22 | Not yet |

Other agents that implement the [Agent Skills specification](https://agentskills.io/specification) may work with the same folders; check their documentation.

## Recommended layout in a consuming project

```text
your-project/
├── AGENTS.md            # merge templates/agent-instructions/AGENTS.md into it
├── CLAUDE.md            # only if you use Claude Code and already have one: add `@AGENTS.md`
├── .agents/skills/      # Codex, Antigravity, Cursor
│   ├── frontend-engineering/
│   └── ...
└── .claude/skills/      # Claude Code (copy or symlink of the same skills)
```

## How activation works

All four agents use progressive disclosure: they load each skill's `name` and `description` up front, then read the full `SKILL.md`, and the files it links, when a task matches. This is why:

- Descriptions state what the skill does, when to use it, and when not to (naming the better skill).
- Each skill is self-contained: links never leave the skill folder, so copying one folder is enough.
- Detail lives in `references/` and is read only when needed.

Manual activation is available everywhere: `/<skill-name>` in Claude Code, Antigravity, and Cursor; `$<skill-name>` or `/skills` in Codex.

## Integration principles

- Verify current official documentation before changing paths or metadata, and update the "Paths verified" date.
- Keep agent-specific files short and point to canonical guidance.
- Never overwrite existing project instructions; merge.
- Install only the skills a project needs. Every installed description consumes context budget.
- State tested versions and known limitations.
