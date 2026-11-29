# Sprint 09 retrospective

The closeout basis supplied by the member is that all Sprint 9 tasks are closed except #433, #391, and #405, which return to the unscheduled product backlog for consideration during SPRINT-10 planning.
The three unfinished issues remain open with no milestone, Responsible, Accountable, or assignees, and their priorities are retained.
The assumption that all other Sprint 9 tasks are closed is the basis for this record, rather than a claim that their GitHub issue states have already been updated.
The [project plan](../../docs/project-plan.md#sprint-09) records planned and actual velocity of 0 story points: no feature stories were selected, so completed fixes and documentation tasks contribute no story points.
The unfinished work is the private presentation deck and timed rehearsal [#433](https://github.com/WellMadeTeam/workspace-ai-03/issues/433), the full usability-results review and earlier action points [#391](https://github.com/WellMadeTeam/workspace-ai-03/issues/391), and diagram discovery with an unaided staging recheck [#405](https://github.com/WellMadeTeam/workspace-ai-03/issues/405).
Task closure alone does not establish a particular UAT verdict, customer acceptance, or repair of the original usability-study gaps.

## What Went Well

| What went well |
| --- |
| The team fixed Markdown rendering in blocks and conversations in [#447](https://github.com/WellMadeTeam/workspace-ai-03/pull/447), addressing the customer-reported defect. |
| The team clarified the edit/preview control and added Delete-key behavior in [#451](https://github.com/WellMadeTeam/workspace-ai-03/pull/451), acting on small interaction findings from UT-01. |
| The team defined [three repeatable UAT journeys](../../docs/user-acceptance-tests.md) and prepared a [review script](meeting-script.md) covering their runners, build, outcomes, usability limitations, and handoff questions. |
| The team recorded Sprint 9 passes for QR-02, QR-04, and QR-05 while retaining the existing QR-01 and QR-06 failures in [#449](https://github.com/WellMadeTeam/workspace-ai-03/pull/449). |

## What Did Not

| Problem | Root cause |
| --- | --- |
| Delivery remained concentrated at the sprint deadline despite the Wednesday draft checkpoint. | The checkpoint was not applied: planning opened on 28 November and the UAT, review-script, and product-fix pull requests opened on 29 November, leaving little review and rework buffer. |
| The full usability-results review, diagram-discovery fix and verification, and presentation rehearsal return to the unscheduled backlog. | These deliverables did not reach completion under the member's closeout account; the evidence does not establish a more specific cause, so any work selected during Sprint 10 planning needs explicit completion checkpoints. |
| The original rehearsal, instrumentation, and recruitment gaps still limit the usability conclusions and future-study readiness. | The full pre-session rehearsal and measurement checks were not completed, and low registration conversion reduced attendance; later documentation cannot recover missing measures, and no recorded eligibility/replacement checkpoint establishes the preventive action as complete. |

## Actions

| Action | Owner | Impact | Reason | Carried |
| --- | --- | --- | --- | --- |
| Open a pull request for each Sprint 10 issue by Wednesday, 2 December, even as a draft; include a private deck-readiness and timed-rehearsal checkpoint for #433. | AntonChulakov | High | The Wednesday checkpoint was missed again, and the presentation rehearsal remains unfinished. | Yes |
| In SPRINT-10, reconcile the rehearsal/instrumentation claims against the published gaps under #391; before any future study or #405 participant recheck, rehearse the applicable protocol and verify consent, surveys, timing, successful replies, context reuse, study labels, and telemetry on the same identified staging build. | danmaninc | High | Missing pre-session checks and measurements cannot be repaired retrospectively; a readiness gate must precede new counted evidence. | Yes |
| At SPRINT-10 planning, review registration conversion and set eligibility confirmation at least 48 hours before any future session, with reserve participants contacted if confirmations fall below that session's planned minimum. | AntonChulakov | High | Three attendees fell short of the five-person study target; earlier confirmation and a replacement trigger make the carried recruitment action executable. | Yes |
| In SPRINT-10, complete the full results review and earlier action-point follow-up in #391, then implement #405 and record its separate unaided staging recheck against its acceptance criteria, with issue ownership assigned when the work is selected during planning. | danmaninc | High | Both tasks remain unfinished in the unscheduled backlog; a targeted recheck must preserve the original UT-01 results and limitations. | Yes |

## Carried Actions

| Action | Outcome |
| --- | --- |
| [`reports/week-08/sprint-retrospective.md#actions`](../week-08/sprint-retrospective.md#actions): "Open a pull request for each issue by Wednesday of the sprint week, even as a draft." | Not done: the sprint-plan pull request [#443](https://github.com/WellMadeTeam/workspace-ai-03/pull/443) opened on 28 November and the UAT and script pull requests [#445](https://github.com/WellMadeTeam/workspace-ai-03/pull/445) and [#448](https://github.com/WellMadeTeam/workspace-ai-03/pull/448) opened on 29 November, after Wednesday, 25 November. |
| [`reports/week-08/sprint-retrospective.md#actions`](../week-08/sprint-retrospective.md#actions): "In `SPRINT-08`, run the full teammate protocol rehearsal in #339, then complete #340 on the same staging deployment, record the design and deployment revisions and coverage, and resolve blocking findings before any counted session; in SPRINT-09, reconcile the claimed completion with the public coverage gaps and require a complete rehearsal before any future study." | Not done: the [published limitations](../../docs/usability-tests/ut-01/results.md#limitations) preserve the missing full rehearsal and incomplete instrumentation; the [Week 9 script](meeting-script.md#agenda) prepares their discussion, but #391 is deferred and no completed future-study readiness gate is recorded. |
| [`reports/week-08/sprint-retrospective.md#actions`](../week-08/sprint-retrospective.md#actions): "During SPRINT-09 planning, review registration conversion and define an earlier eligibility-confirmation checkpoint and replacement recruitment plan for any future study." | Not done: no recorded registration-conversion review, earlier eligibility checkpoint, or replacement recruitment plan establishes completion; retain this preventive action for any future study, including the separate #405 recheck. |
| [`reports/week-08/sprint-retrospective.md#actions`](../week-08/sprint-retrospective.md#actions): "Complete the full results Sprint Review in [#391](https://github.com/WellMadeTeam/workspace-ai-03/issues/391), then implement and verify the carried diagram-discovery fix [#405](https://github.com/WellMadeTeam/workspace-ai-03/issues/405) in SPRINT-09 against its acceptance criteria." | Not done: the member returns #391 and #405 to the unscheduled backlog for consideration during SPRINT-10 planning; [#450](https://github.com/WellMadeTeam/workspace-ai-03/pull/450) reconciles earlier meeting evidence but leaves the full results review open, and the diagram fix still requires its separate unaided staging recheck. |
