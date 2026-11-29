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
- **Script:** [meeting-script.md](meeting-script.md), reconstructed from the brief account
- **Evidence limitation:** the supplied automatic transcript supplements the member’s account; audio was not available for verification
- **Review coverage:** the meeting reviewed the test plan, not its results; the full results Sprint Review required by #391 remains separate follow-up

## Previous action points

All rows cite the [Week 7 action points](../week-07/meeting-report.md#action-points).
An unconfirmed outcome below does not close the action or establish that the work was not done.

| Action | Outcome | Decision |
| --- | --- | --- |
| [Week 7](../week-07/meeting-report.md#action-points): "Finalize the usability study questionnaire and observer checklist" | The usability-test procedure was presented and execution during SPRINT-08 was confirmed; the transcript shows the procedure and describes SUS and open-ended feedback, plus a partial internal rehearsal; it does not establish the complete observer checklist or instrument verification. | [DEC-053](../../docs/decisions.md#dec-053) |
| [Week 7](../week-07/meeting-report.md#action-points): "Create scenario-based dashboards for key analytical insights (e.g., AI adoption rate)" | Not established by the transcript; remains unclosed here. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Show the user when a connected block receives a summary instead of a whole conversation" | Not established by the transcript; remains unclosed here. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Add a user story for basic Markdown formatting in AI answers and text blocks" | The story exists as [US-19](https://github.com/WellMadeTeam/workspace-ai-03/issues/324); the feature was demonstrated, but customer acceptance remained open after escaped Markdown broke rendering. | [DEC-055](../../docs/decisions.md#dec-055) |
| [Week 7](../week-07/meeting-report.md#action-points): "Write the architecture decisions as proposed in plain text" | Not established by the transcript; remains unclosed here. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Comment on each story issue changed or accepted in Weeks 5-7" | Not established by the transcript; remains unclosed here. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Add a user story for automatic block titling/summarization using the LLM" | Not established by the transcript; remains unclosed here. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Reword the 'board is full' message" | Not established by the transcript; remains unclosed here. | None |
| [Week 7](../week-07/meeting-report.md#action-points): "Choose the diagram kinds to support" | Not established by the transcript; remains unclosed here. | None |

## Previous open questions

| Question | Answer | Decision |
| --- | --- | --- |
| [Week 7](../week-07/meeting-report.md#open-questions): "Which three kinds of diagrams does the customer use most?" | No answer recorded in the transcript; remains open. | None |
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
| Fix the escaped-Markdown rendering bug found by Customer during the demonstration | danmaninc | During SPRINT-09 (Week 9) |

One action point after Week 8 is evidenced; #391 requires at least two, so that requirement remains unmet.
The unconfirmed Week 7 actions above remain open; new due weeks cannot be attributed to this meeting without further evidence.

## Open questions

| Question | What it would change | Follow-up |
| --- | --- | --- |
| Which three kinds of diagrams does the customer use most? | Diagram support and the usability test's task. | danmaninc, carried from Week 7; no new due week recorded |
| Does US-19 meet its criteria after the escaped-Markdown fix? | Customer acceptance of Markdown support. | danmaninc, during SPRINT-09 (Week 9) |

## Disagreements

| Your position | Customer's position | What you changed |
| --- | --- | --- |
| Markdown support was presented for review. | Customer found a rendering bug. | Full implementation and acceptance remain unconfirmed; danmaninc agreed to fix the escaping defect, but no fix or formal story verdict is evidenced in this meeting. |
