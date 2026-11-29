# Threshold of success

## TOS-01

The customer accepts the core flow, where a team member puts a query and its response on the shared board and another member sends a new query with selected responses as its context, by the end of Week 5.

- **Status:** Missed
- **Measure:** the customer's `DEC-nnn` accepting `US-01`, `US-04`, and `US-05`, which together make the core flow, at the Week 5 meeting, recorded in [decisions.md](decisions.md), by the end of Week 5.
- **Outcome:** the customer accepted `US-01` in [DEC-022](decisions.md#dec-022) and `US-04` in [DEC-023](decisions.md#dec-023) at the Week 4 meeting, but rejected `US-05` at the [Week 5 meeting](../reports/week-05/meeting-report.md) in [DEC-029](decisions.md#dec-029), because a connected AI block did not yet pass its conversation on as context, so the core flow was not accepted by the end of Week 5; the customer accepted the reworked `US-05` one week late, at the [Week 6 meeting](../reports/week-06/meeting-report.md), in [DEC-039](decisions.md#dec-039).

## TOS-02

Per `CON-03` of the product vision, 10 simultaneous clients edit one board for 30 minutes with no update lost and each change visible to the other clients within 2 s, by the end of Week 7.

- **Status:** Missed
- **Measure:** a repeatable test, a script or a recorded session, of 10 clients on one board for 30 minutes showing 0 lost updates and every change visible to the other clients within 2 s, with its results linked from the Week 7 report, by the end of Week 7.
- **Outcome:** the Week 7 deadline passed without meeting the measure; the [late synchronization run](../reports/week-08/qr-01-qrt-01.md) recorded 12 query-message reads above two seconds and none lost.
  The [Week 9 evidence review](../reports/week-09/README.md#threshold-review) settles the goal against its original measure without claiming a customer review.

## TOS-03

A team of at least 3 people outside the development team completes one brainstorming session on the board, sending at least one query whose context is responses selected from the board, by the end of Week 8.

- **Status:** Missed
- **Measure:** the session's board state, with the team's answer to "did you need a messenger?" recorded as a finding, in the Week 8 report, by the end of Week 8.
- **Outcome:** [UT-01](usability-tests/ut-01/README.md) records three counted participant sessions in the shared-board run on 2026-11-19; the team confirmed a retained board state showing a query that reused selected AI replies as context on 2026-11-22.
  The required answer to "did you need a messenger?" was not collected, so the stated evidence measure was not met; the [results and limitations](usability-tests/ut-01/results.md#limitations) establish neither reduced messenger use nor the opposite.
  The full Sprint Review remains pending.

## Failure And Success Statements

| Goal              | Success statement                                                                                                                             | Failure statement                                                                                                                     |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| [TOS-01](#tos-01) | A team member puts a query and its response on the shared board, and another member sends a new query with selected responses as its context. | A team member could not put a query and its response on the shared board and send a new query with selected responses as its context. |
| [TOS-02](#tos-02) | 10 people work on one board at once with no lost changes and no dropped connections.                                                          | With 10 people on one board at once, changes were lost, showed up late, or connections dropped.                                       |
| [TOS-03](#tos-03) | A team outside ours runs a brainstorming session on the board and reports whether it uses a messenger while reusing LLM results.              | No team outside ours ever brainstormed on the board, so we never learned whether it replaces passing LLM results through messengers.  |
