# v0.5.3

Render legacy use case diagrams in AI replies and reduce the polling interval of open AI conversations to one second.

From `v0.5.2`, no configuration change, database migration, or manual action beyond rebuilding and deploying this version is required.
Use the existing configuration and the [deployment runbook](https://github.com/WellMadeTeam/workspace-ai-03/blob/main/docs/deployment.md#deploy).

Known limitation: the polling fix has not had a new 30-minute staging latency check; the last recorded run exceeded two seconds on 12 query-message reads, so synchronization within two seconds is not yet verified for this version.

[Full changelog](https://github.com/WellMadeTeam/workspace-ai-03/blob/main/CHANGELOG.md#053---2026-12-06)
