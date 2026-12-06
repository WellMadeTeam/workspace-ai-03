# REL-10 deployment record

**Date:** 2026-12-06

**Status:** Not attempted; deployment is unavailable to this agent session because no university VM connection or configured campus deployment session was supplied.
The session has no `VM_HOST`, `VM_USER`, `STAGING_URL`, or `PRODUCTION_URL` set.
This records a limitation of the current session, not a confirmed VM outage or a failed deployment attempt.

## Target build

- **Published release:** [v0.5.3](https://github.com/WellMadeTeam/workspace-ai-03/releases/tag/v0.5.3), published on 2026-12-06.
- **Protected tag:** [`v0.5.3`](https://github.com/WellMadeTeam/workspace-ai-03/tree/v0.5.3).
- **Commit:** [`bef9b88378345999fd74caf318f3b7bd8d34766c`](https://github.com/WellMadeTeam/workspace-ai-03/commit/bef9b88378345999fd74caf318f3b7bd8d34766c).
- **Procedure:** [deployment runbook](../../docs/deployment.md#deploy), staging first and production from the same tag after verification.

## Evidence available

No VM checkout, image build, database backup, container start, API response, or browser core-task verification is recorded by this session.
No deployed tag or commit has been verified, and no deployment member or successful deployment date is claimed.
GitHub's passing documentation-site deploy is not a product deployment to the university VM.

## Deployment limitation and follow-up

The customer meeting was cancelled, as recorded in the [missing-handoff declaration](https://github.com/WellMadeTeam/workspace-ai-03/blob/36c803d1249ea8203c9c80438953e16f5f4aa6b9/reports/week-10/README.md#deviations); no tagged build was tested at a handoff.
GitHub publication does not resolve the missing VM verification.
A member with campus access must deploy the target tag using the runbook and supply sanitized evidence for both environments: their GitHub username, date, exact tag and full commit SHA, clean tracked product files, database backup where applicable, image build and container start results, API status, and core-task outcome.
Record any actual failure and rollback, or the actual reason deployment is unavailable, without private addresses or credentials.
The [release preparation](release-preparation.md#deploy-and-verify-before-the-handoff) lists the identity checks.
Until this evidence is supplied, the tagged product's deployment and handoff availability remain unverified.
The final report and handoff must preserve this limitation if it is unresolved at the cutoff.
