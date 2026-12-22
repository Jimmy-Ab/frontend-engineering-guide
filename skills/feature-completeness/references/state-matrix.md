# State Matrix

For each element that loads data, submits data, or changes over time, decide what each state looks like and how the user leaves it. Fill only the rows that can occur; write the reason for each "N/A".

## Template

| State | Can it occur? | What the user sees | How they leave it |
|---|---|---|---|
| Initial / idle | | | |
| Loading (first load) | | | |
| Refreshing (data already shown) | | | |
| Success with data | | | |
| Empty (nothing yet) | | | |
| No results (filters or search) | | | |
| Partial (some items failed) | | | |
| Validation error | | | |
| Recoverable error (network, 5xx) | | | |
| Unrecoverable error | | | |
| Unauthorized / forbidden | | | |
| Not found | | | |
| Pending mutation | | | |
| Offline | | | |
| Stale or conflicting data | | | |

## Worked example: "Invite teammate" dialog

| State | Can it occur? | What the user sees | How they leave it |
|---|---|---|---|
| Idle | Yes | Email field, role select (default "Member"), Send button | Fill in and send, or close |
| Validation error | Yes | Inline message under the field, e.g. "Enter an email address like name@company.com"; focus moves to the first invalid field | Correct the input |
| Pending mutation | Yes | Send button shows a spinner and "Sending…", is disabled; fields stay editable | Wait; closing the dialog does not cancel the server request |
| Success | Yes | Dialog closes; toast "Invitation sent to a@b.com" announced via a live region; pending-invites list shows the new row | Automatic |
| Conflict | Yes | Inline: "a@b.com is already a member" | Edit the email or close |
| Forbidden | Yes, if role changed mid-session | Inline: "You no longer have permission to invite people. Ask a workspace admin." | Close |
| Recoverable error | Yes | Inline banner: "Couldn't send the invitation. Check your connection and try again." Input preserved | Retry |
| Loading, empty, no results | N/A | No data is loaded by this dialog | — |
| Offline | Covered by recoverable error | Same as above | Retry |

## Guidance

- Show a loading indicator only after a short delay (about 300 ms) to avoid flashes; reserve layout space so content does not jump.
- When refreshing data already on screen, keep showing it with a subtle indicator rather than replacing it with a skeleton.
- Error copy states what happened and what to do next, in the user's terms. Never show raw error objects, stack traces, or status codes alone.
- Every non-idle state needs an exit. A state with no way out is a bug.
