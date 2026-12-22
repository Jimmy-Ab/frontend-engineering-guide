# Contributing

Thank you for helping improve Frontend Engineering Guide.

## Before proposing a change

- Search for existing guidance to avoid duplication.
- Decide where the change belongs: a skill (operational standard), `docs/` (vision, principles, overviews), or an integration (agent discovery and install).
- Prefer practical, verifiable guidance over personal preference.
- Explain the problem the change solves and any trade-offs.

## Skill requirements

Every skill must:

- Follow the [Agent Skills specification](https://agentskills.io/specification): `name` matches the folder (lowercase, digits, single hyphens, at most 64 characters); `description` is a single line under 1024 characters.
- Have a description that says what the skill does, when to use it, and when not to (naming the better skill). Keep it short; agents load every description into a limited budget.
- Be self-contained: link only to files inside its own folder, and refer to other skills by name.
- Link every file in `references/` from `SKILL.md`.
- Contain: when to use, when not to use, a skill-specific workflow, rules, verifiable quality gates, and references.
- Keep `SKILL.md` well under 500 lines; move detail into focused reference files.
- Avoid requiring a specific library unless the skill is framework- or tool-specific, and prefer the project's existing choices.
- State the framework version it was reviewed against when it contains version-sensitive guidance.

Do not make skills longer for its own sake. Remove generic advice that any competent agent already follows.

## Quality bar

Changes should be accurate, inclusive, maintainable, framework-aware, and grounded in real implementation needs. Avoid absolute rules where context matters; explain exceptions and decision criteria. Cite official documentation for version-specific claims in your pull request.

## Checks

Requires Python 3.9 or newer; no dependencies.

```bash
python3 scripts/validate_skills.py      # Agent Skills spec and portability rules
python3 scripts/check_links.py          # relative links in all Markdown files
python3 scripts/build_catalog.py        # regenerate docs/SKILL_CATALOG.md
python3 -m unittest discover -s scripts # tests for the scripts
```

CI runs the same checks and fails if the catalog is out of date (`build_catalog.py --check`).

## Agent integrations

- Verify paths against the agent's official documentation and update the "Paths verified" date in [the integration overview](docs/agent-integrations/overview.md).
- Mark an integration "Tested" only after installing the skills in that agent and confirming discovery, automatic and manual activation, and reference loading. Record the agent version.

## Pull requests

Include:

1. The problem and intended outcome.
2. The affected standards or skills.
3. Important trade-offs.
4. Validation performed.
5. Any compatibility or migration considerations.
