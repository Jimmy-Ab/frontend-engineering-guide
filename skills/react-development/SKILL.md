---
name: react-development
description: Write idiomatic React components and hooks with pure rendering, clear state ownership, correct effects, Actions and transitions, and accessible composition, for React 18 and 19. Use for React component design, hooks, rendering behavior, effects, refs, context, or React-specific bugs. Don't use for Next.js routing, server components, or caching (use nextjs-development alongside this).
license: MIT
---

# React Development

React rewards components that are pure functions of props and state, with side effects pushed to event handlers and the few effects that synchronize with external systems.

Reviewed against React 19.3 (December 2026). Check the installed version in `package.json`; features marked 19+ do not exist in React 18.

## When to use

- Building or refactoring React components and custom hooks.
- Debugging re-renders, stale values, effect loops, or hydration mismatches.
- Choosing between state, refs, context, and derived values.

## When not to use

- Next.js routing, server components, server actions, caching: `nextjs-development` (use both together in Next.js projects).
- Choosing a global store or data library: `frontend-state-management`.

## Workflow

1. Check the React version, whether the React Compiler is enabled, the project's lint rules (`eslint-plugin-react-hooks`), and existing component patterns.
2. Sketch the component tree and decide where each piece of state lives (lowest common owner).
3. Write the component as a pure function of props and state; compute derived values during render.
4. Put responses to user actions in event handlers. Use an effect only to synchronize with something outside React.
5. Handle async work with the project's data approach (framework loaders, a data library, or React 19 Actions), including pending and error states.
6. Test behavior with Testing Library through roles and names.

## Rules

- **Render is pure.** No mutations of props, state, or module variables during render; no side effects. StrictMode intentionally double-invokes renders and effects in development to expose violations.
- **Derived values are computed, not stored.** If it can be calculated from props or state, calculate it. Do not mirror props into state with an effect.
- **Effects synchronize with external systems** (subscriptions, timers, non-React widgets, browser APIs). Every effect that subscribes returns a cleanup. Data fetching in effects needs cancellation and race handling; prefer the framework's loaders or a data library.
- **Not an effect:** responding to a click or submit (use the handler), resetting state when a prop changes (use a `key`), notifying a parent (call it in the handler).
- **Dependency arrays are honest.** Do not suppress `react-hooks/exhaustive-deps`; restructure instead. In React 19.2+, `useEffectEvent` reads latest values in an effect without re-subscribing.
- **Keys come from data identity,** never array indexes for lists that reorder, insert, or delete.
- **State updates are immutable.** Use updater functions (`setCount(c => c + 1)`) when the next state depends on the previous one.
- **Refs** hold values that do not affect rendering (DOM nodes, timers, latest callback). Do not read or write `ref.current` during render.
- **Context** is for low-frequency values. Split contexts by update frequency; do not put a fast-changing store in a single broad context.
- **Memoization** (`memo`, `useMemo`, `useCallback`) only when profiling shows waste or a stable identity is required. With the React Compiler enabled, avoid manual memoization unless the compiler cannot handle a case.
- **Composition over configuration:** accept `children` and render props or slots instead of growing boolean props.
- **Accessible by default:** native elements first; custom widgets via an accessible primitive library.

## React 19+ features

| Feature | Use for |
|---|---|
| Actions (async functions in `startTransition` or `<form action>`) | Mutations with automatic pending state and error boundaries |
| `useActionState` | Form or action state (result, errors, pending) |
| `useFormStatus` (react-dom) | Pending state inside a form's children, such as the submit button |
| `useOptimistic` | Temporary optimistic UI during an Action, reverted automatically on failure |
| `use(promise)` / `use(context)` | Reading a promise inside Suspense (the promise must come from a cache or a server component, not be created during render) or reading context conditionally |
| `ref` as a prop | Function components receive `ref` directly; `forwardRef` is no longer needed in new code |
| Document metadata | `<title>`, `<meta>`, `<link>` rendered in components are hoisted to `<head>` |
| `<Activity>` (19.2+) | Hide UI while preserving its state instead of unmounting |

Use these only when the project is on React 19. In frameworks (Next.js, Remix/React Router), prefer the framework's integration of Actions.

## Quality gates

- No state that mirrors props or other state through effects.
- Every effect has a reason (external sync) and a cleanup when it subscribes.
- Lint rules for hooks pass without suppressions.
- List keys are stable identities.
- Async UI has pending, error, and empty states.
- Components are tested through user-visible behavior.

## References

- [Quality checklist](references/quality-checklist.md)

Framework APIs change. Confirm version-specific behavior in the official React documentation (react.dev) for the installed version.
