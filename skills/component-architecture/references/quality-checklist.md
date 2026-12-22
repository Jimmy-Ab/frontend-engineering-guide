# Component Architecture — Quality Checklist

- [ ] Searched for an existing component, primitive, or library component first.
- [ ] Layer chosen (primitive, pattern, feature, route) and file placed accordingly.
- [ ] API designed from real call sites; at least two callers for shared components.
- [ ] No layout-switching boolean props; variants are a closed set.
- [ ] Native attributes, refs, and event handlers forwarded on wrappers of native elements.
- [ ] Controlled/uncontrolled behavior is explicit and consistent.
- [ ] State lives in the lowest component that needs it.
- [ ] No global state, routing, or feature-flag reads hidden inside presentational components.
- [ ] Keyboard behavior, focus management, and accessible names built into primitives.
- [ ] No shared-layer imports from features and no cross-feature internal imports.
- [ ] Public behavior tested; tests do not depend on internal structure.
- [ ] Abstraction justified by reuse or a meaningful boundary, not line count.
