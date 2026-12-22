# State Management — Quality Checklist

- [ ] Each fact classified (local, URL, server, shared client, persisted, derived).
- [ ] One source of truth per fact; derived values computed, not synchronized.
- [ ] Server data lives in the server-state layer, not copied into a global store.
- [ ] Shareable view state (query, filters, sort, page) lives in the URL, is validated on read, and survives reload and back/forward.
- [ ] Changing filters resets pagination.
- [ ] Search requests debounced; stale responses cancelled or ignored.
- [ ] Previous results remain visible while refetching.
- [ ] Empty and no-results states are distinct.
- [ ] Freshness and invalidation defined for every cached resource.
- [ ] Mutations show pending state, update or invalidate caches, and roll back optimistic changes on failure.
- [ ] Context and stores do not cause broad re-renders on high-frequency updates.
- [ ] Persisted client state is versioned, validated on read, and contains no secrets.
- [ ] Behavior checked with two tabs and a throttled network.
