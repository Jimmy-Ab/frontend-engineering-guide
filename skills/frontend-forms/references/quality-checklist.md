# Forms — Quality Checklist

## Structure

- [ ] Every field has a visible, associated `<label>`; groups use `fieldset`/`legend`.
- [ ] Correct `type`, `inputmode`, `autocomplete`, and `name` attributes.
- [ ] Optional fields marked; unnecessary fields removed.
- [ ] Help text and errors linked with `aria-describedby`.

## Validation

- [ ] Validation timing follows submit / blur / clear-on-fix rules.
- [ ] Messages say what is wrong and how to fix it.
- [ ] Failed submit moves focus to an error summary or the first invalid field.
- [ ] Every important rule is enforced on the server too.
- [ ] Server field errors map to the right fields; unknown shapes fall back safely.

## Submission

- [ ] Submit is disabled only while pending, with visible progress.
- [ ] Double submission creates one record (client guard plus idempotency where it matters).
- [ ] Success shown only after the server confirms.
- [ ] Network and server errors keep input and offer retry.
- [ ] 401/403/409 handled distinctly from validation errors.

## Resilience

- [ ] Unsaved-changes warning for long forms.
- [ ] Multi-step progress persists and the back button works.
- [ ] No sensitive values stored in browser storage.
- [ ] Paste, autofill, and password managers work.

## Verification

- [ ] Completed with keyboard only.
- [ ] Labels, errors, and required state announced by a screen reader.
- [ ] Forced server error and offline submit tested.
