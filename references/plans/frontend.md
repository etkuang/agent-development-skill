## Purpose

Connect the interface the project builds to the tasks, workflow events and user-editable settings it exposes.

## Filename

`frontend`

## Creation Condition

The project builds or changes a user interface and must decide how controls, screens or messages interact with the agent.

## Update Conditions

Revise affected interactions when a control, platform, role, workflow response, task output or editable setting changes.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `role-permissions`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`, `memory`

## Content Requirements

Use product vocabulary and reference the task, setting and workflow rules. Include only project-owned interactions on selected paths. An existing host that fully supplies the interaction needs no extra UI design.

## Format

### Deliverable 1 — Interface behavior

**Format** — A table with one row per interaction that the project must implement. If the developer supplies a design, link to the relevant screen alongside the table.

**Content and requirements** — Make the connection between the interface and backend explicit. Group equivalent platform behavior and describe a platform difference only where it changes the code.

- **Screen or control** identifies the user-visible location and any applicable role or platform.
- **Trigger** identifies the user action or workflow event.
- **Project binding** names the task, setting key, event, field or operation the interface reads or sends. Include the request or response fields needed for this interaction when they are known.
- **Visible result** states the change a user sees and the next action available, referring to the agreed output requirement.

**Example**

| Screen or control | Trigger | Project binding | Visible result |
| --- | --- | --- | --- |
| Review settings, language selector | Reviewer saves a language | Write [feedback_language](settings-dictionary.md). | The selected language is shown for the next review. |
| Review progress panel | The workflow confirms the requested stop | Read the completed count, total and [review_comments](runtime-data-dictionary.md) for [review_diff](task-scope.md). | Show the [stopped status and retained comments](function-contracts.md) in the panel. |
