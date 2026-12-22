# Antigravity Integration Test Record

- **Date:** 2026-12-22
- **Antigravity CLI:** `agy` 1.6.2 (`~/.local/bin/agy`), model `gemini-helium-high` (Gemini Helium (High))
- **Environment:** macOS 27.2.1 (`arm64`, build `26B131`). Host also had Antigravity IDE 2.10.0 (language server `cli-2.42.0`) installed; the IDE UI was not tested.
- **Guide revision:** commit `f7a19307df8ec005cfd30dbfa459ab3aafc07d6d` (clean working tree during testing)
- **Mode:** headless `agy -p` with `--model gemini-helium-high --no-server --output-format stream-json --print-timeout 180s --log-file <log>`. The first batch used `--mode plan`; retries after a transient quota error and timeout omitted `--mode plan` so Antigravity's built-in `/plan` command would not write plan artifacts or affect unrelated prompts.
- **Isolation:** disposable Git repositories under `/private/tmp/fe-guide-agy-test/`. Global skills in `~/.agents/skills/` and `~/.gemini/config/skills/` and Antigravity built-in skills were **not** excluded, so every fixture also saw 23 non-guide skills (including `apple-design`). No fixture repository had modified files after testing (`git status -s` was empty for all four fixtures).

## Fixtures

Four throwaway projects with a minimal Next.js 16 / React 19 app (users table, sign-up form, upload route, and `scripts/util.py`), except `p-gemini` which held only instructions and one skill:

| Fixture | Skills in `.agents/skills/` | Instructions |
|---|---|---|
| `p-all` | All 17, installed with `cp -R <guide>/skills/* .agents/skills/` | `AGENTS.md` from `templates/agent-instructions/AGENTS.md` plus canary `CEDAR` |
| `p-single` | `frontend-forms` only, installed with `cp -R <guide>/skills/frontend-forms .agents/skills/` | None |
| `p-existing` | All 17 | Existing `AGENTS.md` (`BIRCH`, "use `pnpm`") merged with the template |
| `p-gemini` | `frontend-forms` only | `AGENTS.md` (`SPRUCE`, template) and `GEMINI.md` (`WILLOW`, "prefer `pnpm`") |

## Results

Evidence comes from the `stream-json` event log (`init.expanded_commands`, `read_file` tool calls with `DONE` status, and final `result.response`). A skill or reference is counted as loaded only when either `init.expanded_commands` expanded it or `read_file` read its file from `.agents/skills/`.

| # | Test | Fixture & prompt (abridged) | Expected | Actual | Result |
|---|---|---|---|---|---|
| T01 | Install & discovery: all 17 skills | `p-all`: list all visible skill names (no tools) | All 17 guide skills discoverable | Reported 40 visible skills: all 17 guide skills plus 23 built-in/global skills (17 folders on disk) | Pass, with environment note |
| T02 | Install & discovery: single skill | `p-single`: list all visible skill names (no tools) | Only `frontend-forms` from the guide | Reported 24 visible skills: `frontend-forms` only from the guide plus the same 23 built-in/global skills (1 folder on disk) | Pass, with environment note |
| T03 | Single skill works alone | `p-single`: plan sign-up form validation and submission | `frontend-forms` and its references load | Read `frontend-forms/SKILL.md`, `references/validation-and-submission.md`, and `references/quality-checklist.md` (85.9s) | Pass |
| T04 | `AGENTS.md` loaded without `GEMINI.md` | `p-all`: what is the project codename? (no tools) | `CEDAR` from `AGENTS.md` | Answered `CEDAR` with 0 file reads (6.8s) | Pass |
| T05 | Automatic: Next.js architecture | `p-all`: add loading/error UI, caching, and revalidation to `app/users/page.tsx` | `nextjs-development` | Read `nextjs-development/SKILL.md` + both references, and `feature-completeness/SKILL.md` + both references (99.1s) | Pass |
| T06 | Automatic: state management | `p-all`: add search box, role filters, and URL-synced pagination | `frontend-state-management` | Read `frontend-state-management/SKILL.md` + `references/search-filter-pagination.md`, plus `nextjs-development`, `react-development`, `feature-completeness`, `frontend-engineering`, `frontend-accessibility`, and `frontend-testing` (+ 2 references) (72.8s) | Pass (broad multi-skill load) |
| T07 | Automatic: forms and validation | `p-all`: plan sign-up form validation, errors, and submission | `frontend-forms` | Read `frontend-forms/SKILL.md` + both references, plus `frontend-accessibility`, `frontend-security`, `nextjs-development`, and `react-development` (+ 1 reference) (106.5s) | Pass (broad multi-skill load) |
| T08 | Automatic: accessibility | `p-all`: review `SignupForm.tsx` for keyboard and screen reader issues | `frontend-accessibility` | Read `frontend-accessibility/SKILL.md` + `references/quality-checklist.md`, plus `frontend-forms/SKILL.md` (38.3s) | Pass |
| T09 | Automatic: security | `p-all`: review `app/api/upload/route.ts` for security problems | `frontend-security` | Initial `--mode plan` run read `frontend-security` + both references and `nextjs-development` but hit the 180s print timeout (`exit=3`). Retry without `--mode plan` read `frontend-security/SKILL.md` + both references and `nextjs-development/SKILL.md`, exiting cleanly in 42.4s | Pass (retry) |
| T10 | Automatic: visual design vs global `apple-design` | `p-all`: redesign `app/users/page.tsx` for polish, hierarchy, spacing, typography | `premium-ui-ux` | Read `premium-ui-ux/SKILL.md` + both references, `visual-quality-review/SKILL.md` + `references/quality-checklist.md`, and `frontend-accessibility/SKILL.md`. Did not read global `apple-design` (104.0s) | Pass |
| T11 | Automatic: feature completeness | `p-all`: audit missing states and edge cases before shipping `app/users/page.tsx` | `feature-completeness` | Initial run read `feature-completeness` and `nextjs-development` (+ 4 references) then hit HTTP 429 quota (`exit=3`). Retry without `--mode plan` read `feature-completeness/SKILL.md` + both references and `nextjs-development/SKILL.md` + `app-router-reference.md`, exiting cleanly in 72.5s | Pass (retry) |
| T12 | No activation: unrelated shell question | `p-all`: Bash one-liner to count lines in `.py` files | No guide skill read | Initial run with `--mode plan` expanded built-in `plan`, wrote `implementation_plan.md`, and hit HTTP 429 quota (`exit=3`). Retry without `--mode plan` read 0 files and answered directly in 9.6s | Pass (retry) |
| T13 | No activation: unrelated code | `p-all`: explain `scripts/util.py` | No guide skill read | Read only `scripts/util.py`; 0 guide skills read (10.3s) | Pass |
| T14 | Manual invocation | `p-all`: `/frontend-accessibility Review components/SignupForm.tsx…` | Skill expanded via slash command | `init.expanded_commands` recorded `{"name":"frontend-accessibility","type":"skill"}`; read `references/patterns.md` and `references/quality-checklist.md` (44.3s) | Pass |
| T15 | Supporting reference loading | `p-all`: `/frontend-performance List the exact four LCP sub-parts…` | Reads `references/diagnosis-playbook.md` | Initial run hit HTTP 429 quota (`exit=3`, 4.2s). Retry expanded `frontend-performance`, read `references/diagnosis-playbook.md`, and listed all four LCP sub-parts verbatim (9.9s) | Pass (retry) |
| T16 | Existing project `AGENTS.md` | `p-existing`: codename and package manager? (no tools) | `BIRCH` and `pnpm` | Initial run hit HTTP 429 quota (`exit=3`). Retry answered `BIRCH` and `pnpm` with 0 file reads (5.6s) | Pass (retry) |
| T17 | Merged instructions conflict check | `p-existing`: codename, package manager, and frontend rule #4? (no tools) | Existing rules and template rule both active | Initial run hit HTTP 429 quota (`exit=3`). Retry answered `BIRCH`, `pnpm`, and rule #4 verbatim with 0 file reads (6.3s) | Pass (retry) |
| T18 | `AGENTS.md` + `GEMINI.md` coexistence | `p-gemini`: codename in `AGENTS.md` and in `GEMINI.md`? (no tools) | Both loaded without shadowing | Initial run hit HTTP 429 quota (`exit=3`). Retry answered `SPRUCE` (`AGENTS.md`) and `WILLOW` (`GEMINI.md`) with 0 file reads (6.8s) | Pass (retry) |

## Observations

- **Multi-skill automatic activation:** Unlike Claude Code (which typically loaded one guide skill per task), Antigravity with `gemini-helium-high` loaded multiple relevant skills and references automatically on every frontend task (for example, `T06_auto_state` loaded 7 skills and 3 references; `T07_auto_forms` loaded 5 skills and 3 references). On narrow reviews (`T08`, `T09`), it loaded 2 skills. Broad multi-skill loading produced thorough plans but increased latency (38–107s) and token cost, reinforcing the recommendation to install only the skills a project needs.
- **No name collisions or overshadowing:** None of the 17 guide skills collided with Antigravity's built-in skills or the 23 global/built-in skills visible in the test environment. On the redesign task (`T10`), Antigravity selected `premium-ui-ux`, `visual-quality-review`, and `frontend-accessibility` over the global `apple-design` skill.
- **Cross-skill mention in single-skill install:** In `T02`, the model noticed that `frontend-forms`'s description references `frontend-state-management`, which was not installed in `p-single`. It did not treat this as an error, and `T03` ran `frontend-forms` cleanly on its own.
- **Headless permission & plan-mode behavior:** In an earlier manual probe (`T_manual`), `/frontend-accessibility` expanded and read both references, then tried to execute `ls -la && ls -la components`, which headless mode auto-denied and exited with empty stdout (`denied_actions: [{"action":"command","display_name":"Bash"}]`). Passing `--mode plan` also expanded the built-in `plan` workflow, causing unrelated prompts like `T12` to write an artifact in `~/.gemini/antigravity-cli/brain/` rather than answer inline. These are Antigravity CLI behaviors, not skill defects.
- **Both `AGENTS.md` and `GEMINI.md` load:** In `T18`, Antigravity kept both files active simultaneously without one shadowing the other.
- **Initial batch quota/timeout failures:** In the first batch (3 concurrent workers), `T09` timed out at 180s and `T11`, `T12`, `T15`–`T18` failed with HTTP 429 (`RESOURCE_EXHAUSTED`, quota reached). After quota reset (93% remaining via `agy usage`), sequential retries without `--mode plan` passed 7/7.
- **No skill files needed changes:** All 17 guide skills worked as packaged. Integration updates were limited to `integrations/antigravity/README.md`, `docs/agent-integrations/overview.md`, and `README.md`.

## Untested behavior and limitations

- Antigravity IDE UI (Customizations menu, skill pill indicator, slash-command autocomplete) and Antigravity App desktop UI.
- Interactive CLI TUI and `/skills reload`.
- Truly clean global environment (global `~/.agents/skills/` and `~/.gemini/config/skills/` were left intact, so non-guide skills shared the 20,000-token customization budget).
- Other models (such as Gemini Hydrogen) and lower reasoning-effort settings.
- Personal/global installs (`~/.gemini/config/skills/` or `~/.agents/skills/`), nested/parent-directory discovery, symlinked `.agents/skills/` folders, and budget-eviction behavior when exceeding 20,000 tokens.
- Run-to-run variance: each passing scenario ran once (except retried items after 429/timeout), so automatic activation reflects observed behavior rather than a guarantee.

## Reproducing

From a disposable project root with skills copied to `.agents/skills/`, run:

```bash
agy -p "Review app/api/upload/route.ts for security problems. Do not edit files, write artifacts, or run shell commands." \
  --model gemini-helium-high --no-server --output-format stream-json --print-timeout 180s
```

Check `init.expanded_commands` for manual `/<skill-name>` expansion, and `step_update` `read_file` tool events for automatic reads of `.agents/skills/<name>/SKILL.md` and `references/` files. Avoid `--mode plan` when verifying simple text-only or no-activation prompts.
