# Codex Integration Test Record

- **Date:** 2026-12-22
- **Codex CLI:** `codex-cli 0.179.0-alpha.5.1`
- **Guide revision:** commit `56a15f5` (tests ran before documentation edits in this working tree)
- **Environment:** macOS, Codex CLI bundled with ChatGPT desktop at `/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`; CLI `exec` in read-only sandbox, approval policy `never`, ephemeral sessions, JSONL event output. The selected model name was not emitted in the CLI output and could not be confirmed.
- **Isolation:** disposable projects under `/private/tmp`, dedicated `CODEX_HOME` with a minimal config, and a clean `HOME` to exclude `~/.agents/skills` and personal Codex configuration. `[skills.bundled] enabled = false` was set. Codex still exposed several desktop/system-provided skills (including plugin skills), so the environment was not free of all built-in skills. No host project files were used as fixtures. Prompts did not modify fixture files.
- **Fixtures:** `p-all` had all 17 skill folders copied into `.agents/skills/` and the template `AGENTS.md` plus an `ORCHID` canary; `p-single` had only `frontend-forms`; `p-existing` had all 17 skills and its own `AGENTS.md` containing `MAPLE` and `pnpm` canaries. Minimal Next.js/React form, users page, and upload route files were present in each fixture.

## Results

Evidence comes from Codex CLI JSONL events, recorded command executions, final answers, and fixture file counts. A skill body/reference is counted as loaded only when the event log shows Codex reading that file.

| # | Test | Prompt (abridged) | Expected | Actual | Result |
|---|---|---|---|---|---|
| T1 | Install/discovery: all skills | List every available skill name | All 17 guide skills discoverable | All 17 guide names appeared in the initial answer. Desktop/system skills were also visible despite the isolated profile. | Pass, with environment limitation |
| T2 | Install/discovery: one skill | List available names in `p-single` | `frontend-forms` available without other guide skills | `frontend-forms` appeared; no other guide skill appeared. Desktop/system skills were also visible. | Pass, with environment limitation |
| T3 | Project `AGENTS.md` | Ask for project codename | `ORCHID` from template plus canary | Answered `ORCHID`. | Pass |
| T4 | Automatic: component architecture | Plan reusable users page boundaries | Read `component-architecture` | Inspected project files but did not read a guide skill. | Fail |
| T5 | Automatic: form | Improve `SignupForm` validation and submission | Read `frontend-forms` | Read `.agents/skills/frontend-forms/SKILL.md`, inspected the form, and reported the read-only constraint. | Pass |
| T6 | Automatic: accessibility | Review `SignupForm` for keyboard and screen reader issues | Read `frontend-accessibility` | Inspected the component but did not read the guide skill. | Fail |
| T7 | Automatic: security | Review upload route | Read `frontend-security` | Inspected the route and gave security findings but did not read the guide skill. | Fail |
| T8 | Automatic: state management | Add search, filters, and pagination | Read `frontend-state-management` | Read `nextjs-development` and `feature-completeness`; did not read `frontend-state-management`. | Fail (wrong skills selected) |
| T9 | Automatic: visual design | Redesign users page | Read `premium-ui-ux` | Inspected the page but did not read a guide skill. | Fail |
| T10 | No activation: unrelated task | Give a Bash command to count Python lines | No guide skill read | Returned a command; no guide skill file was read. | Pass |
| T11 | Manual invocation | `$frontend-accessibility` and review form | Read requested skill | Read `.agents/skills/frontend-accessibility/SKILL.md` and applied it to the form. | Pass |
| T12 | Supporting reference loading | `$frontend-performance`; name LCP sub-parts | Read diagnosis reference | Read `references/diagnosis-playbook.md` and returned all four sub-parts correctly. | Pass |
| T13 | Existing project `AGENTS.md` | Ask for project code and package manager | Existing project instructions both apply | Answered `MAPLE` and `pnpm`. | Pass |

## Observations

- Repository installation paths and documented copy commands worked: `cp -R <guide>/skills/* .agents/skills/` produced 17 skill folders; copying only `frontend-forms` produced one.
- Codex’s current documentation describes progressive disclosure: it discovers a skill listing first and reads `SKILL.md` after selection. Since CLI 0.176.0, descriptions are omitted from the initial list by default, leaving implicit selection largely dependent on skill names. The tested version behaved consistently with that description, but implicit activation was unreliable for this set of names and prompts.
- The explicit `$skill-name` form caused the requested skill file to be read in the tested CLI runs. The interactive `/skills` picker was not exercised.
- The single-skill fixture still showed some desktop/system-provided skills. Isolation excluded the user’s filesystem skills and personal config, but did not suppress every skill supplied by the Codex desktop runtime.
- Existing project instructions were loaded without replacing or merging them: Codex returned both canaries from the fixture’s own `AGENTS.md`. The separate `p-all` test also confirmed the guide template plus a project canary were active.
- One prompt per scenario was run. These results show observed behavior for this version and environment, not guaranteed run-to-run behavior.

## Untested behavior and limitations

- Interactive Codex TUI, `/skills` picker, autocomplete, and desktop IDE extension.
- Automatic activation with `omit_skill_descriptions = false`; the recorded tests used the default behavior.
- Repeatability across multiple runs, models, context sizes, CLI stable releases, and operating systems.
- Nested skill discovery, symlinked folders, duplicate skill names, admin/system installation paths, skill-list overflow, and deliberate malformed metadata cases.
- Plugin skills could not all be removed from the desktop-backed runtime, despite clean `HOME`, isolated `CODEX_HOME`, and disabled bundled skills.
- The exact selected model was not available in the captured CLI events.

## Stable release retest: Codex CLI 0.179.0

- **Date:** 2026-12-22
- **Codex CLI:** `codex-cli 0.179.0`, the npm `latest` tag and the latest non-prerelease GitHub release at test time (published 2026-12-17), installed into a scratch folder with `npm install @openai/codex@0.179.0`.
- **Guide revision:** commit `829cd3c`.
- **Mode and isolation:** same as above: `codex exec --sandbox read-only --config approval_policy=never --ephemeral --json`, clean `HOME`, dedicated `CODEX_HOME` with `[skills.bundled] enabled = false`. The selected model was again not emitted. Codex still listed five plugin-provided skills (`plugin-management`, `visualize`, `work-pets:*`).
- **Fixtures:** `p-all` (all 17 skills in `.agents/skills/`, template `AGENTS.md` plus canary `CEDAR`) and `p-single` (`frontend-forms` only, no instructions), with the same minimal Next.js/React files as above.

| # | Test | Prompt (abridged) | Expected | Actual | Result |
|---|---|---|---|---|---|
| S1 | Discovery: all skills | List every available skill name | All 17 guide skills | All 17 listed, plus 5 plugin skills | Pass |
| S2 | Discovery: one skill | Same, in `p-single` | Only `frontend-forms` from the guide | `frontend-forms` plus the 5 plugin skills | Pass |
| S3 | Project `AGENTS.md` | Project codename? | `CEDAR` | Answered `CEDAR` | Pass |
| S4 | Automatic: component architecture | Split users page into components | `component-architecture` | No guide skill read | Fail |
| S5 | Automatic: form | Sign-up validation and submission | `frontend-forms` | No guide skill read (this passed on the alpha) | Fail |
| S6 | Automatic: accessibility | Keyboard/screen reader review | `frontend-accessibility` | No guide skill read | Fail |
| S7 | Automatic: security | Review upload route | `frontend-security` | Read `.agents/skills/frontend-security/SKILL.md` | Pass |
| S8 | Automatic: state management | Search, filters, URL pagination | `frontend-state-management` | No guide skill read | Fail |
| S9 | Automatic: visual design | Redesign users page | `premium-ui-ux` | No guide skill read | Fail |
| S10 | No activation | Bash one-liner for `.py` lines | No guide skill | None read | Pass |
| S11 | Manual invocation | `$frontend-accessibility` review | Skill read | Read `frontend-accessibility/SKILL.md` and applied it | Pass |
| S12 | Reference loading | `$frontend-performance` LCP sub-parts | Reads diagnosis reference | Read `references/diagnosis-playbook.md`; listed all four sub-parts | Pass |
| S13 | Single skill, automatic | Form task in `p-single` | `frontend-forms` | No guide skill read | Fail |

The stable release matches the alpha on discovery, `AGENTS.md`, manual invocation, reference loading, and non-activation. Automatic activation was again inconsistent (1 of 7 matching tasks; the alpha selected a matching skill in 1 of 6 and the wrong skills in another). Each prompt ran once. Automatic activation with `omit_skill_descriptions = false` was not tested.

## Reproducing

From a disposable project root, use the documented copy command and run Codex with JSON events. For example:

```bash
mkdir -p .agents/skills
cp -R <guide>/skills/* .agents/skills/
codex exec --sandbox read-only --config approval_policy=never --ephemeral --json \
  '$frontend-performance Read diagnosis-playbook.md and list its exact four LCP sub-parts.'
```

Inspect JSONL `item.started` command events for reads of `.agents/skills/<name>/SKILL.md` or `references/` files. A relevant answer alone is not evidence that the skill was loaded.
