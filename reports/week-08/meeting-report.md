# Week 8 meeting report

## Metadata

- **Date:** 2026-11-19
- **Duration:** approximately 25 minutes
- **Attended:** Customer, danmaninc, AntonChulakov, hrrrsss
- **Presented:** the usability-test procedure, consent, three tasks, SUS and open-ended feedback; Markdown in text blocks and AI conversations; copying AI and text blocks with independent conversations
- **Dashboards, results, and quality tests shown:** not evidenced in the transcript; the usability test was still planned for later that day or week
- **Recording permission:** permitted, as previously confirmed by the member; the permission exchange is outside the supplied transcript
- **Transcript publication permission:** permitted, as previously confirmed by the member; the permission exchange is outside the supplied transcript
- **Private transcript sharing permission:** not applicable; transcript publication is permitted
- **Transcript:** [sanitized English transcript](meeting-transcript.md)
- **Script:** [meeting-script.md](meeting-script.md), reconstructed from the brief account; the [Week 9 script](../week-09/meeting-script.md) prepares the carried results review and questions
- **Evidence limitation:** the supplied automatic transcript supplements the member’s account; audio was not available for verification
- **Review coverage:** the meeting reviewed the test plan, not its results; the member confirmed that the results review and unanswered questions moved to Week 9 and that the results review has not yet taken place

## Previous action points

All rows cite the [Week 7 action points](../week-07/meeting-report.md#action-points).
The outcomes below also use a repository and GitHub audit on 2026-11-29; later evidence is identified separately from what the meeting established.

| Action | Outcome | Decision |
| --- | --- | --- |
| [Week 7](../week-07/meeting-report.md#action-points): "Finalize the usability study questionnaire and observer checklist" | Carried out: the [surveys](../../docs/usability-tests/ut-01/surveys.md), [session template](../../docs/usability-tests/ut-01/sessions/README.md#session-template), and [observation sheet](../../docs/usability-tests/ut-01/sessions/README.md#observation-sheet) were published before the meeting through [#310](https://github.com/WellMadeTeam/workspace-ai-03/issues/310), [#347](https://github.com/WellMadeTeam/workspace-ai-03/issues/347), [#348](https://github.com/WellMadeTeam/workspace-ai-03/issues/348), and [#349](https://github.com/WellMadeTeam/workspace-ai-03/issues/349). Preparing the instruments does not establish collection of every planned measure. | [DEC-053](../../docs/decisions.md#dec-053) |
| [Week 7](../week-07/meeting-report.md#action-points): "Create scenario-based dashboards for key analytical insights (e.g., AI adoption rate)" | Not verified: the [dashboard inventory](../../docs/analytics.md#the-dashboards) lists context-reuse completions, attempts, and smoke events. It does not establish the additional scenario reports requested in Week 7; dashboard configuration outside the repository needs member confirmation. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Show the user when a connected block receives a summary instead of a whole conversation" | Not carried out in the audited code: the backend builds summaries, but the [message response](../../app/backend/src/schemas/message.py) exposes context references without a summary/full-conversation distinction, and the [reference UI](../../app/frontend/src/pages/whiteboard/ui/message-references.tsx) does not display that distinction. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Add a user story for basic Markdown formatting in AI answers and text blocks" | Carried out: [US-19](https://github.com/WellMadeTeam/workspace-ai-03/issues/324) was created and [#326](https://github.com/WellMadeTeam/workspace-ai-03/issues/326) implemented [FR-024](../../docs/functional-requirements/fr/FR-024.md). The demonstrated escaping defect left acceptance open; creating the story and accepting it are separate outcomes. | [DEC-055](../../docs/decisions.md#dec-055) |
| [Week 7](../week-07/meeting-report.md#action-points): "Write the architecture decisions as proposed in plain text" | Prose decisions already exist in the [ADR index](../../docs/architecture/adr/README.md), delivered by [#145](https://github.com/WellMadeTeam/workspace-ai-03/issues/145) and [#267](https://github.com/WellMadeTeam/workspace-ai-03/issues/267). Their recorded status is Accepted, not Proposed; no further Week 8 rewrite is evidenced, so the exact requested revision remains unverified. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Comment on each story issue changed or accepted in Weeks 5-7" | Partly carried out: [US-06](https://github.com/WellMadeTeam/workspace-ai-03/issues/42#issuecomment-6545894821) records its reworded criteria and DEC-028, and other Week 5–6 verdict comments cite decisions. [US-16](https://github.com/WellMadeTeam/workspace-ai-03/issues/228) has no comments; [US-17](https://github.com/WellMadeTeam/workspace-ai-03/issues/277#issuecomment-6900811625) and [US-18](https://github.com/WellMadeTeam/workspace-ai-03/issues/278#issuecomment-6900806723) say “Accepted per meeting” without DEC-nnn references, so the action is incomplete. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Add a user story for automatic block titling/summarization using the LLM" | Not verified: no corresponding story was found among the audited repository issues. [#226](https://github.com/WellMadeTeam/workspace-ai-03/issues/226) implements conversation summarization for context; it is not an automatic-title story. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Reword the 'board is full' message" | Already carried out: the [board gate](../../app/frontend/src/pages/whiteboard/ui/board-gate.tsx) says “Maximum of 10 members reached” using the configured member limit, without a “10 out of 10” count. The wording predates Week 7; this audit closes a stale carried action without claiming a new Week 8 change. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Choose the diagram kinds to support" | Carried to Week 9 with the member-confirmed question about Customer’s three most-used diagram kinds. [FR-012](../../docs/functional-requirements/fr/FR-012.md) specifies Mermaid rendering, but does not establish that this customer-specific choice was made. | None |

## Previous open questions

| Question | Answer | Decision |
| --- | --- | --- |
| [Week 7](../week-07/meeting-report.md#open-questions): "Which three kinds of diagrams does the customer use most?" | No answer recorded in the transcript; the member confirmed that this question moved to Week 9. | None |
| [Week 7](../week-07/meeting-report.md#open-questions): "Should the control group be included if recruitment numbers are low?" | Answered in the [UT-01 results record](../../docs/usability-tests/ut-01/results.md#session-count-and-shortfall): Customer had agreed the control group was desirable but optional depending on recruitment, and recruitment did not provide one. The supplied transcript does not discuss the control group, so it does not date that agreement or establish that this meeting made it. | None; no control-group decision is evidenced in this meeting |

## Summary

- Customer found the usability-test plan well thought through after hearing about the tasks, consent, SUS, open-ended feedback, and a partial internal rehearsal; the team aimed to run it that day and obtain results during SPRINT-08.
- Asking the LLM to explain commonly used Markdown exposed an escaping/rendering defect; a pizza-dough recipe rendered successfully, and danmaninc committed to fixing the corner case without a formal US-19 acceptance verdict.
- Customer endorsed copying AI and text blocks, including continuing copied AI conversations independently.
- The team deferred additional image work to avoid disrupting the usability test, and Customer agreed.
- The test's results, findings, QR/QRT outcome, threshold outcome, and next steps based on results were not reviewed; this meeting cannot establish completion of Assignment 8's results Sprint Review.

## Decisions

- [DEC-053: Run the usability test and aim to obtain its results during SPRINT-08.](../../docs/decisions.md#dec-053)
- [DEC-054: Defer additional image work until after the usability test.](../../docs/decisions.md#dec-054)
- [DEC-055: Fix the escaped-Markdown rendering defect in US-19.](../../docs/decisions.md#dec-055)
- [DEC-056: Support copying AI and text blocks, with copied AI conversations continuing independently.](../../docs/decisions.md#dec-056)

## Action points

| Action | Owner | Due |
| --- | --- | --- |
| Conduct the usability test | AntonChulakov, danmaninc, hrrrsss | During SPRINT-08 (Week 8) |
| Fix the escaped-Markdown rendering bug found by Customer during the demonstration, tracked by [#431](https://github.com/WellMadeTeam/workspace-ai-03/issues/431) | danmaninc | During SPRINT-09 (Week 9) |
| Put the carried question about Customer’s three most-used diagram kinds to Customer at the review | danmaninc | During SPRINT-09 (Week 9) |

The diagram question’s Week 9 carry-over was confirmed by the member after the original meeting; it is not presented as a new agreement made on 19 November.
The Markdown fix is now implemented in [PR #447](https://github.com/WellMadeTeam/workspace-ai-03/pull/447), closing #431; this later outcome does not establish Customer’s acceptance of US-19.
Other unconfirmed Week 7 actions remain open for reconciliation in the [Week 9 review](../week-09/meeting-script.md#agenda).

## Open questions

| Question | What it would change | Follow-up |
| --- | --- | --- |
| Which three kinds of diagrams does the customer use most? | Diagram support and the usability test's task. | danmaninc, carried from Week 7 into Week 9 as confirmed by the member |
| Does US-19 meet its criteria after the escaped-Markdown fix? | Customer acceptance of Markdown support. | danmaninc, during SPRINT-09 (Week 9) |

## Disagreements

| Your position | Customer's position | What you changed |
| --- | --- | --- |
| Markdown support was presented for review. | Customer found a rendering bug. | Full implementation and acceptance remain unconfirmed; danmaninc agreed to fix the escaping defect, but no fix or formal story verdict is evidenced in this meeting. |
