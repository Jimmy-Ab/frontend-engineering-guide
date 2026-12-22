# Codex Integration

**Status:** paths verified against the official documentation on 2026-12-22. Skill discovery and activation have not yet been tested by the maintainers; see [the compatibility table](../../docs/agent-integrations/overview.md).

## Where Codex looks

| Scope | Skills | Instructions |
|---|---|---|
| Repository | `.agents/skills/` in the working directory and every parent up to the repository root | `AGENTS.md` |
| User | `~/.agents/skills/` | `~/.codex/AGENTS.md` |
| Admin | `/etc/codex/skills/` | — |

Codex follows symlinked skill folders. Source: [Codex skills](https://developers.openai.com/codex/skills/).

## Install

From your project root, with this repository cloned at `<guide>`:

```bash
mkdir -p .agents/skills
cp -R <guide>/skills/frontend-engineering <guide>/skills/feature-completeness .agents/skills/
# add the other skills your project needs
```

Then merge [`templates/agent-instructions/AGENTS.md`](../../templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md`.

## Activation

- **Manual:** run `/skills` or type `$<skill-name>` (for example `$frontend-forms`).
- **Automatic:** Codex can select a skill on its own. Since Codex CLI 0.176.0, the initial skill list contains only names and locations, without descriptions, so automatic selection relies mostly on the skill **name**. This guide's skill names describe their domain (`frontend-forms`, `frontend-accessibility`), but mention a skill explicitly when the task does not obviously match a name. To include descriptions again, set `omit_skill_descriptions = false` under `[features]` in `~/.codex/config.toml`.

## Verify

1. Run `/skills` and confirm the installed skills are listed.
2. Invoke one explicitly (`$feature-completeness`) and confirm it is followed.
3. Ask for a matching task without naming the skill and note whether it activates.

## Known limitations

- Automatic activation is name-driven by default (see above).
- The initial skill list has a context budget (about 2% of the context window by default); many installed skills may be truncated.
