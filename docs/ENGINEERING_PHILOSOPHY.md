# Engineering Philosophy

## 1. Understand before building

Clarify the user, problem, workflow, constraints, permissions, data, and success criteria. Inspect the current codebase before proposing architecture or replacing existing patterns.

## 2. User experience is a system

UX includes information architecture, content, navigation, feedback, accessibility, performance, responsive behavior, error recovery, and trust. A beautiful first screen cannot compensate for a broken workflow.

## 3. Complete the agreed scope

Distinguish feature depth from feature scope. Implement the agreed capability thoroughly without inventing extra requirements. A feature's completeness includes:
- Functional behavior and business rules.
- All relevant interactions and states.
- Visual and responsive behavior.
- Accessibility.
- Data persistence and integrity.
- Security and permissions.
- Error handling and recovery.
- Verification and maintainability.

## 4. Prefer simplicity with a clear reason

Use the simplest design that satisfies current requirements and foreseeable change. Avoid both duplication and premature abstraction. Do not build generic frameworks for one-off needs.

## 5. Respect framework conventions

Use the framework's strengths and lifecycle correctly. Do not force patterns from another framework. Prefer server rendering and server data access where supported and beneficial; use client-side code for genuinely interactive or browser-dependent behavior.

## 6. Reuse intentionally

Look for existing primitives, components, hooks, utilities, tokens, and patterns before creating new ones. Reuse should improve consistency without creating an abstraction that is harder to understand than the original code.

## 7. Design is deliberate

Typography, spacing, hierarchy, color, surfaces, borders, shadows, radii, motion, and iconography must support comprehension and interaction. Premium quality is restrained, coherent, and product-specific—not synonymous with gradients, glass effects, or cards everywhere.

## 8. Accessibility is a baseline

Use semantic HTML, keyboard-operable controls, visible focus, appropriate names and descriptions, contrast, reduced-motion support, and correct focus management. Prefer native elements and established accessible primitives.

## 9. Security is part of correctness

Treat client input and external data as untrusted. Enforce authorization at trusted boundaries. Never expose secrets or rely on client-side checks for access control.

## 10. Performance is designed, not patched

Control JavaScript, network requests, rendering work, image/font delivery, and data volume. Measure before optimizing and validate user-perceived performance.

## 11. Make states explicit

For each asynchronous or interactive flow, consider idle, loading, success, empty, error, disabled, pending, stale, offline, unauthorized, and retry/recovery states as relevant. Do not implement irrelevant states mechanically.

## 12. Verify reality

Typechecks and tests are important, but they do not prove the UI works. Run the app and inspect the actual interaction when possible. Check responsive layouts and important accessibility behavior. State limitations honestly.

## Decision hierarchy

When principles conflict:
1. Safety, security, privacy, and legal obligations.
2. User needs and correctness.
3. Accessibility and inclusive usability.
4. Reliability and data integrity.
5. Maintainability and consistency.
6. Performance and visual quality.
7. Delivery speed and convenience.

This hierarchy is guidance, not a substitute for context-specific judgment.
