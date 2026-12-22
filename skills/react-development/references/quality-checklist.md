# React — Quality Checklist

- [ ] React version and React Compiler status checked before using version-specific APIs.
- [ ] Render functions are pure; no side effects or mutations during render.
- [ ] Derived values computed during render, not synchronized with effects.
- [ ] Effects only synchronize with external systems and clean up subscriptions.
- [ ] Data fetching uses the framework or a data library, or handles cancellation and races explicitly.
- [ ] `react-hooks` lint rules pass with no suppressions.
- [ ] State reset via `key` rather than effects where appropriate.
- [ ] List keys are stable data identities.
- [ ] Immutable updates; updater functions where next state depends on previous.
- [ ] Context split by update frequency; no high-frequency state in broad contexts.
- [ ] Memoization justified by profiling or identity needs (or left to the compiler).
- [ ] Pending, error, and empty states handled for async UI.
- [ ] Native elements or accessible primitives used for interaction.
- [ ] Tests use Testing Library role and name queries.
