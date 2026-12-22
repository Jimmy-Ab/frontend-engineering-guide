---
name: component-architecture
description: Design component APIs, composition, reuse boundaries, and project folder structure. Use when creating or refactoring shared components, design-system primitives, feature modules, or deciding where code lives. Don't use for one-off page markup (just follow local patterns) or state ownership questions (use frontend-state-management).
license: MIT
---

# Component Architecture

Good component architecture makes the common change easy and the wrong change hard. It is judged by how easily the next person can find, understand, and safely change code, not by how generic it is.

## When to use

- Creating a component other features will use, or a design-system primitive.
- Refactoring a large or tangled component.
- Deciding where a new module, hook/composable, or utility should live.
- Reviewing a component API before it spreads.

## When not to use

- Markup used once on one page: follow the local pattern and keep it inline.
- Deciding where state lives or how it syncs with the server: `frontend-state-management`.

## Workflow

1. **Inventory.** Look for an existing component, primitive, or library component that does the job or nearly does. Extending one beats adding a parallel one.
2. **Classify.** Decide which layer it belongs to:
   - **Primitive**: domain-agnostic UI (Button, Dialog, Field). Lives in the shared UI layer, owns accessibility behavior, styled by tokens.
   - **Pattern**: a composition of primitives used across features (DataTable, EmptyState, ConfirmDialog).
   - **Feature component**: knows the domain (InvoiceList). Lives with its feature.
   - **Route/page**: wires data, layout, and feature components together.
3. **Design the API from the call site.** Write the usage you want first, then the implementation.
4. **Decide state ownership.** Keep state in the lowest component that needs it. Choose controlled, uncontrolled, or both deliberately.
5. **Implement** with accessibility built into primitives so features cannot forget it.
6. **Check the boundaries.** Primitives do not import feature code; features do not reach into each other's internals.
7. **Test** the public behavior (what users and callers see), not internal structure.

## API design rules

- **Composition over configuration.** If a component grows boolean props that switch layouts (`isCompact`, `showHeader`, `withIcon`, `variant2`), split it or accept children and slots instead.
- **Variants are a closed set.** `variant: 'primary' | 'secondary' | 'danger'` beats free-form class overrides. Allow a `className` (or equivalent) escape hatch for layout only.
- **Forward what the platform expects.** Accept and pass through native attributes (`id`, `aria-*`, `disabled`, event handlers) and refs on primitives that wrap native elements.
- **Controlled and uncontrolled.** Inputs that hold state should support `value`/`onChange` (controlled) and optionally `defaultValue` (uncontrolled). Never silently switch between the two.
- **Name events by intent.** `onSelect(item)` or `onDismiss()`, not `onClick` on a non-button concept.
- **No hidden coupling.** A component does not read global state, routes, or feature flags unless that is its stated job. Pass data in.
- **Keep the surface small.** Every prop is a promise you must maintain. Add props when a second caller needs them, not before.

## When to extract

Extract a component or hook when at least one is true:

- The same structure and behavior appear in two or more places and should change together.
- It forms a meaningful boundary (a self-contained piece of UI with its own states).
- It makes a large component readable or testable.

Do not extract when the only gain is fewer lines, or when the copies are likely to diverge. Duplication is cheaper than the wrong abstraction.

## Quality gates

- A new shared component has at least two real call sites, or a design-system mandate.
- Primitives handle keyboard interaction, focus, and accessible names themselves.
- No component exceeds what a reviewer can follow; split by responsibility when it does.
- No import from a feature into the shared UI layer, and no cross-feature reach-ins.
- Public behavior is covered by tests at the level users interact with.

## References

- [Project structure](references/project-structure.md): folder layouts, colocation, and import boundaries.
- [Quality checklist](references/quality-checklist.md)
