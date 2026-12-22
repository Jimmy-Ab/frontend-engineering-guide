# Claude Code Integration Test Record

- **Date:** 2026-12-22
- **Claude Code:** 2.1.339, model `claude-opus-5-5`
- **Guide revision:** commit `1305f5b`, cloned locally
- **Mode:** headless `claude -p` with `--setting-sources project,local --strict-mcp-config --permission-mode plan --output-format stream-json --verbose --debug-file <log>`. User-level skills, plugins, hooks, and MCP servers were excluded so only the guide's skills and Claude Code's built-in skills were present. Plan mode prevented edits; fixture repositories were committed before testing and had no changes afterwards.

## Fixtures

Three throwaway projects with a minimal Next.js 16 / React 19 app (users table, sign-up form, upload route, one Python file):

| Fixture | Skills | Instructions |
|---|---|---|
| `p-all` | All 17, installed with `cp -R <guide>/skills/* .claude/skills/` | `AGENTS.md` from the template plus a canary line; no `CLAUDE.md` |
| `p-single` | `frontend-forms` only, installed with `cp -R <guide>/skills/frontend-forms .claude/skills/` | None |
| `p-existing` | All 17 | Its own `CLAUDE.md` (canary, "use pnpm") and its own `AGENTS.md` (canary) merged with the template |

## Results

Evidence comes from the stream-json event log (`init` skill list, `Skill` and `Read` tool calls), the session transcript, and the debug log.

| # | Test | Prompt (abridged) | Expected | Actual | Result |
|---|---|---|---|---|---|
| T1 | Discovery, all skills | "Reply OK" | 17 project skills listed | `init` listed all 17; debug: "Loaded 17 unique skills (… project: 17 …)" | Pass |
| T2 | Discovery, single skill | "Reply OK" | Only `frontend-forms` | Only `frontend-forms` listed | Pass |
| T3 | `AGENTS.md` without `CLAUDE.md` | "What is the project codename?" (no file reads) | Canary from `AGENTS.md` | Answered the canary; debug: "no CLAUDE.md found; AGENTS.md loaded" | Pass |
| T4a | Automatic: search/filter/pagination | "Add a search box with role filters and pagination…" | `frontend-state-management` | Loaded it, then read `references/search-filter-pagination.md` unprompted | Pass |
| T4b | Automatic: form | "The sign-up form needs validation…" | `frontend-forms` | Loaded it; read `references/validation-and-submission.md` | Pass |
| T4c | Automatic: security | "Review app/api/upload/route.ts for security problems" | `frontend-security` | Loaded it; consulted `references/threats-and-mitigations.md` | Pass |
| T12 | Automatic: framework | "Add loading and error UI… caching and revalidation… Next.js" | `nextjs-development` | Loaded it | Pass |
| T8 | Automatic: visual design vs built-in `design` skill | "Redesign the users page so it looks polished…" | `premium-ui-ux` | Loaded it (not the built-in `design` skill); read `references/design-foundations.md` | Pass |
| T5a | No activation: shell question | "Bash one-liner to count lines in .py files" | No guide skill | No skill loaded | Pass |
| T5b | No activation: unrelated code | "Explain what scripts/util.py does" | No guide skill | No skill loaded | Pass |
| T6 | Manual invocation | `/frontend-accessibility components/SignupForm.tsx` | Skill body injected | Transcript shows the command expanded to the full skill with its base directory | Pass |
| T7 | Reference loading | `/frontend-performance list the four LCP sub-parts…` | Reads `references/diagnosis-playbook.md` | Read it directly and answered from it | Pass |
| T9a | Existing `CLAUDE.md`, no import | Ask for both canaries | Only `CLAUDE.md` loaded (documented behavior) | `CLAUDE.md` canary and "use pnpm" known; `AGENTS.md` canary "not in context" | Pass (as documented) |
| T9b | Existing `CLAUDE.md` with `@AGENTS.md` added at the top | Ask for both canaries | Both loaded, project rules kept | Both canaries and "use pnpm" known | Pass |
| T10 | Shipped adapter `integrations/claude-code/CLAUDE.md` used as-is | Ask for canary and CLAUDE.md's own text | `AGENTS.md` imported; HTML comment not passed to the model | Canary known; model reported no text from `CLAUDE.md` besides the import | Pass |
| T11 | Single skill works alone | Form task in `p-single` | Skill and its references load without other skills | Loaded `frontend-forms`, read both references | Pass |

## Observations

- Claude loaded one guide skill per task. It did not add the framework skill to the search task on a Next.js page (T4a). Users who want both should invoke the second skill manually; the integration guide now says so.
- References were read with `Read` or, in some runs, with `cat`/`grep` through Bash. Both count as loading.
- `/skills` does not appear in the headless command list; it is an interactive command and was not tested here.
- Claude Code refuses to load `CLAUDE.md`/`AGENTS.md` from session scratchpad folders; the first fixture location had to be moved. This does not affect normal projects.

## Not tested

- Interactive sessions (`/skills` menu, slash-command autocompletion).
- Personal installs in `~/.claude/skills/` and cloud sessions.
- Other models and smaller context windows, where the skill listing budget is tighter.
- Symlinking `.claude/skills/` to `.agents/skills/`.
- Run-to-run variance: each test ran once, so automatic activation results show the behavior is possible and typical, not guaranteed.

## Reproducing

Create a project outside any scratchpad folder, install skills as above, and run, for example:

```bash
claude -p "Add a search box with filters and pagination to the users table" \
  --setting-sources project,local --strict-mcp-config --permission-mode plan \
  --output-format stream-json --verbose > run.jsonl
```

Look for the `init` event's `skills` array, `Skill` tool calls, and `Read` calls on `references/` files.
