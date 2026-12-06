# Project plan

## Milestones

### MLS-03

- **Due:** 2026-10-17
- **Sprints:** [SPRINT-03](#sprint-03)
- **Advances:** [TOS-01](threshold-of-success.md#tos-01)

Several teammates on one board create LLM query widgets and all see the same queries and responses.
This is the MUP the customer accepted in [`DEC-012`](decisions.md#dec-012); invitations, joining by link and other text elements come later.

### MLS-05

- **Due:** 2026-10-31
- **Sprints:** [SPRINT-04](#sprint-04), [SPRINT-05](#sprint-05)
- **Advances:** [TOS-01](threshold-of-success.md#tos-01)

A teammate who joined the board by its link sends a new query with responses selected from the board as its context, on a deployed product the customer can also self-host.
This completes the core flow of [`DEC-005`](decisions.md#dec-005), the part of the product that tests whether a shared board beats sending answers through messengers; around it, the side panel shows which widgets a query's context came from, per [`DEC-014`](decisions.md#dec-014), members add notes of their own, a full board turns away an eleventh member, per [`DEC-003`](decisions.md#dec-003), and a failed query shows its error to every member.
Once the core flow works, members highlight part of the board and see the diagrams an LLM writes as code rendered as pictures, per [`DEC-006`](decisions.md#dec-006) and [`DEC-010`](decisions.md#dec-010), and a text block opens in the side panel like an AI block, per [`DEC-025`](decisions.md#dec-025); images from an LLM join this increment only if time allows.

### MLS-07

- **Due:** 2026-11-15
- **Sprints:** [SPRINT-06](#sprint-06), [SPRINT-07](#sprint-07)
- **Advances:** [TOS-02](threshold-of-success.md#tos-02)

Ten clients work on one board at once, per [`CON-03`](product-vision.md#con-03), with no update lost and every change visible to the others, shown by a repeatable test.
The increment prepares a production-ready draft of the usability test, with images from the LLM service provider and basic Markdown rendering in text blocks and AI conversations available for the review.
The usability study and its analytics take priority over accounts and board export, per [`DEC-045`](decisions.md#dec-045).
Reference documents are outside the current scope, and deletion protection remains in the unscheduled product backlog.

### MLS-08

- **Due:** 2026-11-21
- **Sprints:** [SPRINT-08](#sprint-08)
- **Advances:** [TOS-03](threshold-of-success.md#tos-03)

At least three representative adults complete the usability sessions, with five as the design target, and the team publishes sanitized results, findings, and their triage.
The study follows [`DEC-046`](decisions.md#dec-046), comparing a group using the board with a control group using its usual tools, and provides evidence for the project goal of [`DEC-008`](decisions.md#dec-008): whether, and how well, a shared board replaces passing LLM results through messengers.

## Sprints

### SPRINT-03

Teammates on one board send LLM queries from widgets and all see the same queries and answers, runnable from a clean checkout.

- **Due:** 2026-10-17
- **Sprint Backlog:** [the issues scheduled into SPRINT-03](https://github.com/WellMadeTeam/workspace-ai-03/milestone/3)

#### REL-03

Released as [v0.1.0](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.1.0) on 2026-10-17.

### SPRINT-04

A teammate connects existing widgets to a new query and the answer uses them as context, the side panel shows which widgets those are, members add notes of their own, a full board turns away an eleventh member, and a failed query shows its error to every member.

- **Due:** 2026-10-25
- **Sprint Backlog:** [the issues scheduled into SPRINT-04](https://github.com/WellMadeTeam/workspace-ai-03/milestone/4)
- **Planned Velocity:** 26
- **Actual Velocity:** 15; `US-05` and `US-06` are finished but not yet accepted by the customer, so they moved to `SPRINT-05`.

#### REL-04

Released as [v0.2.0](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.2.0) on 2026-10-25.

### SPRINT-05

Members join a board by its link, highlight part of it, see LLM diagrams rendered on it, and work with a long text block in the side panel like an AI block, the customer accepts reusing earlier answers as context and seeing the context a query used, and the product runs in staging and production on the university VM.

- **Due:** 2026-10-31
- **Sprint Backlog:** [the issues scheduled into SPRINT-05](https://github.com/WellMadeTeam/workspace-ai-03/milestone/5)
- **Planned Velocity:** 26
- **Actual Velocity:** 5; `US-02`, `US-05`, `US-08`, and `US-14` were not accepted by the customer in this sprint, so they moved to `SPRINT-06`.

#### REL-05

- **Released:** [v0.3.0](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.3.0) on 2026-10-31.
- **Checked QRs:**
  - [QR-02](quality-requirements/qr/QR-02.md)
  - [QR-04](quality-requirements/qr/QR-04.md)

The result and the last check of each test are in the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).

### SPRINT-06

The customer accepts highlighting, reusing earlier answers as context, sharing LLM diagrams, and working with a long text block like an AI block, and the product records how teams go through the core task and exposes its request signals, both shown on self-hosted analytics and observability dashboards in staging and production; images from an LLM and the team's reference documents reach the board if time allows.

- **Due:** 2026-11-08
- **Sprint Backlog:** [the issues scheduled into SPRINT-06](https://github.com/WellMadeTeam/workspace-ai-03/milestone/6)
- **Planned Velocity:** 47
- **Actual Velocity:** 21; `US-09`, `US-10`, `US-17`, and `US-18` were not completed or accepted by the customer in this sprint, so they moved to `SPRINT-07`.

#### REL-06

- **Released:** [v0.4.0](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.4.0) on 2026-11-09.
- **Checked QRs:**
  - [QR-01](quality-requirements/qr/QR-01.md)
  - [QR-02](quality-requirements/qr/QR-02.md)
  - [QR-04](quality-requirements/qr/QR-04.md)

The result and the last check of each test are in the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).

### SPRINT-07

A production-ready draft of the usability test is ready for customer review and a teammate dry run, supported by working analytics and observability, with images from the LLM service provider and basic Markdown rendered in text blocks and AI conversation messages.

- **Due:** 2026-11-15
- **Sprint Backlog:** [the issues scheduled into SPRINT-07](https://github.com/WellMadeTeam/workspace-ai-03/milestone/7)
- **Planned Velocity:** 21
- **Actual Velocity:** 13 (`US-17`: 5 + `US-18`: 8); the two stories were completed and accepted at the Week 7 meeting.

The teammate dry run and customer acceptance of `US-19` move to `SPRINT-08`; image generation (`US-09`) returns to the unscheduled product backlog following [`DEC-050`](decisions.md#dec-050).

The test design follows [`DEC-046`](decisions.md#dec-046) and includes the participant and observer surveys, tasks and protocol, consent, private data repository, recordings folder, recruitment and session plan, usability quality requirement and manual test, and analysis plan.
Instrumentation is designed and implemented before the dry run; the dry run checks the wording, time limits, and instrumentation without counting as a participant session.
The draft must let another person run the test without asking the team to fill in missing instructions.
Basic Markdown support follows [`DEC-043`](decisions.md#dec-043), including numbered and unnumbered lists in blocks and conversation messages.
Reference documents are outside this sprint's scope; accounts and export remain behind the study and its analytics, per [`DEC-045`](decisions.md#dec-045).
The Week 7 handoff links the design and the scheduled execution work, with results, findings, triage, and the usability verdict due in SPRINT-08.

#### REL-07

- **Released:** [v0.5.0](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.0) on 2026-11-15.
- **Checked QRs:**
  - [QR-01](quality-requirements/qr/QR-01.md)
  - [QR-02](quality-requirements/qr/QR-02.md)
  - [QR-05](quality-requirements/qr/QR-05.md)
  - [QR-04](quality-requirements/qr/QR-04.md)

The result and the last check of each test are in the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).

### SPRINT-08

The team establishes whether the shared board helps representative participants brainstorm with an LLM, supported by sanitized usability evidence and a configuration evaluation of the repository released as REL-08.

- **Due:** 2026-11-21
- **Sprint Backlog:** [the issues scheduled into SPRINT-08](https://github.com/WellMadeTeam/workspace-ai-03/milestone/8)
- **Planned Velocity:** 0
- **Actual Velocity:** 0; this was a task sprint with no selected feature stories, and the unfinished results review and diagram fix moved to SPRINT-09 for the reasons in the [retrospective](../reports/week-08/sprint-retrospective.md).

This is a task sprint: no feature user stories are selected, so the hand-computed total of selected stories' points is 0.
Markdown acceptance and image generation return to the unscheduled product backlog alongside the other refined feature stories, with their estimates retained and no milestone, ownership values, or assignees until a later sprint is planned.

Before the first counted session, review the teammate dry-run evidence and resolve its blocking findings, confirm the study's recruitment and condition allocation, and freeze the protocol, analysis plan, and QR-06 measure and pass bar.
The proposed two teams of three require review against the customer's group-size decision in [DEC-049](decisions.md#dec-049); planning does not approve a different study design.
Instrumentation verification on the exact staging deployment must confirm successful reply and context-reuse events, the named store, the session link, `source=usability-test`, exclusion from product metrics, and isolation from production.
A failed verification blocks counted sessions until corrected and rerun; it is due before participants start, not with the results.

Run at least three eligible adult participant sessions, with five as the current design target and the proposed six-person allocation subject to review, on staging in person on the university network before the results are written.
Require durable consent and capture before each counted session, reset the synthetic seed, keep raw text and filtered telemetry in the private usability-data repository and recordings in the team-owned cloud folder, and publish only sanitized session notes.
The usability sessions took place during SPRINT-08; the teammate dry run is excluded.
On 2026-11-22, the team confirmed the remaining eligibility checks: all three participant sessions count within one shared-board team run; the [session confirmation](usability-tests/ut-01/sessions/README.md#eligibility-consent-and-capture-confirmation) records this update.
The UT-01 record and index name SPRINT-08 as the run sprint, and the sanitized session notes must supply the session dates and evidence of the prerequisites above.

Analyze the sessions using the frozen analysis plan, publish the results and stable findings, and triage every finding.
When a Critical or Major finding exists, schedule at least one resulting fix task in SPRINT-08 with its finding, story and AC-nn, and FR-nnn or ADR-nnn links; this does not schedule a new feature story.
Include landed fixes in REL-08 and move unfinished fixes to SPRINT-09 at sprint close with the reason recorded in the report.
With fewer than three counted sessions, publish the qualitative record and declared shortfall without aggregate statistics, keep UT-01 Planned, and claim no usability result.
Evaluate QR-06 QRT-01 and TOS-03 from the recorded evidence; a failed requirement stays visible, and an incomplete test stays Not verified or moves to SPRINT-09 with its reason.

The configuration plan documents the current configuration, and its public evaluation judges the artifacts by the local goals they serve, including tradeoffs and the first proposed change.
Configuration implementation is not required by the evaluation.
Update the glossary and risks, review the usability evidence and next steps with the customer at the Sprint Review, apply same-week feedback, and run the testing-plan rows scheduled for this sprint or declare their reason for moving to SPRINT-09.
Publish REL-08 after the sprint's changes merge, then record actual velocity, the retrospective, AI usage, and the Week 9 handoff at sprint close.

The [UT-01 results](usability-tests/ut-01/results.md) record three counted participant sessions in one team run, with assisted main-task completion and the QR-06 QRT-01 verdict reflected in the testing plan.
The full Sprint Review remains pending: the results were not ready at the meeting because testing was planned to take place after it.
The existing [triage](usability-tests/ut-01/results.md#triage) from merged [PR #406](https://github.com/WellMadeTeam/workspace-ai-03/pull/406) selects [#405](https://github.com/WellMadeTeam/workspace-ai-03/issues/405) for SPRINT-08, serving US-08 AC-01 and AC-03 through FR-012 and FR-020, and defers the seven Minor recommendations.
No customer acceptance or completed fix is claimed.
The unfinished diagram-discovery fix moved to SPRINT-09 because implementation and its unaided staging recheck were not completed for REL-08.
The member supplied the [QR-01 QRT-01 closeout output](../reports/week-08/qr-01-qrt-01.md) from 2026-11-22: 12 query-message reads exceeded two seconds and none were missed.
The result is Fails; the member confirms tested revision `0fa12cffbe3018876a5e39821625ba00aed98083` and staging on the university VM from the university network.
The [release preparation](../reports/week-08/release-preparation.md) preserves the pre-publication handoff; REL-08 was subsequently published as v0.5.1 below.
SPRINT-08's GitHub milestone closed on 2026-11-22 after four remaining open tasks initially moved to SPRINT-09, retaining ownership and priority.
The retrospective and AI disclosure tasks subsequently returned to SPRINT-08 alongside the Week 08 report task, for completion during this sprint's closeout on 22 November.
Only the unfinished results review and diagram fix remain carried into SPRINT-09; the [retrospective](../reports/week-08/sprint-retrospective.md) distinguishes that current handoff from the closure snapshot.

#### REL-08

- **Released:** [v0.5.1](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.1) on 2026-11-22.
- **Checked QRs:**
  - [QR-01](quality-requirements/qr/QR-01.md)
  - [QR-06](quality-requirements/qr/QR-06.md)

The result and the last check of each test are in the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).

### SPRINT-09

The customer can check the shared board's main journeys after small fixes, with acceptance-test results and handoff expectations recorded for REL-09.

- **Due:** 2026-11-29
- **Sprint Backlog:** [the issues scheduled into SPRINT-09](https://github.com/WellMadeTeam/workspace-ai-03/milestone/9)
- **Planned Velocity:** 0
- **Actual Velocity:** 0; no feature stories were selected, and unfinished tasks #433, #391, and #405 returned to the unscheduled product backlog for consideration during SPRINT-10 planning as recorded in the [retrospective](../reports/week-09/sprint-retrospective.md).

This task sprint selects no feature stories, so planned story points total 0.
Fix the customer-reported Markdown defect, the carried diagram-discovery issue, and small reproducible interaction defects from UT-01.
Complete the carried results review; keep its ownership and the diagram task's ownership unchanged.
Larger feature requests remain in the product backlog.
Prepare and rehearse the 7-minute presentation deck for the separate private submission.

Define UAT-01–UAT-03 before the review, covering shared-board queries, context reuse, and diagram sharing.
Prepare the meeting script, deploy the candidate to the university VM, and run the tests with the customer.
The in-person review was provisionally planned for 27 November; confirm its actual date and outcomes, with 29 November the deadline.
Leave time afterward for rework, release, and reporting.
Record each test's runner, build, result, and decision; record any missing review or test explicitly.

Recheck QR-02, QR-04, and QR-05, review open threshold goals, and record handoff expectations and remaining gaps.
QR-01 has no planned fix or recheck this sprint; report its existing failure alongside QR-06.
A targeted diagram recheck does not replace the original usability results.

After review and rework, publish REL-09 and record checked QRs and UATs.
Complete the Week 9 report, retrospective, AI usage, and private submission from merged evidence.
Address carried process actions in the retrospective.
At close, record actual velocity, return unfinished issues to the unscheduled backlog, clear ownership and assignees, and retain priorities.
For this closeout, #433, #391, and #405 return to the unscheduled product backlog; all other Sprint 9 tasks are treated as closed.
These three issues are candidates for SPRINT-10 planning, when selection sets the milestone and ownership together.

#### REL-09

- **Released:** [v0.5.2](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.2) on 2026-11-29.
- **Checked QRs:**
  - [QR-02](quality-requirements/qr/QR-02.md)
  - [QR-04](quality-requirements/qr/QR-04.md)
  - [QR-05](quality-requirements/qr/QR-05.md)

The result and the last check of each test are in the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).

- **Checked UATs:** None recorded for SPRINT-09.

No customer-observed UAT run or UAT-reviewed build is recorded.
The released build is `32b15b5eb21d5308b863a9d360896502873299a2`; the Week 09 report will supply the review details and evidence.

### SPRINT-10

The product is presented in class with bug fixes and improvements identified during the review and presentation preparation, and is ready for handoff to the customer.

- **Due:** 2026-12-06
- **Sprint Backlog:** [the issues scheduled into SPRINT-10](https://github.com/WellMadeTeam/workspace-ai-03/milestone/10)
- **Planned Velocity:** 0

This is a task sprint: no user stories are created or assigned to SPRINT-10, so the hand-computed total of selected story points is 0.
Prepare the class presentation, address the bug fixes and improvements identified during review and presentation preparation, and prepare the final release and customer handoff.
The milestone is the source of the selected tasks; unfinished Sprint 9 work remains in the unscheduled product backlog unless selected there.

The combined in-person Sprint Review and customer handoff is scheduled for 3 December 2026 at 09:00, with a 60-minute agenda.
The schedule leaves time before the 6 December 23:59 submission cutoff for handoff updates, review, checks, and the Moodle upload.
This is the scheduled arrangement; the meeting report or missing-handoff declaration will record what actually occurred.

Publish and deploy REL-10 before the handoff, prepare the handoff package and meeting script, and re-run the three active UATs with the customer when the meeting takes place.
If the handoff does not take place, declare the deviation and preserve the available evidence without claiming customer acceptance or a UAT run.
Complete the final report, reflection, retrospective, and AI usage, then close the sprint and prepare the final repository snapshot and submission.

#### REL-10

- **Released:** [v0.5.3](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.3) on 2026-12-06.
- **Checked QRs:**
  - [QR-06](quality-requirements/qr/QR-06.md): Sprint 10 reassessment of the original UT-01 evidence; no new execution.

The result and the last check of each test are in the [Quality Requirement Testing Plan](#quality-requirement-testing-plan).

- **Checked UATs:** None; the customer meeting was cancelled, as declared in the [missing-handoff record](https://github.com/WellMadeTeam/workspace-ai-03/blob/36c803d1249ea8203c9c80438953e16f5f4aa6b9/reports/week-10/README.md#deviations).

The final product commit is `bef9b88378345999fd74caf318f3b7bd8d34766c`.
No build was tested at a Sprint 10 handoff.
The [deployment record](../reports/week-10/deployment.md) records the unavailable VM connection in this session; the deployed tag and core task remain unverified.
Product code is frozen at the protected tag, and SPRINT-10 remains open until final closeout.

## Quality Requirement Testing Plan

Each row is one test, in the order of [the quality requirements index](quality-requirements/README.md); the test itself is defined in its requirement's file.

| QR | QRT | Status | Checked | Planned for sprint | Evidence |
| --- | --- | --- | --- | --- | --- |
| [QR-01](quality-requirements/qr/QR-01.md) | [QR-01 QRT-01](quality-requirements/qr/QR-01.md#qrt-01) | Fails | [SPRINT-08](#sprint-08) | [SPRINT-08](#sprint-08) | [Week 08 supplied run](../reports/week-08/qr-01-qrt-01.md) |
| [QR-02](quality-requirements/qr/QR-02.md) | [QR-02 QRT-01](quality-requirements/qr/QR-02.md#qrt-01) | Passes | [SPRINT-09](#sprint-09) | [SPRINT-09](#sprint-09) | [Week 09 results](../reports/week-09/README.md#quality-plan-results) |
| [QR-04](quality-requirements/qr/QR-04.md) | [QR-04 QRT-01](quality-requirements/qr/QR-04.md#qrt-01) | Passes | [SPRINT-09](#sprint-09) | [SPRINT-09](#sprint-09) | [Week 09 results](../reports/week-09/README.md#quality-plan-results) |
| [QR-05](quality-requirements/qr/QR-05.md) | [QR-05 QRT-01](quality-requirements/qr/QR-05.md#qrt-01) | Passes | [SPRINT-09](#sprint-09) | [SPRINT-09](#sprint-09) | [Week 09 results](../reports/week-09/README.md#quality-plan-results) |
| [QR-06](quality-requirements/qr/QR-06.md) | [QR-06 QRT-01](quality-requirements/qr/QR-06.md#qrt-01) | Passes | [SPRINT-10](#sprint-10) | [SPRINT-08](#sprint-08) | [Corrected UT-01 assessment](https://github.com/WellMadeTeam/workspace-ai-03/blob/36c803d1249ea8203c9c80438953e16f5f4aa6b9/docs/usability-tests/ut-01/results.md#team-task-results) |

QR-01 remains Fails after the supplied SPRINT-08 closeout run exceeded the two-second limit for 12 query-message reads.
Its evidence records member-confirmed provenance and the run after the planned sprint deadline; no fix or recheck is planned for SPRINT-09.
QR-06 Passes after the member's 2026-12-06 reassessment of the original SPRINT-08 UT-01 evidence, recorded in [PR #485](https://github.com/WellMadeTeam/workspace-ai-03/pull/485).
Tasks 1 and 2 were Unaided, and the member confirmed Task 1 reached its end state within 30 minutes: U=1, N=1, three counted participants, and no missing main-task outcomes.
Task 3 remains Assisted and is outside the main-task criterion; exact task durations remain unrecorded.
This Sprint 10 evidence review is not a new test execution; the corrected assessment is linked at its immutable review commit while the maintained usability-record correction awaits merge in #485.
A targeted diagram-discovery recheck does not replace UT-01 or establish its main-task timing.
Failed checks remain distinct from checks that did not run or lack sufficient evidence, which are Not verified.
QR-03 has a [member-confirmed scenario check](../reports/week-07/README.md#qr-03-scenario-check-2026-11-15), but its requirement defines no QRT, so it has no test row here.

## Progress Monitoring

- **Review:** the team's weekly review, Tuesday at 19:30, before the customer meeting; it reviews [threshold-of-success.md](threshold-of-success.md) and [risks.md](risks.md).
- **Checked by:** the accountable member of each scheduled issue reports its state, and the team walks the sprint backlog against the sprint's goal.
- **Visible at:** the [project's table view](https://github.com/orgs/WellMadeTeam/projects/1/views/3) and the sprints' [GitHub milestones](https://github.com/WellMadeTeam/workspace-ai-03/milestones).
