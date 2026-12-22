# Validation and Submission

## Validation timing

| Moment | Validate | Why |
|---|---|---|
| While typing (untouched field) | Nothing | Premature errors are hostile |
| While typing (field already shows an error) | Re-check to clear the error as soon as it is fixed | Immediate positive feedback |
| While typing (live constraints) | Password rules, character counts | Users need guidance to compose input |
| On blur | Format and range (email shape, date range) | The user has finished the field |
| On submit | Everything, client then server | The authoritative moment |
| Asynchronous (username taken) | Debounced (about 400 ms) after typing stops, or on blur | Avoid a request per keystroke; cancel stale checks |

## Writing error messages

- Say what is wrong and how to fix it: "Enter a phone number with 10 digits".
- Use the field's label in the summary: "Email: enter an address like name@example.com".
- Do not blame ("You entered an invalid…") or use codes ("ERR_422").
- Keep one message per field; show the most important problem first.

## Mapping server errors

Agree a response shape with the backend, for example:

```json
{ "message": "Some fields need attention.", "fieldErrors": { "email": ["This email is already registered."] } }
```

- Put field errors on fields and the general message in a form-level alert.
- Unknown fields or unexpected shapes fall back to a generic form-level message; never show raw server output.
- 401/403 means a session or permission problem, not a validation problem: explain and offer sign-in, keeping input if possible.
- 409 conflict: explain what changed and offer to reload or overwrite deliberately.
- 5xx and network errors: keep input, offer retry, and say whether anything was saved.

## Preventing duplicate submissions

1. Disable the submit control and show progress while a request is in flight.
2. Ignore further submit events until the request settles.
3. For operations where duplicates cause harm (payments, orders, invitations), send an idempotency key that the server uses to deduplicate. The client-side guard alone is not enough: retries and double requests still happen.

## Multi-step forms

- Show progress ("Step 2 of 4") and step names. Allow going back without losing data.
- Validate each step before advancing, and validate everything again on final submit (server too).
- Persist progress (server draft or session storage) when steps are long; never store sensitive data such as passwords or full card numbers in browser storage.
- Make the URL reflect the step if users might reload or share.
- On final submit failure, take the user to the step containing the error.

## Autosave

- Save after a pause in typing (about 1 s) and on blur, not on every keystroke.
- Show state unobtrusively: "Saving…", "Saved", "Couldn't save — retry". Announce failures.
- Queue or coalesce saves so an older save never overwrites a newer one.
- Handle conflicts if multiple tabs or users can edit.

## Unsaved changes

- Track dirty state by comparing to the last saved values, not by "any field touched".
- Warn on in-app navigation and on tab close (`beforeunload`) only when there are unsaved changes.

## Input details

| Data | `type` / attributes |
|---|---|
| Email | `type="email" autocomplete="email"` |
| Phone | `type="tel" autocomplete="tel"` |
| One-time code | `inputmode="numeric" autocomplete="one-time-code"` |
| New password | `type="password" autocomplete="new-password"`, show/hide toggle |
| Current password | `type="password" autocomplete="current-password"` |
| Postal address | `autocomplete="street-address"`, `postal-code`, `country-name` |
| Numbers that are identifiers (card, account) | `type="text" inputmode="numeric"`, not `type="number"` |
| Dates | Native `type="date"` or an accessible date picker plus a typed text fallback |
