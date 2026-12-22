# Cursor Integration (deferred)

**Status:** deferred. Cursor is **not tested or supported** in this release. These notes record discovery paths read from documentation on 2026-12-22 for future work; they have not been confirmed in Cursor itself. A test attempt with Cursor CLI 2026.12.15 could not run because the account's plan limit was reached. See [the integration overview](../../docs/agent-integrations/overview.md) for supported agents.

As of this review, `cursor.com/docs` redirects to documentation published under the "Grok Build" name at `docs.grok.com`. The paths below come from that documentation. Re-check them before relying on them.

## Where Cursor looks

| Scope | Skills | Instructions |
|---|---|---|
| Project | `.agents/skills/` and `.cursor/skills/` (also in nested directories) | `AGENTS.md`, `.cursor/rules/*.mdc` |
| User | `~/.agents/skills/` and `~/.cursor/skills/` | User rules in settings |

The documentation also states that `.claude/skills/` and `.codex/skills/` are loaded for compatibility.

Sources: [Skills](https://cursor.com/docs/context/skills), [Rules](https://cursor.com/docs/context/rules) (both redirect as noted above).

## Install

From your project root, with this repository cloned at `<guide>`:

```bash
mkdir -p .agents/skills
cp -R <guide>/skills/frontend-engineering <guide>/skills/feature-completeness .agents/skills/
# add the other skills your project needs
```

Then merge [`templates/agent-instructions/AGENTS.md`](../../templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md`.

Optional: if your team prefers Cursor rules over `AGENTS.md`, copy [`project-rules.mdc`](project-rules.mdc) to `.cursor/rules/frontend-engineering-guide.mdc`. Do not use both for the same content. Rule files must use the `.mdc` extension; plain `.md` files in `.cursor/rules/` are ignored.

## Activation

- **Automatic:** the agent selects skills by description.
- **Manual:** type `/` in chat and pick the skill.

## Verify

1. Type `/` in the agent chat and confirm the skills appear.
2. Ask for a task matching one description and confirm the skill is applied.

## Known limitations

- Cloud agents load only synced skills from `~/.cursor/skills/` and the repository's own skill folders; `~/.agents/skills/` stays local.
