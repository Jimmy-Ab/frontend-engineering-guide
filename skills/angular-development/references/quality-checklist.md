# Angular — Quality Checklist

- [ ] Angular version, standalone/NgModule setup, zoneless/zone.js, and forms approach checked.
- [ ] Code generated with the CLI and consistent with project schematics.
- [ ] Signals for state; `computed`/`linkedSignal` for derived values; `effect` only for external side effects.
- [ ] `input()`, `output()`, `model()` used in new components on supported versions.
- [ ] Built-in control flow in new templates; `@for` tracks a stable identity.
- [ ] Views update correctly under zoneless or `OnPush` change detection.
- [ ] Every subscription torn down (`takeUntilDestroyed`, `async` pipe, `toSignal`).
- [ ] Services provided at the narrowest working scope via `inject()`.
- [ ] One forms approach per form; validation errors accessible.
- [ ] Guards for navigation UX; authorization enforced on the server.
- [ ] No untrusted content passed to `bypassSecurityTrust*`.
- [ ] SSR-safe: no direct browser globals during server render; hydration enabled.
- [ ] `ng build`, lint, and tests pass.
