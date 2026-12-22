# Svelte and SvelteKit Guide

Use Svelte 5 runes (`$state`, `$derived`, `$effect`, `$props`) consistently and never mix them with legacy syntax in one component. In SvelteKit, load data in server or universal `load` functions, mutate with progressively enhanced form actions, keep server-only code in server modules, and never store per-user data in module state on the server. SvelteKit 3 removed several legacy APIs; follow the official migration guide.

**Canonical guidance:** the [`svelte-development`](../../skills/svelte-development/SKILL.md) skill and its references. This page is an overview; when they differ, the skill is authoritative.

Last reviewed against Svelte 5.63 and SvelteKit 3.6 (December 2026). Always confirm behavior for the version installed in your project.
