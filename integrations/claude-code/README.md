# Claude Code Integration

**Status:** tested with Claude Code 2.1.339 on 2026-12-22 in headless mode (`claude -p`). Discovery, automatic activation, manual invocation, reference loading, and `AGENTS.md` loading passed. The interactive `/skills` menu was not exercised. See the [test record](../../docs/agent-integrations/claude-code-test-report.md).

## Where Claude Code looks

| Scope | Skills | Instructions |
|---|---|---|
| Project (committed) | `.claude/skills/<skill-name>/SKILL.md` | `CLAUDE.md` or `.claude/CLAUDE.md` |
| Personal (all projects) | `~/.claude/skills/<skill-name>/SKILL.md` | `~/.claude/CLAUDE.md` |

Claude Code also discovers `.claude/skills/` in parent directories up to the repository root, and in nested directories when it works on files there.

Claude Code does **not** read `.agents/skills/`. It reads `AGENTS.md` only when the project has no `CLAUDE.md`; otherwise import it with `@AGENTS.md` in `CLAUDE.md`.

Source: [Claude Code skills](https://code.claude.com/docs/en/skills), [Claude Code memory and AGENTS.md](https://code.claude.com/docs/en/memory).

## Install

Follow the [quick start](../../docs/getting-started/quick-start.md#2-install-skills) with `SKILLS_DIR=.claude/skills`. It covers installing selected or all skills, verifying the installation, and adding the shared section to `AGENTS.md`, plus [updating](../../docs/getting-started/quick-start.md#6-update) and [removing](../../docs/getting-started/quick-start.md#7-remove). Each skill is self-contained, so any subset works on its own.

Instructions:

1. Add the guide section to your project's `AGENTS.md` with the quick start's [AGENTS.md command](../../docs/getting-started/quick-start.md#add-the-shared-instructions-to-agentsmd) (it creates the file if missing and never changes existing content).
2. If the project has **no** `CLAUDE.md`, nothing else is needed: Claude Code reads `AGENTS.md` directly.
3. If the project **already has** a `CLAUDE.md`, add `@AGENTS.md` on its own line at the top and keep your existing content below it (see [`CLAUDE.md`](CLAUDE.md)). Without the import, Claude Code ignores `AGENTS.md`.

If you also use Codex or Antigravity, they read `.agents/skills/`. Keep one copy there and either copy it to `.claude/skills/` or symlink it, and confirm that your setup follows the symlink.

## Activation

- **Automatic:** Claude matches the task against each skill's `description`. In testing, Claude usually loaded **one** skill per task (the closest match). For example, a search-and-pagination task on a Next.js page loaded `frontend-state-management` but not `nextjs-development`.
- **Manual:** type `/<skill-name>` (for example `/frontend-accessibility components/SignupForm.tsx`). Use this to add a second skill, such as the framework skill, to a task.

## Verify

1. In an interactive session, run `/skills` and confirm the installed skills are listed. If a newly copied skill is missing, run `/reload-skills`.
2. Ask for a task that matches one description (for example "add a search filter to the users table") and confirm Claude loads the skill.
3. Ask a question only a reference file answers (for example "/frontend-performance list the four LCP sub-parts") and confirm Claude reads the skill's `references/` file.
4. If you rely on `AGENTS.md`, ask Claude what your project instructions say and confirm it can answer without opening files.

## Known limitations

- Claude Code gives the whole skill listing a budget of about 1% of the model's context window and truncates each description at 1,536 characters. When the listing overflows, descriptions are dropped and automatic activation gets worse. This guide's descriptions are under 450 characters, but other installed skills share the budget. Run `/skill-doctor` to see context cost, and install only the skills the project needs.
- Skills in `~/.claude/skills/` are not available in cloud sessions; commit project skills to the repository for those.
- Claude Code does not load `CLAUDE.md` or `AGENTS.md` from session scratchpad folders; test projects must live elsewhere.
