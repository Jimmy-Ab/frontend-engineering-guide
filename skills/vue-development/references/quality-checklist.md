# Vue — Quality Checklist

- [ ] Vue version and API style checked; new code follows the project's style.
- [ ] Props, emits, `defineModel`, and slots typed and explicit.
- [ ] Derived values use `computed`; no watchers syncing state.
- [ ] Reactivity preserved (`toRefs`, `storeToRefs`, getters passed to composables).
- [ ] Watchers and composables clean up requests, timers, and listeners.
- [ ] Props never mutated; parent state changed via emits or `defineModel`.
- [ ] `v-for` keys stable; no `v-if` with `v-for` on one element.
- [ ] SSR-safe IDs via `useId()` for accessibility relationships.
- [ ] Pinia used for shared client state only; server data not duplicated into stores.
- [ ] No `v-html` with untrusted content.
- [ ] `eslint-plugin-vue` and `vue-tsc` pass.
- [ ] Tests assert on rendered behavior.
