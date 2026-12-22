---
name: frontend-forms
description: Build accessible, resilient forms with clear validation, error recovery, and safe submission. Use when creating or changing data entry, sign-up or checkout flows, validation rules, multi-step wizards, autosave, or server error handling. Don't use for search and filter inputs (use frontend-state-management) or simple one-button actions.
license: MIT
---

# Frontend Forms

A form is complete when people can fill it in quickly, understand every error, recover without retyping, and never submit twice by accident, and when the server treats its input as untrusted.

## When to use

- Any data-entry UI: sign-up, settings, checkout, creation and edit forms, wizards.
- Changing validation rules or the submission contract.

## When not to use

- Search boxes and filter panels: `frontend-state-management` (URL state, debouncing).
- A single action button with no input: `feature-completeness` covers its states.

## Workflow

1. **Define the contract.** Fields, types, required/optional, constraints, defaults, and the server request and response, including how the server reports field errors. One schema shared between client and server is ideal where the stack allows it.
2. **Cut fields.** Every field costs completion. Remove what is not needed, mark optional fields "(optional)" rather than marking required ones with asterisks alone, and group related fields.
3. **Use native semantics.** Correct `type`, `inputmode`, `autocomplete`, `name`, and a visible `<label>` for every field. Use `fieldset`/`legend` for radio and checkbox groups.
4. **Validate at the right time** (see [validation and submission](references/validation-and-submission.md)): on submit always, on blur for format rules, while typing only to clear an existing error or for live constraints like password rules.
5. **Submit safely.** Disable repeat submission while pending, show progress, keep the form editable or clearly locked, and make the server operation idempotent where duplicates would hurt.
6. **Handle every outcome.** Field errors from the server mapped to fields; form-level errors in a summary; network failure with retry; success confirmed only after the server responds.
7. **Preserve input** on every recoverable failure, and warn before navigating away from unsaved changes when the form is long.
8. **Verify** with keyboard only, a screen reader, autofill, and a forced server error.

## Rules

- Client validation is for feedback; server validation is for trust. Always both.
- Do not disable the submit button to signal invalid input; let users submit and show what to fix. Disable it only while a submission is pending.
- Errors say what is wrong and how to fix it, next to the field: "Enter a date after today", not "Invalid input".
- On a failed submit, move focus to an error summary (with links to fields) or to the first invalid field.
- Associate help text and errors with `aria-describedby`; set `aria-invalid="true"` on invalid fields.
- Never clear the form on error. Never clear password fields unless security policy requires it.
- Do not block paste, especially in password and one-time-code fields.
- Respect browser autofill and password managers: correct `autocomplete` tokens, stable `name` attributes, no custom inputs that break them.
- Format input tolerantly (accept spaces in card numbers, phone formats); normalize before validating.
- For React, React Hook Form with Zod (or Valibot) is a reasonable default for complex forms; native form handling or framework form actions are often enough for simple ones. Use the project's existing approach first.

## Quality gates

- Every field has a visible label, correct type, and appropriate `autocomplete`.
- Submitting invalid data shows actionable errors and moves focus to them.
- Server-side validation exists for every rule that matters, and server field errors appear on the right fields.
- Double-clicking submit creates one record.
- A network failure keeps all input and offers retry.
- The whole form is operable by keyboard and understandable with a screen reader.

## References

- [Validation and submission](references/validation-and-submission.md): timing, messages, server errors, multi-step, autosave.
- [Quality checklist](references/quality-checklist.md)
