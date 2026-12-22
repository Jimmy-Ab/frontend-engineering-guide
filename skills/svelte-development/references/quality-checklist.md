# Svelte and SvelteKit — Quality Checklist

- [ ] Svelte and SvelteKit versions checked; one syntax mode per component.
- [ ] `$state`, `$derived`, `$props`, `$bindable` used correctly in runes mode.
- [ ] `$effect` only for external synchronization, with cleanup.
- [ ] Snippets and event attributes used in runes components (no slots or `on:` directives mixed in).
- [ ] Shared state in `.svelte.ts` modules or context; no per-user module state on the server.
- [ ] Server-only code in server files or the server lib directory; secrets never in client modules.
- [ ] Every `load` and action touching protected data authorizes; inputs validated; `fail()` returns field errors.
- [ ] Forms progressively enhanced with `use:enhance` and work without JavaScript where intended.
- [ ] `{@html}` only with sanitized content.
- [ ] Transitions respect reduced motion.
- [ ] SvelteKit 3 migrations applied (`#lib`, `$app/state`, config in Vite plugin) if on v3.
- [ ] `svelte-check`, lint, tests, and production build pass.
