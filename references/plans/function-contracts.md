## Purpose

This plan defines the implementation priority, input conditions and output requirements for each current task.

## Filename

`function-contracts`

## Creation Condition

Required.

## Update Conditions

Revise a current task when priority, required input, observable result or handling of incomplete work changes. Recheck membership after a scope change.

**Reference plans** — `task-scope`

## Content Requirements

Cover current tasks only. Refer to [task identifiers](task-scope.md). Keep measurable acceptance in [agent-testing](agent-testing.md).

## Format

### Deliverable 1 — Priorities, inputs and outputs for current tasks

**Format** — A table with one row per current task, highest implementation priority first. If the scope contains no current tasks, keep the table header with no task rows.

**Content and requirements** — Use each task's name from `task-scope.md` to refer to its definition. Record its agreed implementation priority, what it needs in order to run, and what it must produce or change. Name each required form of content, such as text, images or audio, in the corresponding input or output cell.

**Table fields**

- **Implementation priority** records the rank or priority label agreed with the developer.
- **Task name** links the current task's exact identifier to `task-scope.md`.
- **Input conditions** describe the required data and starting state, including any fields or formats the task depends on.
- **Output requirements** specify the required content, format and destination of the result, or the state change the task must make, as applicable. When users want to see sources, record how the interface will display them in this cell.
- **Interruption or partial completion** records how the interface displays each applicable outcome and whether to keep any results already produced. Leave this cell blank when neither outcome applies.

**Example**

| Implementation priority | Task name | Input conditions | Output requirements | Interruption or partial completion |
| --- | --- | --- | --- | --- |
| 1 | [review_diff](task-scope.md) | The reviewer supplies a unified diff with file paths and hunk headers. | Return editable draft comments. Beside each finding, show the file path and changed line number as a link that opens the cited line in the diff. Return a brief summary if there are no findings. | If the reviewer stops the review after two of three files, show “Stopped (2 of 3 files reviewed)” and keep the draft comments for those two files. |
| 2 | [export_draft_comments](task-scope.md) | The reviewer has selected one or more draft comments to export. | Produce one downloadable Markdown file containing the selected comments, grouped by file path. | |
