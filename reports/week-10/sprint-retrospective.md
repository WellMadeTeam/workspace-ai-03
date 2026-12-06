# Sprint 10 retrospective

Prepared for [#477](https://github.com/WellMadeTeam/workspace-ai-03/issues/477) on 6 December 2026 from the member's account and merged repository evidence after REL-10 publication.
The team prepared and delivered the presentation and fixed bugs before it.
The customer meeting was cancelled, its allocated time was used for presentation preparation, and the handoff artifacts were prepared on the final submission day, as recorded in the [final report](README.md#deviations).
The presentation does not establish a completed Sprint Review, customer UAT re-run, or handoff acceptance.
The [Sprint 10 plan](../../docs/project-plan.md#sprint-10) records planned and actual velocity of 0 story points: no user stories were selected, and the completed bug fixes are tasks.
REL-10 is published as [v0.5.3](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.3), with its manual deployment check recorded in the [deployment evidence](deployment.md).
There is no later sprint; unfinished work belongs in the unscheduled product backlog at final closeout.
At retrospective preparation, final repository cleanup, VM shutdown, and private submission remained separate work under #477.
At closeout, the member confirmed VM shutdown on 6 December 2026 and team-controlled private usability-data deletion; the [final report](README.md#deviations) records those confirmations and the remaining work.

## What Went Well

| What went well |
| --- |
| The team prepared and delivered the presentation, as confirmed by the member. |
| The presentation preparation issue [#433](https://github.com/WellMadeTeam/workspace-ai-03/issues/433) is closed with its deck-readiness and seven-minute timed-rehearsal criteria checked. |
| The team fixed bugs before the presentation according to the member, and merged product fixes include faster open-conversation polling in [#469](https://github.com/WellMadeTeam/workspace-ai-03/pull/469) and legacy use case diagram rendering in [#471](https://github.com/WellMadeTeam/workspace-ai-03/pull/471). |
| The team published REL-10 as v0.5.3 and merged the [handoff package](../../handoff.md), [final report](README.md), and [project reflection](reflection.md), preserving the missing customer checks and known limitations. |

## What Did Not

| Problem | Root cause |
| --- | --- |
| The customer meeting did not occur, leaving the planned review, customer UAT re-run, and handoff decision without meeting evidence. | The scheduled meeting was cancelled and its time was used for presentation preparation; no replacement customer review is recorded, and the reason for cancellation is not established. |
| Handoff artifacts were prepared on 6 December, leaving little time for review, corrections, checks, and submission. | Preparation remained concentrated on the final day despite the carried Wednesday checkpoint; the evidence does not establish why that checkpoint was missed. |

## Actions

| Action | Owner | Impact | Reason | Carried |
| --- | --- | --- | --- | --- |
| During final submission review, verify that the merged missing-handoff declaration, UAT-index link, and REL-10's Checked UATs: None remain consistent in the captured snapshot. | danmaninc | High | These records are now published; the final snapshot must preserve the absence of customer checks. | No |
| Before capturing the final snapshot, reconcile the handoff artifacts and Sprint 10 closeout record with available evidence, then verify the final links and checks under #477. | AntonChulakov | High | Final-day preparation leaves little room for inconsistent claims or broken evidence links. | No |
| In future projects, apply the merged reflection's early-review and customer-readiness lessons by setting an artifact-review deadline and confirming the customer slot before the delivery deadline. | danmaninc | Medium | The reflection is published; applying its lessons addresses repeated deadline-day preparation without scheduling another course sprint. | No |

## Carried Actions

| Action | Outcome |
| --- | --- |
| [`reports/week-09/sprint-retrospective.md#actions`](../week-09/sprint-retrospective.md#actions): "Open a pull request for each Sprint 10 issue by Wednesday, 2 December, even as a draft; include a private deck-readiness and timed-rehearsal checkpoint for #433." | Not done: #433 is closed with both acceptance criteria checked, but #477 itself was opened on 6 December, after the Wednesday pull-request checkpoint. |
| [`reports/week-09/sprint-retrospective.md#actions`](../week-09/sprint-retrospective.md#actions): "In SPRINT-10, reconcile the rehearsal/instrumentation claims against the published gaps under #391; before any future study or #405 participant recheck, rehearse the applicable protocol and verify consent, surveys, timing, successful replies, context reuse, study labels, and telemetry on the same identified staging build." | Not done: the [Sprint 10 evidence review](../../docs/usability-tests/ut-01/results.md#quality-requirement-and-product-response) corrected assistance classifications and established QR-06 as Passes on the original run, but #391 remains open and no complete rehearsal or future-study readiness gate is recorded; missing measurements and instrumentation gaps remain in the [published limitations](../../docs/usability-tests/ut-01/results.md#limitations). |
| [`reports/week-09/sprint-retrospective.md#actions`](../week-09/sprint-retrospective.md#actions): "At SPRINT-10 planning, review registration conversion and set eligibility confirmation at least 48 hours before any future session, with reserve participants contacted if confirmations fall below that session's planned minimum." | Not done: the available evidence does not establish the registration-conversion review, eligibility checkpoint, or reserve-participant plan. |
| [`reports/week-09/sprint-retrospective.md#actions`](../week-09/sprint-retrospective.md#actions): "In SPRINT-10, complete the full results review and earlier action-point follow-up in #391, then implement #405 and record its separate unaided staging recheck against its acceptance criteria, with issue ownership assigned when the work is selected during planning." | Not done: [#391](https://github.com/WellMadeTeam/workspace-ai-03/issues/391) and [#405](https://github.com/WellMadeTeam/workspace-ai-03/issues/405) remain open, and the customer meeting did not occur; the merged diagram-rendering fix does not establish completion of the discovery fix or its unaided staging recheck. |
