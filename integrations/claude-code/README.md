# Claude Code Integration

**Status:** paths verified against the official documentation on 2026-12-22. Skill discovery and activation have not yet been tested by the maintainers; see [the compatibility table](../../docs/agent-integrations/overview.md).

## Where Claude Code looks

| Scope | Skills | Instructions |
|---|---|---|
| Project (committed) | `.claude/skills/<skill-name>/SKILL.md` | `CLAUDE.md` or `.claude/CLAUDE.md` |
| Personal (all projects) | `~/.claude/skills/<skill-name>/SKILL.md` | `~/.claude/CLAUDE.md` |

Claude Code also discovers `.claude/skills/` in parent directories up to the repository root, and in nested directories when it works on files there.

Claude Code does **not** read `.agents/skills/`. It reads `AGENTS.md` only when the project has no `CLAUDE.md`; otherwise import it with `@AGENTS.md` in `CLAUDE.md`.

Source: [Claude Code skills](https://code.claude.com/docs/en/skills), [Claude Code memory and AGENTS.md](https://code.claude.com/docs/en/memory).

## Install

From your project root, with this repository cloned at `<guide>`:

```bash
mkdir -p .claude/skills
cp -R <guide>/skills/frontend-engineering <guide>/skills/feature-completeness .claude/skills/
# add the other skills your project needs
```

Instructions:

1. Merge [`templates/agent-instructions/AGENTS.md`](../../templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md` (create it if missing).
2. If the project has a `CLAUDE.md`, add `@AGENTS.md` at the top (see [`CLAUDE.md`](CLAUDE.md)). If it has none, Claude Code reads `AGENTS.md` directly.

If you also use Codex, Cursor, or Antigravity, they read `.agents/skills/`. Keep one copy there and either copy it to `.claude/skills/` or symlink it, and confirm that your setup follows the symlink.

## Activation

- **Automatic:** Claude matches the task against each skill's `description`.
- **Manual:** type `/<skill-name>` (for example `/frontend-accessibility`).

## Verify

1. Run `/skills` and confirm the installed skills are listed.
2. Ask for a task that matches one description (for example "add a search filter to the users table") and confirm the skill is used.
3. Confirm the agent opens the skill's `references/` files when the task needs them.

## Known limitations

- Each skill's description competes for a limited context budget; install only the skills the project needs.
- Skills in `~/.claude/skills/` are not available in cloud sessions; commit project skills to the repository for those.
