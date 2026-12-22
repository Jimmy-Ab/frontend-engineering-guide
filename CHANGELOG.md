# Changelog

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
