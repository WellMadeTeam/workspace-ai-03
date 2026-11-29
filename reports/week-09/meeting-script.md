# Sprint 9 customer review script

## Context

Teams of software developers and architects lose context when sharing LLM queries and replies through fragmented tools and need a shared board to build on those conversations.
We believe the board supports that flow, but UT-01 required assistance and its findings need customer review.
Target: review the usability evidence and Sprint 9 increment, judge the three UAT journeys, and agree the remaining work and handoff expectations.

The preliminary in-person review slot supplied by the member is **Friday, 27 November 2026, 09:00 (UTC+3)**, consistent with the date in the [Sprint 9 plan](../../docs/project-plan.md#sprint-09); the sprint deadline is 29 November.

## Agenda

1. **Permissions and opening — 2 minutes.**
   Show: nothing.
   Ask questions 1–3 before recording; confirm the reviewed build and roles in the notes.
2. **Present usability results — 4 minutes.**
   Show: [UT-01 team-task results](../../docs/usability-tests/ut-01/results.md#team-task-results), [SUS summary](../../docs/usability-tests/ut-01/results.md#individual-sus-scores), and [conclusions](../../docs/usability-tests/ut-01/results.md#conclusion), completing the results presentation carried under [#391](https://github.com/WellMadeTeam/workspace-ai-03/issues/391).
   Explain that three counted participants worked together in one team run on 19 November, completing brainstorming, context reuse, and diagram sharing with assistance.
   The main task had 1/1 assisted completion and 0/1 unaided completion; SUS mean was 67.5 and median 72.5, with n=3.
   Participants valued context from multiple blocks and working in one place; this is reported value, not a measured improvement over their usual workflow.
   Ask question 4.
3. **Explain usability-test limitations — 3 minutes.**
   Show: [limitations](../../docs/usability-tests/ut-01/results.md#limitations) and the [instrumentation comparison](../../docs/usability-tests/ut-01/results.md#instrumentation-comparison).
   Cover one team without independent replication or a control group, three participants against a target of five, and the student/laptop setting.
   Explain the missing task times, SEQ, tool-switch observations, observer ratings, and messenger-use answer; the omitted pre-test and shortened SUS statement 4; and retrospective confirmations and ambiguous attribution.
   Explain that missing study labels, correlation fields, task timestamps, repeated pre-session verification, and full log coverage limit telemetry interpretation.
   Do not infer reduced tool switching, unaided completion, time-limit compliance, or population effects.
   Ask question 5.
4. **Present what participants noted and review priorities — 4 minutes.**
   Show: the eight [findings](../../docs/usability-tests/ut-01/results.md#findings) and their [existing triage](../../docs/usability-tests/ut-01/results.md#triage).
   Walk through this list, keeping observations separate from feature requests and proposed solutions:
   - [Finding 1, Major](../../docs/usability-tests/ut-01/results.md#finding-1): all three participants needed a substantial hint to discover diagram creation.
     [#405](https://github.com/WellMadeTeam/workspace-ai-03/issues/405) carries the selected fix into Sprint 9; show implementation and a separate unaided staging recheck only if evidenced.
   - [Finding 2, Minor](../../docs/usability-tests/ut-01/results.md#finding-2): uncertainty about connection context, expectations of AI actions beyond its block, and copying friction.
   - [Finding 3, Minor](../../docs/usability-tests/ut-01/results.md#finding-3): preview/edit mode confusion and difficulty discovering selection controls.
   - [Finding 4, Minor](../../docs/usability-tests/ut-01/results.md#finding-4): cramped reading/editing areas and reply-formatting friction, with requests for more adaptable blocks, visualization, and export.
     The language mismatch was observer-noted; it is separate from rendering.
   - [Finding 5, Minor](../../docs/usability-tests/ut-01/results.md#finding-5): Delete did not match P-01's expectation, and P-01 requested undo; lost work was not established.
   - [Finding 6, Minor](../../docs/usability-tests/ut-01/results.md#finding-6): unclear authorship and AI/member distinction, with requests for generation status and comments.
   - [Finding 7, Minor](../../docs/usability-tests/ut-01/results.md#finding-7): onboarding was requested; its effectiveness has not been tested.
   - [Finding 8, Minor](../../docs/usability-tests/ut-01/results.md#finding-8): attempted reconnection by dragging a line failed, and additional connection types and arrowless appearance were requested.
     Direction-independent context remains a design option to validate, not a participant request.
   Recommend retaining diagram discovery as the first priority and leaving larger requests unscheduled pending scope decisions.
   The seven Minor findings have deferred implementation; no Critical finding was established.
   Ask question 6.
5. **Sprint review: demonstrate the increment and run UATs — 9 minutes.**
   Show: the deployed production candidate on the university VM and [UAT-01–UAT-03](../../docs/user-acceptance-tests.md#the-tests).
   Compare the [Sprint 9 goal and backlog](../../docs/project-plan.md#sprint-09) with completed work and remaining gaps; planned velocity is 0 because no feature stories were selected.
   Demonstrate any completed Markdown correction against [US-19](https://github.com/WellMadeTeam/workspace-ai-03/issues/324) and [FR-024](../../docs/functional-requirements/fr/FR-024.md), and diagram discovery against [US-08](https://github.com/WellMadeTeam/workspace-ai-03/issues/44) AC-01 and AC-03.
   Present each story claimed done against each acceptance criterion and obtain its acceptance or rejection; an unfinished fix stays open.
   Have Customer execute the documented start state, steps, and expected result for each UAT:
   - [UAT-01](../../docs/user-acceptance-tests.md#uat-01): submit a query on a shared board and check the same conversation in the second profile, including after reload.
   - [UAT-02](../../docs/user-acceptance-tests.md#uat-02): reuse a connected reply containing the synthetic code `LUNA-37` and verify the exchange is shared.
   - [UAT-03](../../docs/user-acceptance-tests.md#uat-03): generate the Intake-to-Review Mermaid flowchart, add it to the board, and check it after reload in the second profile.
   If Customer cannot access production, the team runs the tests live on the deployed build for Customer to observe and judge.
   If a test still cannot run, reschedule within the review window or record `Not run` with the reason and declare the deviation.
   Capture date, actual runner (`Customer`, `Team`, or `—` for `Not run`), build, `Pass`/`Fail`/`Not run`, observation, and a separate decision for each UAT; a demonstration alone is not a recorded result.
   Ask questions 7–8.
6. **Quality, architecture, and threshold outcomes — 3 minutes.**
   Show: the [quality testing plan](../../docs/project-plan.md#quality-requirement-testing-plan), [architecture drivers](../../docs/architecture/README.md), production analytics and observability dashboards, and [threshold goals](../../docs/threshold-of-success.md).
   Present any evidenced Sprint 9 QR-02, QR-04, and QR-05 rechecks with their build and level; otherwise identify the latest passes as Sprint 7 evidence and the planned rechecks as missing.
   Retain QR-01's failed Sprint 8 latency run and QR-06's failed 100% unaided bar; a targeted diagram recheck does not replace UT-01 or repair its verdict.
   Explain how the architecture serves the drivers and identify any evidenced runtime test's SLI; dashboard activity alone establishes neither a quality pass nor a production focus-metric value.
   Check every open threshold against its current measure, particularly TOS-02, whose 10-client, 30-minute, zero-loss, two-second bar remains Open past its deadline.
   Revisit TOS-01's missed deadline and TOS-03's missing messenger-use answer without rewriting their historical outcomes or reconstructing missing measurements.
   Ask question 9.
7. **Outstanding customer actions and questions — 2 minutes.**
   Show: [Week 8 action points](../week-08/meeting-report.md#action-points), [unconfirmed earlier actions](../week-08/meeting-report.md#previous-action-points), and [open questions](../week-08/meeting-report.md#open-questions).
   Review the Markdown defect's reproduction and acceptance, the three most-used diagram kinds, and any still-unconfirmed customer-facing dashboard, context-summary indicator, automatic-title story, or board-full message follow-up.
   Reconcile the questionnaire/checklist, architecture wording, story-verdict comments, and diagram-support actions from evidence before the meeting; bring only unresolved customer decisions to this discussion.
   Record closures with evidence or carry forward unresolved items with an owner and due week in the new report; preserve earlier reports.
   Ask question 10.
8. **Agree handoff expectations — 2 minutes.**
   Show: [setup](../../docs/setup.md), [deployment instructions](../../docs/deployment.md), [features](../../docs/features.md), and the [Sprint 10 provisional goal](../../docs/project-plan.md#sprint-10).
   Propose a released product and repository, setup/deployment instructions, three repeated UAT journeys, known limitations and open issues, sanitized usability results, and private access details.
   Confirm expectations for deployed data/export, dashboard and credential access, private usability-data deletion, and VM shutdown at final submission; do not promise a new export feature.
   Capture what is ready, what is missing, who owns each remaining item, and its due week for the Week 9 handoff preparation and Sprint 10 combined in-person review/handoff by 6 December.
   Ask question 11.
9. **Read back decisions and action points — 1 minute.**
   Show: the note taker's decisions, three UAT outcomes, action owners and due weeks, open questions, and remaining release/reporting work.
   Confirm the customer verdicts and agreed next steps before closing.
   Ask question 12.

## Questions

1. _(closed)_ May we record this meeting?
2. _(closed)_ May we publish a sanitized transcript in the repository?
3. _(closed)_ If publication is refused, may we share the transcript privately with the instructors?
4. _(open)_ Which observed difficulties most affect the shared-board workflow you need?
5. _(open)_ Given the missing comparison and measures, which conclusions need more evidence before they can guide scope?
6. _(closed, priority)_ Do you agree with diagram discovery first and the seven Minor findings deferred, or which disposition should change?
7. _(open, priority)_ What actually happens in each of UAT-01, UAT-02, and UAT-03, compared with its expected result?
8. _(closed)_ Do you accept each story presented as done against its demonstrated acceptance criteria; if not, which criteria fail?
9. _(open)_ What outcome does the evidence support for each open threshold goal against its existing measure, and what unresolved quality gap must remain visible?
10. _(open)_ Which outstanding actions and questions can we close from the evidence shown, and what still needs an owner and due week?
11. _(open, priority)_ What do you expect to receive at the handoff, and which access, data, documentation, or known-limitations items are missing from our proposal?
12. _(open)_ What needs correcting in the decisions, UAT outcomes, action points, and handoff commitments we have read back?

## Roles

Proposed assignments, to confirm before the meeting: @danmaninc moderates and controls time, @Kamil116 takes notes, and @hrrrsss observes unasked questions and interaction difficulties.
The whole team attends; Customer runs the UATs, with the moderator taking over live only if Customer cannot access production.
The note taker captures permission answers and the actual meeting date, time, time zone, duration, reviewed build, outcomes, and disagreements for the new meeting report.
The member recording decisions adds the actual `DEC-nnn` entries, including one per UAT, and links them from the report and UAT record; no verdict or decision identifier is assigned in advance.
After the meeting, publish only the permitted sanitized transcript, or record why none is public; recording links remain private in Moodle.

## Key improvements

Before: "Did users like the product?"
After: "Which observed difficulties most affect the shared-board workflow you need?"
Principle: ask about documented behavior and its effect on the target workflow, so positive feedback cannot conceal assistance or missing measures.

Before: "Does everything work?"
After: "What actually happens in each of UAT-01, UAT-02, and UAT-03, compared with its expected result?"
Principle: judge repeatable journeys on the reviewed build and record failures as well as passes.
