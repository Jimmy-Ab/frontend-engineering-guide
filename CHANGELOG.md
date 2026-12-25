# Changelog

## 1.1.1 - 2026-12-25

### Skills

- `premium-ui-ux` design foundations: added general rules for staggering groups of items (20–50 ms per item, capped, first appearance only) and anchoring menus, popovers, and tooltips to their trigger; the press interaction now scales to about 0.96–0.98 and springs back; linear easing is limited to continuous loops. The `premium-ui-ux` and `visual-quality-review` checklists check these.

## 1.1.0 - 2026-12-25

Installation reliability fixes and new motion guidance.

### Skills

- `premium-ui-ux`: added a motion patterns reference covering 20 transitions (3D tilt, number pop in, text state swap, confetti burst, gooey plus reveal, icon swap, success check, avatar group hover, card stack hover, error state shake, input clear with dissolve, skeleton load and reveal, text reveal, shimmer text, organic shimmer, dropdown menu morph, toast open and close, like button, learn more hover, checkbox check), each with purpose, when to avoid, behavior, timing and easing, accessibility and reduced motion, and performance, plus shared timing tokens and a motion checklist.
- `visual-quality-review`: added a motion section to the review checklist (purpose, consistent timing, immediate state changes, keyboard and touch parity, interruptibility, layout shift, reduced motion, flashing, CPU-throttled smoothness) and motion examples in the severity table.

### Fixed

- Update and removal commands no longer depend on a variable that may be unset. In a new terminal, the v1.0.0 command `rm -rf "$SKILLS_DIR/frontend-forms"` expanded to `rm -rf "/frontend-forms"`. Every command that deletes files now uses `${VAR:?}` and stops with a message if a setting is missing or empty.
- Install commands no longer use brace expansion (`{a,b}`), which failed under `dash`, the default `/bin/sh` on Debian and Ubuntu. They now use POSIX loops.

### Installation

- The guide is kept in a persistent clone (`$HOME/.local/share/frontend-engineering-guide`) pinned to a release tag (`GUIDE_VERSION`) instead of a temporary `/tmp` clone of the default branch.
- Install commands can be run repeatedly: each run replaces skill folders with clean copies.
- Added commands to install selected or all skills, verify the installation (`N of 17 guide skills installed`), update installed guide skills without touching other skills, remove one skill, and remove the guide completely.
- README shows the same commands as the quick start and links directly to installing, verifying, updating, and removing.
- README adds copy-paste install commands for the third-party `skills` CLI, with one set per framework (Next.js, React, Vue, Nuxt, Angular, Svelte), universal-only, and all skills, plus flags for global and Codex installs.
- Integration guides link to the quick start instead of keeping separate install commands.
- The quick start states the covered platforms: macOS and Linux with bash, zsh, or POSIX `sh`. Windows is not covered.

### AGENTS.md template

- The guide's section is wrapped in `<!-- frontend-engineering-guide:start -->` and `<!-- frontend-engineering-guide:end -->` markers and uses second-level headings, so it fits into an existing `AGENTS.md`.
- Removed the internal "merge this section" note that was copied into projects.
- Added commands to add the section (never overwrites; re-running does nothing), update it in place, and remove only the section. Update and removal change nothing unless the file has exactly one start marker followed by one end marker.

## 1.0.0 - 2026-12-22

### Skills

- Rewrote all 17 skills with skill-specific workflows, rules, and quality gates, replacing a workflow and gate list that had been copied identically into every skill.
- Descriptions now state what each skill does, when to use it, and when not to (naming the better skill).
- Replaced 17 identical checklists with skill-specific checklists, and linked each from its skill.
- Made every skill self-contained: removed links to `docs/` that broke when a skill was copied into an agent's skills folder.
- Added focused references: rendering, data fetching, and SEO; state matrix; project structure; widget accessibility patterns; form validation and submission; performance diagnosis; security threats and mitigations; search, filtering, and pagination; design foundations; visual review report template; Next.js App Router reference.
- Added version notes reviewed against Next.js 16.5, React 19.3, Vue 3.5, Nuxt 4.7, Angular 22.3, Svelte 5.63, and SvelteKit 3.6.
- `svelte-development` now covers SvelteKit explicitly.

### Integrations

- Tested the Claude Code integration with Claude Code 2.1.339 (headless): discovery, automatic and manual activation, non-activation for unrelated tasks, reference loading, and `CLAUDE.md`/`AGENTS.md` loading. Added a test record, an install-all command, and corrected limitations (listing budget, one skill per task, `/reload-skills`).
- Tested the Codex integration with Codex CLI 0.179.0 (stable) and 0.179.0-alpha.5.1: discovery, `AGENTS.md`, explicit `$skill` invocation, and reference loading passed; automatic activation was inconsistent, so the docs recommend explicit invocation.
- Tested the Antigravity integration with `agy` 1.6.2 (headless): 18 of 18 scenarios passed, including `AGENTS.md`/`GEMINI.md` coexistence. Antigravity often loads several skills per task.
- Deferred Cursor: it is not tested or supported in this release, and its notes are marked as unverified.
- Verified discovery paths for Claude Code, Codex, and Antigravity against official documentation and added a compatibility table that separates "paths verified" from "tested", plus a table of observed automatic-activation differences.
- Claude Code adapter now imports `AGENTS.md` with `@AGENTS.md`; Claude Code ignores `AGENTS.md` when a `CLAUDE.md` exists.
- Removed the redundant Antigravity `GEMINI.md` and Codex `AGENTS.md` copies; added one consuming-project template at `templates/agent-instructions/AGENTS.md`, which states that project-specific instructions take precedence.

### Documentation

- Framework guides and the feature definition of done now link to their canonical skill content instead of maintaining parallel copies.
- Updated repository architecture, quick start (with install commands and a full task-to-skill table), README, and contributing guide.
- Replaced placeholder design tokens with a complete, contrast-checked example.
- Quick start now uses the real clone URL and documents updating and removing skills.

### Security and community

- `SECURITY.md` now directs vulnerability reports to GitHub private vulnerability reporting (enabled for the repository) and separates them from ordinary bug reports.
- `CODE_OF_CONDUCT.md` lists how to report conduct concerns and security issues.

### Licensing

- Restored the MIT license's missing limitation-of-liability paragraph.
- `LICENSE-DOCS` now contains the full CC BY 4.0 legal code instead of a summary.

### Tooling

- `validate_skills.py` now enforces the Agent Skills name and description constraints, allowed frontmatter keys, links staying inside the skill, linked references, and body length.
- Added `check_links.py` for relative links across all Markdown files.
- `build_catalog.py --check` detects catalog drift without relying on git.
- Added tests for the scripts; CI runs tests, validation, link checks, and the catalog check with read-only permissions.
- CI uses `actions/checkout@v7` and `actions/setup-python@v7` (Node.js 24 runtime).

### Foundation

- Initial repository foundation and documentation.
- Initial set of 17 frontend engineering skills.
- Framework and AI-agent integration guidance.
- Validation and catalog scripts.
