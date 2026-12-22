---
name: frontend-state-management
description: Decide where state lives and how it stays in sync, across local, URL, server-cache, shared client, and persisted state, including search, filtering, sorting, pagination, debouncing, caching, and optimistic updates. Use when adding state, choosing a store or data library, or building list, search, and filter UIs. Don't use for form field validation (use frontend-forms).
license: MIT
---

# Frontend State Management

Most state bugs come from storing the same fact in two places, or from storing a fact in the wrong place. Classify the state first, then pick the smallest owner that can hold it.

## When to use

- Adding state that more than one component reads.
- Choosing between component state, URL, a server-state library, a global store, or browser storage.
- Building search, filter, sort, and pagination.
- Implementing caching, invalidation, optimistic updates, or real-time sync.

## When not to use

- Field values and validation inside a form: `frontend-forms`.

## Classify the state

| Kind | Examples | Owner |
|---|---|---|
| Local UI | Open/closed, hover, input draft, active tab inside a widget | Component state |
| URL | Search query, filters, sort, page or cursor, selected tab or item that users would share or reload | URL path and query parameters |
| Server | Records fetched from an API or database | Server rendering, framework data loaders, or a server-state cache (TanStack Query, SWR, Apollo, Pinia Colada, Angular resources) |
| Shared client | Current user's UI preferences in-session, multi-step wizard progress, a cart before checkout, editor state spanning routes | Context/provide-inject for low-frequency values; a store (Zustand, Pinia, NgRx Signal Store, Svelte shared state) for frequent updates |
| Persisted client | Theme, dismissed hints, drafts | `localStorage`/`IndexedDB` behind a small module, with versioning; never secrets |
| Derived | Totals, filtered lists, validity | Computed from other state during render or with `computed`/`$derived`; **not stored** |

## Workflow

1. **List the facts** the feature needs and classify each with the table above.
2. **Pick one source of truth per fact.** Everything else derives from it. Do not copy server data into a global store "for convenience".
3. **Prefer the URL** for anything a user would expect to survive reload, back/forward, or sharing.
4. **Use the server-state tool the project already has.** Do not hand-roll caching with effects and global stores if a data library or framework loader exists. Do not add one when server rendering and framework loaders already cover the need.
5. **Define freshness and invalidation** for every cached resource: how stale it may be, what invalidates it (time, mutation, event), and what users see during refetch.
6. **Design mutations:** pending state, server confirmation, cache update or invalidation, and rollback for optimistic updates.
7. **Verify** reload, back/forward, two tabs, slow network, and rapid input.

## Rules

- Derived state is computed, never synchronized with an effect or watcher.
- Global stores hold client-owned state only; server data lives in the server-state layer.
- Context is for values that change rarely (theme, current user, locale). High-frequency updates in a broad context re-render everything below it.
- Persisted state is versioned and validated on read; storage can contain stale or tampered data.
- Optimistic updates are for actions that almost always succeed and are easy to reverse (toggle, reorder, like). Show real confirmation for payments, deletes of important data, and anything with side effects outside the app.
- Concurrent requests resolve in any order; guard against stale responses overwriting newer ones.

## Quality gates

- Each fact has exactly one source of truth; no state mirrors another via effects.
- Shareable view state (search, filters, sort, page) is in the URL and survives reload and back/forward.
- Cached server data has a defined invalidation after every mutation that affects it.
- Optimistic updates roll back and notify on failure.
- Rapid input never displays results for an older query.

## References

- [Search, filtering, and pagination](references/search-filter-pagination.md): URL state, debouncing, cancellation, pagination types, and states.
- [Quality checklist](references/quality-checklist.md)
