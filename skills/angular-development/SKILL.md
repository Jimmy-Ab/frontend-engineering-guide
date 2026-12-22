---
name: angular-development
description: Build Angular applications with standalone components, signals, built-in control flow, dependency injection, typed or signal-based forms, functional guards and interceptors, and SSR with hydration, with notes for Angular 17 to 22. Use for Angular components, services, signals versus RxJS, routing, forms, change detection, or Angular SSR. Don't use for generic TypeScript or non-Angular frameworks.
license: MIT
---

# Angular Development

Modern Angular is standalone, signal-based, and increasingly zoneless. Older codebases mix NgModules, zone.js, and RxJS-heavy state. Match the project's version and conventions, and move toward current patterns only within the agreed scope.

Reviewed against Angular 22.3 (December 2026).

## When to use

- Components, templates, services, and dependency injection.
- Choosing signals versus RxJS, and change detection strategy.
- Routing, guards, resolvers, HTTP interceptors.
- Forms and Angular SSR/hydration.

## When not to use

- General state ownership questions without Angular specifics: `frontend-state-management`.

## Workflow

1. Check the Angular version (`@angular/core`), whether the app is standalone or NgModule-based, zoneless or zone.js (`provideZonelessChangeDetection` or `zone.js` in polyfills), the default change detection strategy, the forms approach, and the test runner.
2. Generate code with the Angular CLI so it follows the project's schematics and defaults.
3. Model component state with signals (`signal`, `computed`); expose inputs and outputs with `input()`, `output()`, and `model()` in new code on supported versions.
4. Load data through services with `HttpClient` (or `httpResource`/`resource` where the project uses them), handling loading and error states explicitly.
5. Use RxJS where streams and composition are the point (websockets, complex event coordination, cancellation with `switchMap`); bridge with `toSignal`/`toObservable`.
6. Protect routes with functional guards for navigation UX; enforce authorization on the server.
7. Test with the project's runner and Angular Testing Library or `TestBed`, through rendered behavior.

## Rules

- **Standalone components** are the default (Angular 19+). Do not add NgModules to standalone apps.
- **Built-in control flow** (`@if`, `@for`, `@switch`, `@defer`) instead of `*ngIf`/`*ngFor` in new templates (Angular 17+). `@for` requires a `track` expression using a stable identity.
- **Signals for state, `computed` for derived values.** Use `effect` only for side effects that leave the signal graph (logging, imperative DOM or third-party APIs, storage), not to set other signals; use `linkedSignal` or `computed` instead.
- **Change detection:** zoneless apps rely on signals, events, and async pipe to schedule updates; mutating plain fields from timers or callbacks will not refresh the view. Use `OnPush` (the default for new components in recent versions) and immutable inputs.
- **Subscriptions** end with `takeUntilDestroyed()`, the `async` pipe, or `toSignal`. No manual subscriptions without teardown.
- **Dependency injection** with `inject()`; provide services at the narrowest scope that works (`providedIn: 'root'` for app-wide singletons).
- **Forms:** Signal Forms (`@angular/forms/signals`) are Angular's newer forms API, and typed reactive forms remain fully supported. Use whichever the project uses; do not mix approaches within one form. Template-driven forms only for simple cases.
- **HTTP:** functional interceptors for auth headers and error handling; never put secrets in the client.
- **Security:** Angular sanitizes `[innerHTML]` and URL bindings. Never pass untrusted content to `bypassSecurityTrust*`.
- **SSR:** with `@angular/ssr`, avoid direct `window`/`document` access during server rendering (use `afterNextRender` or platform checks), and enable hydration; use `@defer` for heavy, below-the-fold content.
- **Accessibility:** use Angular CDK (`a11y`, `overlay`, `listbox`) or Angular Material for complex widgets; manage focus on route changes.

## Quality gates

- New code follows the project's version-appropriate conventions (standalone, control flow, signal inputs).
- No `effect` writing to signals where `computed` or `linkedSignal` works.
- Every subscription has teardown.
- Views update correctly under the app's change detection mode (zoneless or OnPush).
- Route guards are paired with server-side authorization.
- `ng build` (and SSR build if used), lint, and tests pass.

## References

- [Quality checklist](references/quality-checklist.md)

Framework APIs change. Confirm version-specific behavior in the official Angular documentation (angular.dev) for the installed version.
