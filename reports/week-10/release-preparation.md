# REL-10 release preparation

**State:** [v0.5.3](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.3) published on 2026-12-06 at 17:38:04 UTC for [#473](https://github.com/WellMadeTeam/workspace-ai-03/issues/473).
The dated changelog merged in [PR #483](https://github.com/WellMadeTeam/workspace-ai-03/pull/483) before publication.
The unavailable deployment connection is recorded in [deployment.md](deployment.md); no successful VM deployment is claimed.

## Tagged product

- **Protected tag and release title:** [`v0.5.3`](https://github.com/WellMadeTeam/workspace-ai-03/tree/v0.5.3), a patch after `v0.5.2` for the two included fixes.
- **Inspected main commit:** [`bef9b88378345999fd74caf318f3b7bd8d34766c`](https://github.com/WellMadeTeam/workspace-ai-03/commit/bef9b88378345999fd74caf318f3b7bd8d34766c).
- **Release body:** [release-notes.md](release-notes.md), matches the published upgrade note and ends with the released changelog link on `main`.

The final MVP designation does not require changing the team's existing pre-1.0 version series.
The tag was unused before creation and now identifies the final product commit on `main`.
Product code is frozen at this tag; subsequent documentation merges may change `main` without changing the tagged product.
No tag update or deletion is permitted by the active ruleset.

Included user-visible changes come from these merged pull requests:

- [#469](https://github.com/WellMadeTeam/workspace-ai-03/pull/469): poll an open AI conversation every second, with the latency script and procedure aligned to that interval.
- [#471](https://github.com/WellMadeTeam/workspace-ai-03/pull/471): render legacy `usecaseDiagram` replies and anonymous use cases while preserving their source; guide new use case replies toward native `usecase-beta` syntax.

The candidate also updates backend FastAPI, HTTPX, and charset-normalizer dependencies, frontend dependencies and tooling, and repository documentation and checks.
The inspected diff introduces no configuration variable, database migration, or setup/deployment procedure change.
Upgrading from `v0.5.2` requires rebuilding and deploying with the existing configuration under the [deployment runbook](../../docs/deployment.md#deploy).

## Evidence and limits

The inspected candidate's [product checks](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/47661235958), [Markdown check](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/47661236018), [link check](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/47661235879), [Actionlint](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/47661235936), and [documentation build](https://github.com/WellMadeTeam/workspace-ai-03/actions/runs/47661235934) passed.
The documentation workflow's deploy job publishes the documentation site; it is not evidence of deployment to the university VM.
The merged fix PRs record frontend lint, formatting, build, tests, and local diagram verification.
This preparation performs no new product test or deployed quality requirement test.

- [QR-01](../../docs/quality-requirements/qr/QR-01.md#qrt-01) retains its failed [Week 08 run](../week-08/qr-01-qrt-01.md): 12 query-message reads exceeded two seconds, with a 2,129 ms maximum and no missed reads.
  The one-second polling fix has no recorded 30-minute staging rerun, so it does not establish a passing verdict.
- [QR-06](../../docs/quality-requirements/qr/QR-06.md) Passes after the Sprint 10 reassessment recorded in [PR #485](https://github.com/WellMadeTeam/workspace-ai-03/pull/485) and its [corrected UT-01 assessment](https://github.com/WellMadeTeam/workspace-ai-03/blob/36c803d1249ea8203c9c80438953e16f5f4aa6b9/docs/usability-tests/ut-01/results.md#team-task-results).
  The member corrected Tasks 1 and 2 to Unaided and confirmed Task 1's end state within 30 minutes; this checks the original study evidence and is not a new execution.
  Task 3 remains Assisted, and exact task durations remain unrecorded.
- QR-02, QR-04, and QR-05 retain their recorded Sprint 9 results in the [testing plan](../../docs/project-plan.md#quality-requirement-testing-plan); this record does not count them as Sprint 10 checks.
- No Sprint 10 UAT ran because the customer meeting was cancelled, as declared in the [missing-handoff record](https://github.com/WellMadeTeam/workspace-ai-03/blob/36c803d1249ea8203c9c80438953e16f5f4aa6b9/reports/week-10/README.md#deviations).
  No handoff-tested build or customer acceptance is claimed.
  The UAT and final-report updates are maintained in [PR #485](https://github.com/WellMadeTeam/workspace-ai-03/pull/485), and the meeting script belongs to [#481](https://github.com/WellMadeTeam/workspace-ai-03/issues/481).

The [deployment record](deployment.md) records why deployment cannot be performed from this session and which evidence remains missing.
The deployed tag, commit, and core-task result are therefore not verified here; this is not evidence that the VM is unavailable.
If campus access or the VM prevents deployment, record the actual reason, date, and handoff impact without claiming a deployed release.

## Publish and freeze

1. Completed: selected final product commit `bef9b88378345999fd74caf318f3b7bd8d34766c` on `main`, confirmed green checks and no remaining open product PRs, and created `v0.5.3` on that SHA.
2. Completed: rechecked the [active tag ruleset](https://github.com/WellMadeTeam/workspace-ai-03/rules/25309477).
   On 2026-12-06 it covers `refs/tags/v*`, blocks deletion, updates, and non-fast-forward updates, and has no bypass actors.
3. Completed: [changelog PR #483](https://github.com/WellMadeTeam/workspace-ai-03/pull/483) merged on 2026-12-06 at 17:36:04 UTC, before release publication.
   It moves both included fixes under `Fixed` in the dated `0.5.3` section, links to the existing tag, and leaves Unreleased empty.
   Earlier released sections are unchanged.
4. Completed: published the GitHub release titled exactly `v0.5.3` on 2026-12-06 at 17:38:04 UTC with [release-notes.md](release-notes.md).
   Verified the Full changelog link targets the dated section on `main`, the changelog heading links the tagged source, Unreleased is empty, and the protected tag resolves to the selected SHA.
5. Maintain the product code freeze under [the final repository rules](https://github.com/inno-itpd/itpd/blob/main/requirements/repository-requirements.md#the-final-repository-state).
   Documentation, reports, the reflection, the changelog, and release blocks may still merge until the 2026-12-06 23:59 cutoff; all public repository changes stop at that deadline.
   Keep [SPRINT-10](https://github.com/WellMadeTeam/workspace-ai-03/milestone/10) open until [PART-6, #477](https://github.com/WellMadeTeam/workspace-ai-03/issues/477).

The [REL-10 block](../../docs/project-plan.md#rel-10) records the published version, Sprint 10 QR-06 reassessment, and absence of UAT execution.
AC-01 and AC-02 now have published release, tag, upgrade-note, and changelog evidence for the accountable reviewer to verify.

## Deploy and verify before the handoff

Use the [staging and production procedures](../../docs/deployment.md#deploy) from a machine on the university network, checking out `v0.5.3` in each deployment instead of a moving branch.
Build the images, back up each existing database, and start staging first.
Verify staging and any selected deployed tests before deploying the same tag to production.
Keep production verification to the API and [core task](../../docs/deployment.md#verify); run quality requirement tests only on staging.

In each VM checkout, capture the following alongside the Compose build/start output:

```bash
git describe --tags --exact-match HEAD
git rev-parse HEAD
git rev-parse 'v0.5.3^{commit}'
git status --short -- app scripts
cd app
docker compose ps
```

The tag must be `v0.5.3`, both SHAs must match the published tag's commit, and the tracked product files must have no local changes.
Record the image build and container restart as well as the checkout identity: a checkout alone does not prove which build is running.

Update [the deployment record](deployment.md) after the attempt with the date, member's GitHub username, environment, tag, full SHA, build/start results, API status, core-task outcome, and any rollback or unavailable-deployment reason.
Use only a placeholder address, and link this evidence from the final weekly report and the release preparation record.
For AC-03, the deployment record preserves the unavailable-to-session reason allowed by the issue; it does not establish a deployed build or satisfy the assignment's successful-deployment target.

The release block now carries `**Released:**`, `**Checked QRs:**`, the testing-plan sentence, and `**Checked UATs:**` from the available Sprint 10 evidence.
The final report and handoff must retain the deployment limitation if no later campus verification is supplied.
The accountable reviewer verifies #473's publication, recorded deployment unavailability, and freeze criteria before approving the release PR.
Final milestone closure, issue disposition, VM shutdown, and the repository snapshot remain in #477.

## Preparation checks

- Repository-wide Markdown lint passed with `npx markdownlint-cli2 "**/*.md"`.
- Repository-wide offline Lychee checking and the new documents' local file links and whitespace checks passed; the release body ends with the expected Full changelog line.
- The full repository Lychee run failed with external connection errors, including GitHub URLs verified separately through the GitHub API; it is not recorded as a passing link check.
  After publication, the released changelog section is present on `main` and its version/date match the release note.
- GitHub CI passed on the changelog PR and the preceding release-preparation revision; the publication update must also pass the release PR checks before merge.
- Compared `app/` and `scripts/` on `main` with `v0.5.3`: no diff, confirming the product freeze through the merged changelog.

## AI assistance

Codex read #473 and the course rules, compared the candidate with `v0.5.2`, inspected GitHub release, protection, milestone, and CI state, created the protected tag, split the changelog task, prepared the changelog and release-evidence PRs, and published the release after the changelog merged.
Codex then updated the release block and publication record against the GitHub API and the newer handoff evidence in PR #485.
The scope and validation claims were checked against the repository diff, merged PRs, and GitHub API responses.
Include this work and its final verification results in the Week 10 AI usage report tracked by [#478](https://github.com/WellMadeTeam/workspace-ai-03/issues/478).
