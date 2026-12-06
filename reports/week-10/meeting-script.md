# Sprint 10 review and handoff script

## Context

Teams of software developers and architects lose context when sharing LLM queries and replies through fragmented tools and need a shared board to build on those conversations.
We believe the implemented board supports this workflow, but US-19 acceptance, the carried results review, and customer-observed UATs remain outstanding after the [cancelled Sprint 9 review](../week-09/README.md#deviations).
Target: resolve US-19, review the Sprint 10 increment through the three active UATs, and obtain Customer's decision on the handoff with its recorded limitations.

The supplied planned slot is **3 December 2026, 09:00–10:00 (UTC+3), online with Customer**.
This document is preparation; the supplied slot does not establish that the meeting occurred or that this script was available before it.
If rescheduled, confirm the actual slot before the [6 December deadline](../../docs/project-plan.md#sprint-10), leaving several hours for reporting and submission; a deadline-day meeting requires a compressed-schedule declaration.

REL-10 is [v0.5.3, published on 6 December 2026](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.3), at protected final product commit [`bef9b88378345999fd74caf318f3b7bd8d34766c`](https://github.com/WellMadeTeam/workspace-ai-03/commit/bef9b88378345999fd74caf318f3b7bd8d34766c).
The [deployment record](deployment.md) records @danmaninc's member-confirmed manual check on 6 December; no command transcript or individual API and core-task results were supplied.
Before opening, verify that production still matches this tag and commit, and prepare the [handoff package](../../handoff.md), two browser profiles, synthetic boards, and the US-19 examples.
Production and dashboard access comes from the university network and the private Week 10 Moodle wrapper's `For customer` section; keep private values and recording links out of public notes and shared screens.

## Agenda

1. **Permissions and opening — 3 minutes.**
   Show: nothing before permissions; then the [Sprint 10 goal and backlog](../../docs/project-plan.md#sprint-10), published REL-10, and the production board.
   Ask questions 1–3 before recording.
   Record the verified deployed tag/commit and compare completed work with the sprint goal, identifying unfinished work and changed scope.
   Present REL-10's legacy use case diagram rendering and one-second polling of open AI conversations; the [release notes](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.3) retain the missing 30-minute latency recheck as a limitation.
2. **Resolve Markdown story US-19 — 10 minutes.**
   Show: [US-19](https://github.com/WellMadeTeam/workspace-ai-03/issues/324), [FR-024](../../docs/functional-requirements/fr/FR-024.md), and the production board in two profiles.
   Revisit the escaped-Markdown example from [DEC-055](../../docs/decisions.md#dec-055) and the [implemented fix](https://github.com/WellMadeTeam/workspace-ai-03/pull/447), then demonstrate each story criterion separately:
   - **AC-01:** save headings, bold, italic, numbered and unnumbered lists, inline code, and fenced code in a text block; both members inspect the board and side panel.
   - **AC-02:** submit the same examples in an AI query and obtain a reply with them; both members inspect both messages in the block and side panel.
   - **AC-03:** edit the original Markdown source, save and reload; both members check the updated formatting, retained source, and its use as connected query context.
   - **AC-04:** show valid and invalid Mermaid fences, rendered output or error, copyable and collapsible source, and an ordinary code fence remaining code.
   - **AC-05:** show plain text, an unfinished delimiter, and synthetic HTML containing a script or event handler; verify readable content and no execution.
   Ask question 4; record acceptance or rejection of US-19 and each failed or unverified criterion, independently of the UAT verdicts.
   A closed implementation task does not establish story acceptance; retain the open story if acceptance is not obtained.
3. **Run the three active UATs on deployed REL-10 — 18 minutes.**
   Show: [UAT-01–UAT-03](../../docs/user-acceptance-tests.md#the-tests) and production in two separate browser profiles, allowing six minutes per journey.
   Customer runs the documented steps and compares the observations with these expected results:
   - **[UAT-01](../../docs/user-acceptance-tests.md#uat-01):** start with two test members on a fresh shared board; create an AI block and submit `Suggest a name for a fictional lunar library.`
     Open its conversation in the second profile and reload it; both profiles must show the same query and reply, including after reload.
   - **[UAT-02](../../docs/user-acceptance-tests.md#uat-02):** start with two test members on a fresh shared board and a source AI reply containing `LUNA-37`.
     In the second profile create another AI block, connect the source to it, and submit `What is the project code in the supplied context?`
     Its reply must contain `LUNA-37`, and the first member must see that exchange.
   - **[UAT-03](../../docs/user-acceptance-tests.md#uat-03):** start with two test members on a fresh shared board and an empty AI block.
     Request a fenced Mermaid flowchart with a single arrow from Intake to Review, choose **Add to board**, and reload the second profile; that member must see Intake connected to Review in the requested direction.
   If Customer cannot access the app, a teammate runs the same checks live on deployed REL-10 for Customer to observe and judge; record `Team` as the actual runner.
   If REL-10 is unavailable, reschedule within the review window where possible; otherwise record each unperformed check as `Not run` with its reason and runner `—`, using build `—` if none was available.
   A local demonstration may explain behavior but cannot supply a deployed REL-10 UAT result.
   Ask question 5 for each test and capture a separate customer decision for each result.
4. **Complete the carried usability-results review — 5 minutes.**
   Show: [UT-01 results](../../docs/usability-tests/ut-01/results.md), its limitations, and the linked findings and triage.
   Present one team run with three participants, Tasks 1 and 2 Unaided, Task 3 Assisted, 1/1 unaided main-task completion, and SUS mean 67.5; explain the recruitment shortfall, missing measures, and absent control group.
   Identify the 6 December member clarification and retrospective confirmation of the main-task end state within 30 minutes; this corrects the original assessment without claiming a new execution or exact duration.
   Recommend retaining diagram discovery as the first improvement and deferring the seven Minor findings; show any later implementation or recheck only with evidence.
   Ask question 6; record the customer disposition without reconstructing missing measurements.
5. **Resolve earlier customer actions and questions — 5 minutes.**
   Show: [Week 9 handoff preparation](../week-09/README.md#handoff-preparation), [Week 8 previous actions](../week-08/meeting-report.md#previous-action-points), [action points](../week-08/meeting-report.md#action-points), and [open questions](../week-08/meeting-report.md#open-questions).
   Reconcile all due or already completed earlier actions before the meeting, retaining evidence and dispositions for the new report; there is no Week 9 meeting report or confirmed handoff expectation.
   Discuss only remaining customer resolutions: the three most-used diagram kinds, the scenario-dashboard expectations, the summary-versus-full-context indicator, the requested architecture wording, and the automatic-title story.
   US-19 is handled in item 2; retain evidence for the completed questionnaire, conducted study, board-full wording, and outstanding story-verdict comments without spending customer time on repository administration.
   The control-group question already has a recorded answer in [the shortfall account](../../docs/usability-tests/ut-01/results.md#session-count-and-shortfall).
   Ask question 7; carry unresolved matters with an owner and due date rather than implying agreement.
6. **Quality evidence and any still-open threshold goals — 4 minutes.**
   Show: the [quality testing plan](../../docs/project-plan.md#quality-requirement-testing-plan), [Week 9 evidence](../week-09/README.md#quality-plan-results), production [analytics](../../docs/analytics.md#the-dashboards) and [observability](../../docs/observability.md) dashboards, and [threshold statuses](../../docs/threshold-of-success.md).
   Identify each QRT's actual build, level, and last run; retain the QR-01 failure and the documented limits of the QR-05 excerpt.
   Present [QR-06's corrected Passes assessment](../../docs/usability-tests/ut-01/results.md#quality-requirement-and-product-response) as a Sprint 10 review of the original UT-01 evidence, not a new test execution.
   Present any evidenced Sprint 10 rechecks separately, naming SLI-01 for runtime observability evidence; dashboard activity alone is not a new test pass.
   Review only threshold goals still `Open` at meeting time: currently none, because TOS-01–TOS-03 are all `Missed`.
   Ask question 8 about remaining quality limitations and any genuinely open goal; preserve settled historical outcomes.
7. **Walk through the handoff package and obtain its verdict — 12 minutes.**
   Show: the [handoff package](../../handoff.md) prepared under [#474](https://github.com/WellMadeTeam/workspace-ai-03/issues/474), using `Item`, `Status`, and `Where it lives`, and [Week 9 preparation](../week-09/README.md#handoff-preparation).
   Walk through all required rows: MVP/REL-10 and protected tag; repository; [deployment instructions](../../docs/deployment.md); the three UAT results and reasons for each failure or unperformed check; deployed-data export/access, retention and deletion; [user README](../../README.md), [setup](../../docs/setup.md), and [features](../../docs/features.md); dashboards/access; credentials; limitations and available workarounds; one [repository Issues-page link](https://github.com/WellMadeTeam/workspace-ai-03/issues); private usability-data deletion status; and [sanitized usability results](../../docs/usability-tests/ut-01/results.md).
   Refer private access values and deletion confirmations to the Moodle wrapper's `For customer` section.
   Identify missing items honestly, agree data handling and VM shutdown at final submission with any exam-demo dependency, and avoid promising an unimplemented export feature.
   Ask questions 9–10; capture the actual handoff verdict, including any conditions or refusal, against the recorded UAT outcomes and limitations.
   No later sprint is planned; unfinished work remains open in the unscheduled product backlog.
8. **Read back decisions and action points — 3 minutes.**
   Show: the note taker's US-19 verdict, three UAT results and actual runners, handoff verdict, earlier-action dispositions, new actions with owners and due dates, and open questions.
   Ask question 11 and correct the notes before closing.

## Questions

1. _(closed)_ May we record this meeting?
2. _(closed)_ May we publish a sanitized transcript in the repository?
3. _(closed)_ If publication is refused, may we share the transcript privately with the instructors?
4. _(closed, priority)_ Do you accept US-19 after these five demonstrations; if not, which AC-nn failed or remains unverified?
5. _(open, priority)_ For each UAT, what happened against its expected result, and what verdict should we record?
6. _(open)_ What should change in our proposed usability-finding priorities given the observed difficulties and the study's limitations?
7. _(open)_ Which diagram kinds do you use most, and which unresolved earlier requests can we close or must retain after reviewing their evidence?
8. _(open)_ Which demonstrated quality limitations affect taking over the product, and, if a threshold goal remains Open, what outcome does its existing measure support?
9. _(open)_ What is missing from this handoff package, including the proposed access, data handling, and shutdown arrangements?
10. _(closed, priority)_ Do you accept the handoff with these recorded UAT results, missing items, and limitations; if not, what prevents acceptance?
11. _(open)_ What needs correcting in the verdicts, action owners, due dates, or open questions we have read back?

## Roles

Proposed assignments, to confirm before opening: @danmaninc moderates and controls time, @Kamil116 takes notes, and @hrrrsss observes unasked questions and interaction difficulties.
The whole team attends; Customer runs the UATs, with the moderator performing the live team fallback when needed.
The note taker captures actual date, time zone, duration, attendees, three permission answers, verified build, per-criterion observations, actual UAT runners/results, and disagreements.
If the meeting occurs, use one `reports/week-10/meeting-report.md`, including `## User acceptance tests`, and update the UAT index and run tables with `Sprint`, `Date`, `Runner`, `Build`, `Result`, `Evidence`, and `DEC-nnn`.
The responsible member records actual decisions in `docs/decisions.md`: a US-19 verdict naming failed criteria where applicable, one separate decision per UAT result, and the handoff verdict; add the story-verdict comment citing its decision.
Complete `handoff.md` from those results and link the report and handoff decision; explain each `Fail`, `Not run`, and declined acceptance with reasons and evidence in the Week 10 report's `## Deviations`.
Publish only a permitted sanitized transcript; otherwise explain why none is public and keep any permitted private transcript or recording in the Moodle wrapper.
If the meeting does not occur, #474 records the missing handoff and reason under `reports/week-10/README.md#deviations`, stating that customer acceptance and Sprint 10 UAT evidence were not obtained, and links that declaration from `handoff.md` and the UAT index.
Do not invent a meeting report, transcript, test run, decision, or observed outcome; prepare available evidence for the hard cutoff.

## Key improvements

Before: "Does Markdown work now?"
After: "Do you accept US-19 after these five demonstrations; if not, which AC-nn failed or remains unverified?"
Principle: request a criterion-based customer verdict rather than infer acceptance from the implemented fix.

Before: "Are you happy with the handoff?"
After: "Do you accept the handoff with these recorded UAT results, missing items, and limitations; if not, what prevents acceptance?"
Principle: tie acceptance to the delivered package and observed results, keeping missing evidence visible.
