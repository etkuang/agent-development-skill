## Purpose

Agree how the running agent should be observed and what the project should do when a confirmed service condition changes.

## Filename

`operations`

## Creation Condition

The project needs ongoing monitoring, alerts, automatic limits, scheduled upkeep or a recovery procedure for a running agent.

## Update Conditions

Update when service signals, response conditions, scheduled work, recovery or linked release procedures change.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `settings-dictionary`, `agent-workflow`, `data-storage`, `logging`, `memory`, `agent-testing`, `deployment`

## Content Requirements

Reuse logs, tests and delivery actions. Distinguish a service indicator from verified task success. Single-call failure paths belong in the workflow. Include measures affecting other requests or availability here. Obtain separate authorization before acting.

## Format

### Deliverable 1 — Operational actions

**Format** — A list, one entry per condition or scheduled action the developer needs.

**Content and requirements** — Name the observed signal and source, condition and time window if applicable, action or agreed destination, and the check that confirms completion or recovery. Link the relevant setting, metric, log or release step. Use a version or workload group when needed to compare like requests.

- For a usage or spending limit, distinguish a warning from an enforced limit. Use the agreed usage source and account for reporting delay if it changes the action.
- For a service interruption, describe when to suspend, defer or resume affected work. Use the agreed outcome check for any write whose result is uncertain.
- For scheduled cleanup, reference the storage or memory rule and how to verify the affected records and summaries. For a published tool, reference the relevant registration, client discovery check and restoration procedure.

**Example** — When the review backlog exceeds the developer's agreed wait limit for the selected period, the worker stops accepting additional reviews and returns the agreed deferred status. It resumes after the backlog returns to the agreed operating range and a representative review completes. Use the existing queue measurements and the review task's response contract.

When a real case reveals a defect, follow the [change and regression procedure](../development/implementation.md#fix-a-reproducible-failure). For monitoring design, see [Monitoring distributed systems](https://sre.google/sre-book/monitoring-distributed-systems/).
