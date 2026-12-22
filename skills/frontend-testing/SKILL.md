---
name: frontend-testing
description: Plan and write frontend tests that catch real regressions, from unit and component tests to integration, end-to-end, accessibility, and visual tests, using user-facing queries and deterministic setups. Use when adding tests, fixing flaky tests, reproducing a regression, or deciding how to verify a change. Don't use to replace inspecting the running app; tests complement it.
license: MIT
---

# Frontend Testing

A good test fails when users would notice a break, and passes through refactors they would not notice. Test behavior through the interface users and callers see.

## When to use

- Adding or changing behavior that should not silently regress.
- Reproducing a bug before fixing it.
- Fixing flaky or brittle tests.
- Planning verification for a feature or release.

## When not to use

- As the only evidence that a UI works. Tests do not see visual breakage, focus problems, or layout at real viewports unless written to; pair them with a check in the running app (`visual-quality-review`).

## Choose the layer

| Layer | What it proves | Typical tools | Write for |
|---|---|---|---|
| Unit | Pure logic is correct | Vitest, Jest | Domain rules, formatting, parsers, reducers, validation schemas |
| Component | A component behaves correctly for its inputs and interactions | Testing Library (React, Vue, Svelte, Angular), Vitest browser mode, Angular TestBed | Shared components, complex widgets, state transitions |
| Integration | Components, data layer, and routing work together | Testing Library with mocked network (MSW), framework test utilities | Feature flows within one page, including loading and error states |
| End-to-end | The deployed system works for a real journey | Playwright, Cypress | A few critical journeys: sign-in, checkout, core create/edit flows |
| Accessibility | No detectable violations in rendered states | axe via `@axe-core/playwright` or `jest-axe`/`vitest-axe` | Key pages and widgets, in their open and error states |
| Visual regression | Pixels did not change unexpectedly | Playwright screenshots, Storybook-based services | Design-system components and stable, high-value pages |

Weight toward the cheapest layer that can catch the failure. Keep end-to-end tests few and focused on journeys whose breakage would be severe.

## Workflow

1. **Name the risk.** What would break, for whom? That decides the layer.
2. **For bugs, write the failing test first,** confirm it fails for the reported reason, then fix.
3. **Arrange realistic inputs:** typical, empty, long, invalid, unauthorized, slow, and failed responses as relevant.
4. **Act like a user:** click, type, and navigate through the public interface.
5. **Assert on outcomes users see:** text, roles, accessible names, URL, focus, network requests made.
6. **Make it deterministic:** control time, randomness, network, and animation.
7. **Run the project's full check set** (lint, typecheck, tests, build) before reporting.

## Rules

- Query by role and accessible name first (`getByRole('button', { name: 'Save' })`), then label, then text. Use test IDs only when no accessible handle exists, which is often a sign the UI needs one.
- Do not assert on implementation details: internal state, private methods, component instance props, CSS class names, or call counts of internal functions.
- Mock at the network boundary (MSW or the framework's request mocking), not by stubbing your own modules, so the data layer is exercised.
- Wait for outcomes (`findBy…`, `expect.poll`, auto-waiting locators), never fixed sleeps.
- Each test sets up its own data and can run alone and in any order.
- Snapshot tests only for small, stable output where a diff is reviewable; never as the main assertion for a component.
- A flaky test is a bug. Find the race (unawaited promise, animation, shared state, real time) instead of adding retries.
- Do not test the framework or third-party libraries.

## Quality gates

- New or changed behavior has a test at the cheapest layer that would catch its failure.
- Bug fixes include a regression test that failed before the fix.
- Tests use accessible queries and network-boundary mocks.
- Failure, empty, and permission cases are covered where the feature has them.
- The full test suite, lint, typecheck, and build pass, and the report lists the commands run.

## References

- [Quality checklist](references/quality-checklist.md): includes a test-plan template.
