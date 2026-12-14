## Purpose

Task scope describes the use case, user roles and task boundaries, and records which tasks are current, deferred or excluded.

## Filename

`task-scope`

## Creation Condition

Required.

## Update Conditions

Revisit the use case, constraint, role or affected task row when goals, responsibility, scope or priority of inclusion change.

**Reference plans** — None.

## Content Requirements

State the goal and boundaries once. Use the same identifiers for later contracts and keep implementation priority in [function-contracts](function-contracts.md).

## Format

### Deliverable 1 — Use case description

**Format** — One paragraph of plain text.

**Content and requirements** — Describe the situation that creates the need for the agent and the goal users want to achieve. When the developer describes an existing workflow, include the details that help explain the background in the same paragraph. Include any metric or target value the developer gives for the goal, along with the baseline if known. If the developer answers the question about project constraints, record their answer in this paragraph.

**Example** — A reviewer spends an average of 20 minutes drafting feedback for each patch. The goal is to cut that average to 10 minutes by providing editable draft comments tied to the changed lines.

### Deliverable 2 — User roles

**Format** — A bulleted list with one entry per user role.

**Content and requirements** — Identify each role by its responsibility in the use case and state what it needs the agent to help it do.

**Example**

- **Code reviewer** examines proposed changes and uses the agent to identify potential issues in a supplied diff.

### Deliverable 3 — Task definitions and boundaries

**Format** — A table with one row per task.

**Content and requirements** — Use the same naming rule for current, deferred and excluded tasks. Describe its function for the user role and the limit of the agent's responsibility. Include the tasks chosen for this iteration and any tasks the developer has deferred or explicitly excluded.

**Table fields**

- **Task name** is an English `snake_case` identifier that names the action and its object. Keep it unique within the project and reuse it in later plans.
- **Task function** describes what the task enables the user to do in the use case.
- **User role** identifies the role the task serves.
- **Task boundary** states where the agent's responsibility ends. For an excluded task, identify the action that stays outside its responsibility.
- **Scope decision** is `Current` for work selected for this iteration, `Deferred` for work put off for later consideration, or `Excluded` for work the developer has expressly ruled out.

**Example**

| Task name | Task function | User role | Task boundary | Scope decision |
| --- | --- | --- | --- | --- |
| `review_diff` | Help the reviewer identify issues in proposed changes. | Code reviewer | Review covers changed lines and ends when the reviewer receives the draft feedback. | Current |
| `export_draft_comments` | Let the reviewer save selected feedback for sharing. | Code reviewer | Export ends when the reviewer receives the file. | Current |
| `publish_review_comments` | Share selected feedback with the pull request author. | Code reviewer | Publishing covers only the comments the reviewer selects. | Deferred |
| `apply_suggested_fixes` | Edit the source code to address review findings. | Code reviewer | Source edits stay with the reviewer. | Excluded |
