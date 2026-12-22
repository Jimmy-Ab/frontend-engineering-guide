# Testing — Quality Checklist

## Coverage

- [ ] Each changed behavior has a test at the cheapest layer that catches its failure.
- [ ] Bug fixes include a regression test that failed before the fix.
- [ ] Success, empty, validation error, server error, and permission cases covered where relevant.
- [ ] Critical journeys covered end to end (few, focused).
- [ ] Key screens and widgets scanned with axe in their interactive states.

## Quality

- [ ] Queries use roles and accessible names; test IDs only as a last resort.
- [ ] No assertions on internal state, private functions, or class names.
- [ ] Network mocked at the boundary, not by stubbing internal modules.
- [ ] No fixed sleeps; tests wait for observable outcomes.
- [ ] Time, randomness, and animation controlled.
- [ ] Tests are independent and order-agnostic.
- [ ] No retries used to hide flakiness.

## Run

- [ ] Lint, typecheck, unit/component tests, end-to-end tests (where present), and production build pass.
- [ ] Commands and results recorded in the report.

## Test plan template

```markdown
## Risk
<what could break and who would notice>

## Cases
| Case | Layer | Setup | Expected outcome |
|---|---|---|---|
| Happy path | Integration | 3 invoices returned | List shows 3 rows with names and totals |
| Empty | Integration | 0 invoices | Empty state with "Create invoice" |
| Server error | Integration | 500 response | Error message with Retry; Retry refetches |
| Forbidden | E2E | Viewer role | Create button absent; direct POST returns 403 |

## Not covered
<cases intentionally left to manual checks and why>
```
