# Week 09 report

Workspace for AI collaboration, team `workspace-ai-03` (WellMadeTeam).
SPRINT-09, ending 29 November 2026; product baseline [`32b15b5`](https://github.com/WellMadeTeam/workspace-ai-03/commit/32b15b5eb21d5308b863a9d360896502873299a2).

## Summary

The increment fixes Markdown tables, escaped line breaks, text editing controls, and Delete-key behavior.
REL-09 is `v0.5.2`, from `32b15b5`; no customer-reviewed build exists this sprint.
Customer unavailability cancelled the review: UAT-01, UAT-02, and UAT-03 were **Not run**, and no story acceptance or handoff expectations were confirmed.
Three quality tests pass and two retain their earlier failures; TOS-02 missed its original deadline.
Setup, deployment, and feature documentation support handoff preparation; the deferred review and UATs belong to the next customer meeting in Sprint 10.

## Quality plan results

The [testing plan](../../docs/project-plan.md#quality-requirement-testing-plan) retains each test's status and evidence.

| Test | Result | Last check | Evidence |
| ---- | ------ | ---------- | -------- |
| [QR-02 QRT-01](../../docs/quality-requirements/qr/QR-02.md#qrt-01) | Passes | SPRINT-09 | [Product CI](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/46293203575); member-confirmed pass. |
| [QR-04 QRT-01](../../docs/quality-requirements/qr/QR-04.md#qrt-01) | Passes | SPRINT-09 | Member-supplied setup run on `main`, `32b15b5`: containers up at 64 s, board open at 66 s, AI reply at 67 s, below 600 s; no tracked changes, only ignored `app/backend/.env`. |
| [QR-05 QRT-01](../../docs/quality-requirements/qr/QR-05.md#qrt-01) | Passes | SPRINT-09 | [Recorded result #449](https://github.com/WellMadeTeam/workspace-ai-03/pull/449); supplied staging output received an AI reply and returned exactly one `/messages` log point, `client_error`, `duration_ms=3.567`. |
| [QR-01 QRT-01](../../docs/quality-requirements/qr/QR-01.md#qrt-01) | Fails | SPRINT-08 | [Supplied run](../week-08/qr-01-qrt-01.md): 12 reads above 2 s, none lost; no Sprint 9 recheck. |
| [QR-06 QRT-01](../../docs/quality-requirements/qr/QR-06.md#qrt-01) | Fails | SPRINT-08 | [UT-01 results](../../docs/usability-tests/ut-01/results.md#team-task-results): 0/1 team runs completed unaided. |

QR-02's frontend and backend test steps took 6 s and 3 s; the [deliberately broken-branch evidence](../week-05/README.md#qr-02-qrt-01-2026-10-31) remains the earlier check.
QR-05's request ID was `9598e37c9c3543ec8df512dfea5294a6`; the supplied output first returned zero matches, then one.
The recorded Passes verdict is retained; this excerpt alone does not show the [SLI-01](../../docs/observability.md#sli-01) P95, ingestion deadline, or production isolation.
QR-03 defines no QRT and therefore has no row; no tests are Not verified or Dropped in the maintained plan.

## Threshold review

| Goal | Observed result | Status after review |
| ---- | --------------- | ------------------- |
| [TOS-02](../../docs/threshold-of-success.md#tos-02) | The [late synchronization run](../week-08/qr-01-qrt-01.md) exceeded 2 s for 12 reads; the Week 7 deadline passed without the required evidence. | Missed |

TOS-02 was the only Open goal at this review; TOS-01 and TOS-03 retain their earlier Missed outcomes.
This evidence review records no customer decision or change to the success bar.

## Handoff preparation

The [cancelled-review record](https://github.com/WellMadeTeam/workspace-ai-03/issues/436#issuecomment-7258044431) explains why no Sprint 9 meeting report or customer handoff expectations exist.
The [setup guide](../../docs/setup.md), [deployment runbook](../../docs/deployment.md), [features](../../docs/features.md), and [sanitized usability results](../../docs/usability-tests/ut-01/results.md) are available.
The release is complete; customer acceptance and agreement on the handoff package are deferred to the next meeting.
Production is reached from the university network; access details belong in the private Moodle wrapper.

## Coverage

| Deliverable | Evidence |
| ----------- | -------- |
| Sprint plan | [docs/project-plan.md#sprint-09](../../docs/project-plan.md#sprint-09), [docs/project-plan.md#sprint-10](../../docs/project-plan.md#sprint-10) |
| UAT record | [docs/user-acceptance-tests.md](../../docs/user-acceptance-tests.md) defines the three journeys; all three Sprint 9 runs were Not run because the review was cancelled. |
| Sprint 9 UAT run | No customer-observed run; [cancellation confirmation](https://github.com/WellMadeTeam/workspace-ai-03/issues/436#issuecomment-7258044431). |
| REL-09 | [docs/project-plan.md#rel-09](../../docs/project-plan.md#rel-09), [v0.5.2](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.2), [released changelog](https://github.com/WellMadeTeam/workspace-ai-03/blob/main/CHANGELOG.md#052---2026-11-29). |
| Meeting script | [reports/week-09/meeting-script.md](meeting-script.md) |
| Meeting report | No meeting held; [cancellation confirmation](https://github.com/WellMadeTeam/workspace-ai-03/issues/436#issuecomment-7258044431). |
| Meeting transcript | None: the meeting was cancelled. |
| Sprint retrospective | [reports/week-09/sprint-retrospective.md](sprint-retrospective.md) |
| AI usage | [reports/week-09/ai-usage.md](ai-usage.md) |

## Contribution

| GitHub username | Contribution |
| --------------- | ------------ |
| @danmaninc | [Sprint plan #443](https://github.com/WellMadeTeam/workspace-ai-03/pull/443), [Markdown fixes #447](https://github.com/WellMadeTeam/workspace-ai-03/pull/447), [review script #448](https://github.com/WellMadeTeam/workspace-ai-03/pull/448), [quality results #449](https://github.com/WellMadeTeam/workspace-ai-03/pull/449), and [interaction review #451](https://github.com/WellMadeTeam/workspace-ai-03/pull/451). |
| @Kamil116 | [Three UAT definitions #445](https://github.com/WellMadeTeam/workspace-ai-03/pull/445) and [Markdown review #447](https://github.com/WellMadeTeam/workspace-ai-03/pull/447). |
| @hrrrsss | [Text editing and Delete fix #451](https://github.com/WellMadeTeam/workspace-ai-03/pull/451), reviews of [Markdown #447](https://github.com/WellMadeTeam/workspace-ai-03/pull/447) and [quality results #449](https://github.com/WellMadeTeam/workspace-ai-03/pull/449). |
| @AntonChulakov | [Review coordination #436](https://github.com/WellMadeTeam/workspace-ai-03/issues/436); no customer meeting took place. |

## Repository evidence

Merged evidence: [product fixes #447](https://github.com/WellMadeTeam/workspace-ai-03/pull/447), [interaction fixes #451](https://github.com/WellMadeTeam/workspace-ai-03/pull/451), [UATs #445](https://github.com/WellMadeTeam/workspace-ai-03/pull/445), and [quality results #449](https://github.com/WellMadeTeam/workspace-ai-03/pull/449).
Green checks on `main` at `32b15b5`: [links](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/46293203572), [Markdown](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/46293203553), [workflows](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/46293203591), [product CI](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/46293203575), and [documentation build](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/46293203619).

## Deviations

The Sprint 9 review was cancelled because Customer was unavailable and deferred to the next meeting; no UAT verdicts, story acceptance decisions, public meeting artifacts, or confirmed handoff expectations are claimed.
Sprint scheduling used Accountable-only ownership rather than separate Responsible and Accountable fields.
QR-02 reused the earlier broken-branch check; the supplied QR-05 excerpt establishes log correlation but omits the full timing, P95, and isolation evidence.

## Privacy

No private-only material was committed to the repository.
