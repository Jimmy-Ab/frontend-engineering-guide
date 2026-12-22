---
name: svelte-development
description: Build Svelte 5 components with runes ($state, $derived, $effect, $props), snippets, and accessible transitions, and SvelteKit apps with load functions, form actions, server-only modules, hooks, and SSR-safe state, with SvelteKit 2 to 3 notes. Use for Svelte or SvelteKit components, routing, data loading, forms, or migrations from Svelte 4. Don't use for other frameworks.
license: MIT
---

# Svelte and SvelteKit Development

Svelte 5 replaced implicit reactivity with explicit runes. SvelteKit 3 removed several legacy APIs. Mixing syntax from different versions is the most common source of broken Svelte code, so **check the installed versions first**.

Reviewed against Svelte 5.63 and SvelteKit 3.6 (December 2026).

## When to use

- Svelte components, reactivity, snippets, transitions.
- SvelteKit routing, `load` functions, form actions, server routes, hooks.
- Migrating Svelte 4 or SvelteKit 2 code.

## When not to use

- Non-Svelte frameworks.

## Workflow

1. Check `svelte` and `@sveltejs/kit` versions, whether components use runes or legacy syntax (Svelte 5 supports both per component), and the adapter.
2. In Svelte 5 code, declare state with `$state`, derived values with `$derived`, props with `$props()`, and two-way props with `$bindable()`.
3. Use `$effect` only to synchronize with external systems (DOM APIs, third-party libraries, subscriptions), returning a cleanup function.
4. In SvelteKit, load page data in `+page.server.ts` (server-only: secrets, database) or `+page.ts` (universal), and mutate with form actions in `+page.server.ts`, progressively enhanced with `use:enhance`.
5. Put authentication in `hooks.server.ts` (`handle`) to populate `event.locals`, and authorize in each `load` and action that touches protected data.
6. Verify with a production build and preview, with JavaScript disabled for forms that should work without it.

## Rules

- **Do not mix syntax within a component.** Runes mode uses `$props()` instead of `export let`, `$derived` instead of `$:`, event attributes (`onclick`) instead of `on:click`, and snippets (`{#snippet}`/`{@render}`) instead of slots.
- **`$derived` for computed values,** never an `$effect` that assigns state.
- **Shared reactive state** lives in `.svelte.ts`/`.svelte.js` modules using runes, or in context. Stores remain supported, but prefer runes in new Svelte 5 code.
- **No per-user module-level state on the server.** Module state is shared between requests during SSR; use `event.locals`, `load` data, or context (`setContext`/`getContext`) for request-specific data.
- **Server-only code** goes in `+page.server.ts`, `+layout.server.ts`, `+server.ts`, or `$lib/server` (`#lib/server` in SvelteKit 3); SvelteKit prevents importing these into client code.
- **Private environment variables** never reach client modules; check your version's environment API (SvelteKit 3 deprecates the `$env/*` modules).
- **Form actions and `+server.ts` endpoints are public endpoints:** validate input and authorize every request; return `fail(400, …)` with field errors so forms can show them.
- **`{@html}`** only with sanitized content.
- **Transitions** are short and respect `prefers-reduced-motion` (check it and set duration to 0, or use `prefersReducedMotion` from `svelte/motion` where available).

## SvelteKit 3 changes to watch for

- Configuration moved from `svelte.config.js` into the Vite plugin.
- The `$lib` alias is `#lib`.
- `$app/stores` was removed; use `$app/state`.
- `$env/*` modules are deprecated.
- `invalidateAll` is deprecated in favor of `refreshAll`; `goto` rejects URLs that do not match a route.

Read the official "Migrating to SvelteKit v3" guide and run its migration tooling instead of converting by hand.

## Quality gates

- Each component uses one syntax mode consistently, matching the installed versions.
- No `$effect` used for derived state; effects clean up.
- No request-specific data in server module state.
- Protected data authorized in every `load` and action; inputs validated.
- Forms work with and without JavaScript where progressive enhancement is intended.
- `svelte-check`, lint, tests, and production build pass.

## References

- [Quality checklist](references/quality-checklist.md)

Framework APIs change. Confirm version-specific behavior in the official Svelte documentation (svelte.dev/docs) for the installed version.
