# Quick Start

## 1. Choose how to use the guide

- **Install skills into a project** so AI agents apply them (most common).
- **Read the standards** as a team reference: start with the [engineering philosophy](../ENGINEERING_PHILOSOPHY.md) and the [skill catalog](../SKILL_CATALOG.md).
- **Open this repository with an agent** to contribute to the guide itself (see [CONTRIBUTING](../../CONTRIBUTING.md)).

The commands below are POSIX shell. They were tested on macOS (bash, zsh, and dash) and Debian Linux (bash and dash). Windows is not covered: PowerShell and `cmd` are not supported, and WSL and Git Bash have not been tested. Run every command from your project root.

## 2. Install skills

Each skill is a self-contained folder that you copy into your agent's skills directory. The guide itself is kept in one permanent local clone, pinned to a release, so you can reuse it across projects and update it later.

### Settings

Set these in every new terminal before running the other commands. Use `SKILLS_DIR=.agents/skills` for Codex and Antigravity, or `SKILLS_DIR=.claude/skills` for Claude Code. Every command that deletes files stops with an error if a setting is missing, rather than acting on the wrong path.

```sh
GUIDE_VERSION=v1.1.1
GUIDE_DIR="$HOME/.local/share/frontend-engineering-guide"
SKILLS_DIR=.agents/skills
```

### Get the guide

Clones the guide the first time and checks out `GUIDE_VERSION`. Safe to run again.

```sh
if [ -d "${GUIDE_DIR:?Set GUIDE_DIR first}/.git" ]; then
  git -C "$GUIDE_DIR" fetch --quiet --tags origin
else
  git clone --quiet https://github.com/Jimmy-Ab/frontend-engineering-guide.git "$GUIDE_DIR"
fi
git -C "$GUIDE_DIR" -c advice.detachedHead=false checkout --quiet "${GUIDE_VERSION:?Set GUIDE_VERSION first}"
```

### Install selected skills

Edit the list to the skills you want (see [step 3](#3-select-skills-by-task)). Re-running replaces those skill folders with clean copies.

```sh
mkdir -p "${SKILLS_DIR:?Set SKILLS_DIR first}"
for skill in frontend-engineering feature-completeness frontend-accessibility; do
  if [ ! -d "${GUIDE_DIR:?Set GUIDE_DIR first}/skills/$skill" ]; then echo "Unknown skill: $skill"; continue; fi
  rm -rf "${SKILLS_DIR:?Set SKILLS_DIR first}/$skill"
  cp -R "$GUIDE_DIR/skills/$skill" "$SKILLS_DIR/"
done
```

### Install all skills

```sh
mkdir -p "${SKILLS_DIR:?Set SKILLS_DIR first}"
for src in "${GUIDE_DIR:?Set GUIDE_DIR first}"/skills/*/; do
  [ -d "$src" ] || continue
  skill=$(basename "$src")
  rm -rf "${SKILLS_DIR:?Set SKILLS_DIR first}/${skill:?}"
  cp -R "$GUIDE_DIR/skills/$skill" "$SKILLS_DIR/"
done
```

### Verify the installation

Counts the guide's skills in `SKILLS_DIR` and reports any without a `SKILL.md`. After installing all skills, expect `17 of 17`.

```sh
installed=0
for src in "${GUIDE_DIR:?Set GUIDE_DIR first}"/skills/*/; do
  skill=$(basename "$src")
  [ -d "${SKILLS_DIR:?Set SKILLS_DIR first}/$skill" ] || continue
  if [ -f "$SKILLS_DIR/$skill/SKILL.md" ]; then installed=$((installed + 1)); else echo "Missing SKILL.md: $skill"; fi
done
echo "$installed of $(ls "$GUIDE_DIR/skills" | wc -l | tr -d ' ') guide skills installed in $SKILLS_DIR"
```

### Add the shared instructions to AGENTS.md

Appends the guide's section, wrapped in `<!-- frontend-engineering-guide:start -->` and `<!-- frontend-engineering-guide:end -->` markers, to `AGENTS.md`. Creates the file if it does not exist. Existing content is never changed, and running it again does nothing.

```sh
TEMPLATE="${GUIDE_DIR:?Set GUIDE_DIR first}/templates/agent-instructions/AGENTS.md"
if grep -q 'frontend-engineering-guide:start' AGENTS.md 2>/dev/null; then
  echo "AGENTS.md already has the guide section."
elif [ ! -f "$TEMPLATE" ]; then
  echo "Template not found: $TEMPLATE"
else
  if [ -s AGENTS.md ]; then printf '\n' >> AGENTS.md; fi
  cat "$TEMPLATE" >> AGENTS.md
fi
```

Claude Code reads `AGENTS.md` only when the project has no `CLAUDE.md`. If the project already has a `CLAUDE.md`, add a line containing `@AGENTS.md` at its top; see the [Claude Code integration](../../integrations/claude-code/README.md). See the [integration overview](../agent-integrations/overview.md) for each agent's details and test status.

## 3. Select skills by task

| Task | Skills |
|---|---|
| General frontend feature | `frontend-engineering`, `feature-completeness` |
| New screen or redesign | `premium-ui-ux`, `visual-quality-review`, `frontend-accessibility` |
| Shared component or folder structure | `component-architecture` |
| Form, sign-up, checkout, wizard | `frontend-forms` |
| Search, filters, pagination, caching | `frontend-state-management` |
| Slow page, large bundle, laggy interaction | `frontend-performance` |
| Auth, user content, uploads, secrets | `frontend-security` |
| Keyboard, screen reader, contrast fixes | `frontend-accessibility` |
| Test strategy or flaky tests | `frontend-testing` |
| Pre-release UI check | `visual-quality-review` |
| Next.js app | `nextjs-development` + `react-development` |
| React (non-Next.js) | `react-development` |
| Vue / Nuxt app | `vue-development` (+ `nuxt-development`) |
| Angular app | `angular-development` |
| Svelte / SvelteKit app | `svelte-development` |

A sensible starting set for most web apps: `frontend-engineering`, `feature-completeness`, `frontend-accessibility`, `premium-ui-ux`, `visual-quality-review`, plus your framework skill.

## 4. Adapt to the codebase

The skills tell agents to inspect your stack before changing anything and to prefer existing patterns. Document deliberate deviations in a project guide (see [`templates/project-setup/PROJECT_GUIDE.example.md`](../../templates/project-setup/PROJECT_GUIDE.example.md)).

## 5. Verify your work

Run the project's lint, typecheck, tests, and production build. For UI changes, inspect the running app at narrow and wide viewports and with the keyboard. The skills ask agents to report what they verified and what they did not; read that section of their reports.

## 6. Update

Installed skills are plain copies and do not update themselves. Keep project-specific changes in your own instructions, not inside skill folders, because updating replaces those folders.

1. Set [the settings](#settings) with the new `GUIDE_VERSION`, then run [Get the guide](#get-the-guide).
2. Replace the guide skills already installed in `SKILLS_DIR`. Other skills in that folder are not touched.

```sh
for src in "${GUIDE_DIR:?Set GUIDE_DIR first}"/skills/*/; do
  [ -d "$src" ] || continue
  skill=$(basename "$src")
  [ -d "${SKILLS_DIR:?Set SKILLS_DIR first}/$skill" ] || continue
  rm -rf "${SKILLS_DIR:?Set SKILLS_DIR first}/${skill:?}"
  cp -R "$GUIDE_DIR/skills/$skill" "$SKILLS_DIR/"
done
```

3. Replace the guide section in `AGENTS.md` with the new template. Everything outside the markers is kept. If the file does not have exactly one start marker followed by one end marker, nothing is changed.

```sh
TEMPLATE="${GUIDE_DIR:?Set GUIDE_DIR first}/templates/agent-instructions/AGENTS.md"
awk -v tpl="$TEMPLATE" '
  BEGIN { if ((getline line < tpl) <= 0) { bad = 1; exit 1 } close(tpl) }
  /<!-- frontend-engineering-guide:start -->/ { s++; if (e) bad = 1; while ((getline line < tpl) > 0) print line; close(tpl); skip = 1; next }
  /<!-- frontend-engineering-guide:end -->/ { e++; if (!s) bad = 1; skip = 0; next }
  !skip
  END { if (bad || s != 1 || e != 1) exit 1 }
' AGENTS.md > AGENTS.md.tmp && cat AGENTS.md.tmp > AGENTS.md || echo "AGENTS.md not changed: check the template path and the markers."
rm -f AGENTS.md.tmp
```

4. In Claude Code, run `/reload-skills` or start a new session.

Skills that a new release removes are not deleted by step 2; the [changelog](../../CHANGELOG.md) lists removals.

## 7. Remove

Remove one skill:

```sh
rm -rf "${SKILLS_DIR:?Set SKILLS_DIR first}/frontend-forms"
```

Remove the guide completely: run these two commands, then remove the `@AGENTS.md` line from `CLAUDE.md` if you added it only for this guide. Project files and skills that are not part of the guide are kept.

```sh
for src in "${GUIDE_DIR:?Set GUIDE_DIR first}"/skills/*/; do
  [ -d "$src" ] || continue
  skill=$(basename "$src")
  rm -rf "${SKILLS_DIR:?Set SKILLS_DIR first}/${skill:?}"
done
rmdir -p "${SKILLS_DIR:?Set SKILLS_DIR first}" 2>/dev/null || true
```

The next command deletes only the lines between the markers, the markers themselves, and the blank lines this guide added at the end of the file. It deletes `AGENTS.md` only if nothing else is left in it.

```sh
awk '
  /<!-- frontend-engineering-guide:start -->/ { s++; if (e) bad = 1; skip = 1; next }
  /<!-- frontend-engineering-guide:end -->/ { e++; if (!s) bad = 1; skip = 0; next }
  skip { next }
  /^$/ { blank++; next }
  { while (blank) { print ""; blank-- } print }
  END { if (bad || s != 1 || e != 1) exit 1 }
' AGENTS.md > AGENTS.md.tmp && cat AGENTS.md.tmp > AGENTS.md || echo "AGENTS.md not changed: it needs exactly one start marker followed by one end marker."
rm -f AGENTS.md.tmp
if [ -f AGENTS.md ] && [ ! -s AGENTS.md ]; then rm AGENTS.md; fi
```

To delete the local copy of the guide as well, run `rm -rf "${GUIDE_DIR:?Set GUIDE_DIR first}"`.
