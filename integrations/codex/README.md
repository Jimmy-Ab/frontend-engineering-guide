# Codex Integration

**Status:** partially tested with Codex CLI 0.179.0 (stable) and 0.179.0-alpha.5.1 on 2026-12-22. On both versions all 17 skills were discoverable in a disposable project, and explicit `$skill-name` invocation and reference loading worked. Automatic activation was inconsistent across representative frontend tasks. See the [test record](../../docs/agent-integrations/codex-test-report.md) and [compatibility table](../../docs/agent-integrations/overview.md).

## Where Codex looks

| Scope | Skills | Instructions |
|---|---|---|
| Repository | `.agents/skills/` from the current working directory up to the repository root | `AGENTS.md` |
| User | `$HOME/.agents/skills/` | `$CODEX_HOME/AGENTS.md` (defaults to `~/.codex/AGENTS.md`) |
| Admin | `/etc/codex/skills/` | — |

Codex follows symlinked skill folders. It also loads admin skills from `/etc/codex/skills/` and bundled system skills. Sources: [Codex skills](https://developers.openai.com/codex/skills/) and [AGENTS.md instructions](https://developers.openai.com/codex/guides/agents-md).

## Install

From your project root, with this repository cloned at `<guide>`:

```bash
mkdir -p .agents/skills
cp -R <guide>/skills/frontend-engineering <guide>/skills/feature-completeness .agents/skills/
# add the other skills your project needs

# Or install all 17 skills
cp -R <guide>/skills/* .agents/skills/
```

Then merge [`templates/agent-instructions/AGENTS.md`](../../templates/agent-instructions/AGENTS.md) into your project's `AGENTS.md`.

## Activation

- **Manual:** run `/skills` or type `$<skill-name>` (for example `$frontend-forms`).
- **Automatic:** Codex may select a skill when a task matches its name. Since Codex CLI 0.176.0, the initial list omits descriptions by default, which makes matching less reliable. In our CLI tests, only one matching task per version selected its expected skill (the form task on the alpha, the security task on 0.179.0); architecture, accessibility, state-management, and visual-design tasks did not. Invoke the desired skill explicitly when the task needs a particular standard. To include descriptions in the initial list, set `omit_skill_descriptions = false` under `[features]` in `$CODEX_HOME/config.toml` (or `~/.codex/config.toml` with the default home), then restart Codex.

## Verify

1. Run `/skills` and confirm the installed skills are listed (interactive selector; not tested in this report).
2. Invoke one explicitly (`$frontend-accessibility`) and confirm it is followed.
3. Ask for matching and unrelated tasks without naming skills; inspect the transcript for skill and reference reads.

## Known limitations

- In the tested CLI run, all 17 guide skill names appeared in the initial list. Codex documents a default list budget of up to 2% of context; other skills can also appear and consume that budget.
- Automatic skill activation is probabilistic and was inconsistent in the recorded prompts. Explicit `$skill-name` invocation is more reliable in the tested CLI mode.
- `/skills` selector behavior and interactive autocompletion were not tested.
