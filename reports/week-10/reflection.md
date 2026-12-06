# Project reflection

## Lessons learned

We learned to review the sprint plan at the start, agree responsibility explicitly, and communicate task plans and deadlines early enough to leave time for review and rework.
We would keep the code reviews, staging checks, and direct customer and participant feedback that exposed problems, while introducing clearer completion checkpoints for those practices.
The lessons below draw on all six published sprint retrospectives, from Sprint 4 to Sprint 9.
They describe shared working practices and what we would carry into another project.

## Lesson 1

**What happened:** The [Sprint 6 retrospective](../week-06/sprint-retrospective.md#what-did-not) records that the sprint was not planned and split into issues at its start, leaving no assigned issue from which a member could open an early pull request.
Planning again arrived near the deadline in [Sprint 7](../week-07/sprint-retrospective.md#carried-actions) and [Sprint 9](../week-09/sprint-retrospective.md#what-did-not).

**Lesson:** A sprint plan helps delivery only when the team reviews it together before starting and clearly agrees who implements, reviews, and coordinates each dependent task.

**Next time:** Hold planning at the very beginning of the sprint, review its goal and available capacity together, and split the selected work into issues before implementation starts.
Agree each issue's Responsible and Accountable members, acceptance criteria, dependencies, and review date, and have both members confirm their responsibilities.

## Lesson 2

**What happened:** In [Sprint 4](../week-04/sprint-retrospective.md#what-did-not), most pull requests opened on the due date because there was no earlier review deadline.
The team introduced a Wednesday draft checkpoint, but [Sprint 5](../week-05/sprint-retrospective.md#what-did-not) still achieved only 5 of 26 planned points, with feature work opened late.
The checkpoint remained unmet through [Sprint 9](../week-09/sprint-retrospective.md#carried-actions), leaving little room for review, integration, or rework.

**Lesson:** Communicating only the final deadline does not give members enough information to coordinate their work or finish tasks earlier.
An intermediate deadline needs shared visibility and an explicit response when delivery slips.

**Next time:** Publish the task sequence and dates for drafts, review, integration, and release immediately after planning, and confirm them with the team.
Use the Wednesday draft checkpoint and a short daily progress update to expose blockers and changes to expected completion dates.
When a checkpoint is at risk, agree help, resequencing, or reduced scope that day and communicate the revised plan to everyone affected.

## Lesson 3

**What happened:** In [Sprint 4](../week-04/sprint-retrospective.md#what-did-not), frontend and backend connection work was split before the endpoints were agreed.
Endpoint changes delayed integration, and two stories missed the customer review.
The missing request and response shapes recurred for highlighting in [Sprint 5](../week-05/sprint-retrospective.md#carried-actions) and copying in [Sprint 7](../week-07/sprint-retrospective.md#carried-actions).

**Lesson:** Parallel implementation needs a shared interface agreement before members work independently.
Behavior descriptions alone leave integration decisions unresolved.

**Next time:** Record example requests, responses, errors, and shared update messages in the task before splitting frontend and backend work.
Have both implementers confirm those examples, then integrate a small working path early and communicate interface changes in the issue.

## Lesson 4

**What happened:** The [Sprint 5 retrospective](../week-05/sprint-retrospective.md#what-did-not) records that the customer rejected context reuse because connected AI blocks' conversations were omitted.
Another story's acceptance criterion needed updating at the meeting to reflect later customer decisions.
After rework, the [Sprint 6 retrospective](../week-06/sprint-retrospective.md#what-went-well) records acceptance of all stories carried from Sprint 5.

**Lesson:** Working code and an old story description are insufficient preparation for customer acceptance.
The deployed behavior, current criteria, and customer decisions must agree before the review.

**Next time:** Before each customer review, reconcile the selected stories with the latest decisions and walk through every acceptance criterion on the deployed candidate.
Record gaps while there is still time to fix them, and keep repeatable UAT journeys such as those prepared in [Sprint 9](../week-09/sprint-retrospective.md#what-went-well) for later releases.

## Lesson 5

**What happened:** In [Sprint 4](../week-04/sprint-retrospective.md#what-did-not), an SDK accepted parameters that the deployed model did not support, forcing a rewrite on the due date.
Code review also caught duplicate queries and cross-board connections before merge.
In [Sprint 5](../week-05/sprint-retrospective.md#what-went-well), automated tests covered critical modules, while staging exposed a broken startup command and a browser API unavailable over plain HTTP before production deployment.

**Lesson:** Review, automated tests, real-provider checks, and staging reveal different failures.
Passing one layer does not establish that the complete product works in its deployment environment.

**Next time:** Keep independent code review and critical-module tests, add a real call to the deployed model whenever provider parameters change, and smoke-test the assembled release on staging before production.
Attach the checked build and results to the pull request or release evidence, and resolve failures before the customer demonstration.

## Lesson 6

**What happened:** The [Sprint 5 retrospective](../week-05/sprint-retrospective.md#what-went-well) records useful customer clarification of summaries, diagrams, highlighting, and deletion confirmation.
In [Sprint 6](../week-06/sprint-retrospective.md#what-did-not), earlier questions and action points were left uncovered because the agenda did not reserve time for them.
That meeting lasted 61 minutes despite planned evidence being unavailable.
In [Sprint 8](../week-08/sprint-retrospective.md#what-did-not), testing followed the customer meeting, leaving its results unavailable for review there.

**Lesson:** Customer time produces decisions when the necessary evidence is ready and unresolved questions have protected time on the agenda.

**Next time:** Schedule evidence-producing work before the review, reconcile earlier actions while preparing the script, and reserve time for unresolved customer decisions.
Assign an observer to enforce timeboxes and finish by reading back decisions, owners, and due dates.

## Lesson 7

**What happened:** In [Sprint 7](../week-07/sprint-retrospective.md#what-did-not), late design drafts left no buffer for a complete usability rehearsal, and a provider failure prevented success-path instrumentation checks.
The [Week 8 report](../week-08/README.md#usability-test) and [Sprint 8 retrospective](../week-08/sprint-retrospective.md#what-did-not) record attendance below the five-person target, missing measures, and incomplete study attribution in telemetry.
The [Sprint 9 retrospective](../week-09/sprint-retrospective.md#carried-actions) still records the preventive rehearsal and recruitment actions as unfinished.

**Lesson:** A prepared protocol needs an end-to-end rehearsal and confirmed recruitment before it can reliably produce the intended evidence.
Missing observations cannot be recovered simply by improving the report afterward.

**Next time:** Rehearse consent, task instructions, surveys, timing, observer capture, successful replies, context reuse, and telemetry together on the identified staging build before counted sessions.
Confirm eligibility and attendance at least 48 hours beforehand, contact reserve participants when confirmations fall below the planned minimum, and resolve blocking rehearsal findings before proceeding.

## Lesson 8

**What happened:** The [Sprint 8 retrospective](../week-08/sprint-retrospective.md#what-went-well) records eight usability findings and explicit disclosure of evidence gaps.
The [Sprint 9 retrospective](../week-09/sprint-retrospective.md#what-went-well) records fixes to Markdown rendering and interaction controls while retaining unresolved quality results.
Those retrospectives preserve the assessments available at their close; the [6 December correction to the maintained usability results](https://github.com/WellMadeTeam/workspace-ai-03/blob/36c803d1249ea8203c9c80438953e16f5f4aa6b9/docs/usability-tests/ut-01/results.md#quality-requirement-and-product-response) records the member's correction of Tasks 1 and 2 to Unaided and the resulting QR-06 pass, while Task 3 remains Assisted and exact durations remain unrecorded.

**Lesson:** Feedback can guide useful improvements even when it cannot establish every intended outcome.
Historical assessments, later evidence corrections, product fixes, and fresh verification each need a clear record of what they establish.

**Next time:** Keep the original study limitations visible, date and explain later corrections in maintained records, and link each selected finding to a fix and a separate verification step.
State the number of independent team attempts and distinguish answered functionality questions from help needed to complete a task when recording assistance.
Do not treat issue closure or a product fix as proof of a new test result or customer acceptance.

## Lesson 9

**What happened:** The early-pull-request action was repeatedly carried from [Sprint 4](../week-04/sprint-retrospective.md#actions) through [Sprint 9](../week-09/sprint-retrospective.md#carried-actions).
Interface and provider-check actions also remained unapplied across several sprints; [Sprint 8](../week-08/sprint-retrospective.md#carried-actions) proposed dropping them from sprint tracking when no applicable work was selected.

**Lesson:** Recording an action and assigning an owner does not make the practice happen.
Repeated carry-over needs a change to how the action is scheduled, checked, or applied.

**Next time:** At sprint planning, select applicable retrospective actions and give each a dated checkpoint and observable completion evidence.
Review them at the mid-sprint checkpoint; if an action is missed again, identify the obstacle and change the intervention rather than copying the same promise forward.
Keep conditional checks attached to the changes that trigger them, and distinguish completed, missed, and inapplicable actions at the retrospective.
