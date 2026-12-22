---
name: vue-development
description: Write maintainable Vue 3 single-file components and composables with the Composition API, correct reactivity, explicit props, emits, and v-model contracts, and Pinia where shared state is needed. Use for Vue components, reactivity bugs, composables, watchers, or component APIs. Don't use for Nuxt routing, data fetching, or server routes (use nuxt-development alongside this).
license: MIT
---

# Vue Development

Vue's reactivity tracks what you read and updates what depends on it. Most Vue bugs come from losing reactivity (destructuring, reassigning) or from using watchers where a computed value belongs.

Reviewed against Vue 3.5 (December 2026). Check the installed version; Vue 2 and Options API codebases need their own conventions.

## When to use

- Building or refactoring Vue single-file components and composables.
- Debugging reactivity, watchers, or component communication.
- Designing props, emits, slots, and `v-model` contracts.

## When not to use

- Nuxt routing, `useFetch`/`useAsyncData`, server routes, rendering modes: `nuxt-development`.
- Choosing where state lives in general: `frontend-state-management`.

## Workflow

1. Check the Vue version, API style (Composition with `<script setup>`, or Options), TypeScript use, store (Pinia), and lint config (`eslint-plugin-vue`).
2. Define the component contract: typed `defineProps`, `defineEmits`, `defineModel` for two-way binding, and slots.
3. Hold local state in `ref` (or `reactive` for objects you will not reassign); derive with `computed`.
4. Use `watch`/`watchEffect` only for side effects in response to changes (fetching, syncing to storage or the URL), with cleanup.
5. Extract reusable stateful logic into composables (`useX`) with clear inputs (accept refs or getters via `toValue`) and cleanup.
6. Test with Vue Testing Library or Vue Test Utils through user-visible behavior.

## Rules

- Prefer `<script setup lang="ts">` and the Composition API in new code, unless the project uses the Options API consistently.
- **Do not lose reactivity:** destructuring a `reactive` object or a store breaks tracking; use `toRefs` or `storeToRefs`. Props destructured in `<script setup>` stay reactive in Vue 3.5+, but pass them to composables as getters (`() => id`).
- **Computed for derived state,** never a watcher that writes to another ref. Computed getters have no side effects.
- **Watchers clean up:** use the `onCleanup` callback (or `onWatcherCleanup` in 3.5+) to cancel stale requests.
- **Props are read-only.** Emit events or use `defineModel` to change parent state.
- **Keys** in `v-for` are stable identities; never combine `v-if` and `v-for` on the same element.
- **Template refs:** use `useTemplateRef` (3.5+) or a ref with a matching name.
- **Stable IDs** for label/input pairs and ARIA relationships come from `useId()` (3.5+), which is SSR-safe.
- **Pinia** for shared client state; keep server data in the data layer (framework fetching or a query library), not duplicated into stores.
- **Avoid `v-html`** with untrusted content; sanitize if unavoidable.
- **Accessible components:** native elements first; use an accessible primitive library (for example Reka UI) for complex widgets.

## Quality gates

- Props, emits, and models are typed and explicit.
- No derived state kept in sync with watchers.
- No reactivity lost through destructuring.
- Watchers and composables clean up subscriptions and requests.
- Lint (`eslint-plugin-vue`) and type checks (`vue-tsc`) pass.
- Behavior tested through the rendered output.

## References

- [Quality checklist](references/quality-checklist.md)

Framework APIs change. Confirm version-specific behavior in the official Vue documentation (vuejs.org) for the installed version.
