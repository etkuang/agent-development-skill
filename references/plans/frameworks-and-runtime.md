## Purpose

Keep the current project's confirmed client platforms, hosting targets, runtime environments and framework choices in one plan as each part of the agent is designed.

## Filename

`frameworks-and-runtime`

## Creation Condition

Required.

## Update Conditions

Open after the initial task contracts. Add a row whenever a component choice becomes known, even during implementation. Update its row on a version, host, runtime or framework change and review consumers.

**Reference plans** — `task-scope`, `function-contracts`

## Content Requirements

Begin with the confirmed choices, even if only a backend host. With none yet, keep just the table headers. A direct API call through the current client is a valid choice. If the orchestration choice is open, use the [selection criteria](../technical-guidance/patterns/framework-selection.md) before recording it. Keep fixed platform bindings here, adjustable values in [settings](settings-dictionary.md), component behavior in its own plan and rollout instructions in [deployment](deployment.md).

## Format

### Deliverable 1 — Frameworks and runtime environments

**Format** — One table with exactly two columns, in the order below. Use one row per confirmed choice.

**Content and requirements**

- **Component or purpose** identifies what the choice applies to, such as the mobile client, frontend hosting, backend runtime or workflow orchestration.
- **Confirmed choice** gives the agreed client platform, hosting target, operating system, runtime or framework. For a client, name the supported platforms, such as Android, iOS, Windows, macOS or Linux. For a hosted component, identify where it will run. Append a confirmed version immediately after the name in this cell. If the developer settles the version later, update the same row.

**Example** — At the first discussion, the backend hosting target is the only confirmed choice, so the first row stands alone. Add the second row when the developer chooses LangGraph during workflow design.

| Component or purpose | Confirmed choice |
| --- | --- |
| Backend hosting | The team's server running Ubuntu 24.04 |
| Workflow framework | LangGraph |
