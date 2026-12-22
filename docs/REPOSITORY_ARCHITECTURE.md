# Repository Architecture

## Architectural goals

The repository maintains one authoritative set of standards while supporting different frameworks and AI agents. Skills are independently consumable, composable, and discoverable without loading the entire documentation set into every task.

## Source-of-truth model

Skills are copied into other projects one folder at a time, so they cannot depend on files outside their own folder. That determines where each kind of content lives:

| Location | Holds | Authoritative for |
|---|---|---|
| `skills/<name>/` | `SKILL.md` plus `references/` | Operational standards: workflows, rules, checklists, patterns |
| `docs/` | Vision, philosophy, architecture, framework overviews, integration notes | Project direction and principles; links into skills for operational detail |
| `integrations/` | Per-agent discovery paths, install steps, test status | How each agent finds the skills |
| `templates/` | Optional starting files for consuming projects | Nothing; examples only |
| `scripts/` | Validation, link checking, catalog generation, and their tests | Repository consistency |

Rules:

- Each standard has one home. If a document in `docs/` needs operational detail, it links to the skill reference rather than repeating it.
- Skills link only to files inside their own folder. Related skills are referenced by name (for example "use `frontend-forms`"), not by path. `scripts/validate_skills.py` enforces this.
- Integration folders never copy skill content.

## Skill structure

```text
skills/<skill-name>/
├── SKILL.md              # frontmatter, scope, workflow, rules, quality gates, links
└── references/
    ├── quality-checklist.md
    └── <topic>.md        # focused detail loaded only when needed
```

- Frontmatter follows the [Agent Skills specification](https://agentskills.io/specification): `name` matches the folder, `description` states what the skill does, when to use it, and when not to.
- `SKILL.md` stays well under 500 lines; detail moves to `references/`.
- Every reference file is linked from `SKILL.md` (enforced).
- Sections: when to use, when not to use (naming the better skill), workflow, rules, quality gates, references.

## Dependency boundaries

- Universal skills do not depend on a specific framework.
- Framework skills cover framework-specific behavior and refer to universal skills by name instead of duplicating them.
- Integrations adapt discovery and instruction entry points; they do not redefine standards.
- Templates are optional and should not be assumed to fit every project.

## Repository tree

```text
frontend-engineering-guide/
├── README.md, AGENTS.md, CHANGELOG.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md, SECURITY.md
├── LICENSE (MIT), LICENSE-DOCS (CC BY 4.0)
├── docs/
│   ├── PROJECT_VISION.md, ENGINEERING_PHILOSOPHY.md, REPOSITORY_ARCHITECTURE.md
│   ├── SKILL_CATALOG.md          # generated
│   ├── getting-started/  design-system/  engineering/  frameworks/
│   ├── agent-integrations/  contributing/
├── skills/                       # 17 self-contained skills
├── integrations/
│   ├── claude-code/  codex/  antigravity/
│   ├── cursor/                   # deferred: unverified notes, not supported
├── templates/
│   ├── agent-instructions/  design-tokens/  project-setup/
├── scripts/
│   ├── validate_skills.py  check_links.py  build_catalog.py  test_scripts.py
└── .github/workflows/validate.yml
```

## Distribution strategy

Skills are distributed by copying folders. A CLI or package can be added after the skill format and integration requirements have been validated with real users. Avoid a monorepo toolchain or package publishing system until there is a demonstrated need.

## Compatibility policy

Agent discovery paths and supported metadata change. Verify official agent documentation before each release and record the date in the [integration overview](agent-integrations/overview.md). Never claim compatibility that has not been tested.
