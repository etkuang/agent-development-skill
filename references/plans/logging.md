## Purpose

Use the agreed workflow to identify what the developer needs to look up in the project's logs after a run.

## Filename

`logging`

## Creation Condition

Required.

## Update Conditions

Revise the affected event when the question to investigate, source node, required evidence, destination or retention changes.

**Reference plans** — `task-scope`, `tools-and-services`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`

## Content Requirements

Use exact node and role identifiers. Qualify an ambiguous node with its task. Reuse [storage](data-storage.md) lookup rules and existing observations. Record additional facts at their actual source and agreed omissions before export. Keep visible responses in the workflow or interface.

## Format

### Deliverable 1 — Events to record

**Format** — A list with one entry per type of log event.

**Content and requirements** — Give the event name, the workflow node that records it, the condition at that node that triggers recording, and the fields to write. Use existing field names where they apply. Include an error event for a model response that the next step cannot use. Record which node detected the problem and the error message it reported.

**Optional action traceability** — If the developer needs to verify a specific action later, add a note under its event stating what must be checked and who needs to see the record.

**When several events must be looked up together** — Only when the developer needs to find several records together, name their shared identifier in each affected event's field list. Reuse an existing identifier if it distinguishes the required task, run or call. For example, when a review can run twice and the developer needs to match a skipped file to the completion of that particular run, both events can use the workflow's existing `run_id`.

**Examples**

- **Unusable model response** — When [draft_review_comments](agent-workflow.md#review_diff) in [review_diff](task-scope.md) cannot read a returned comment, record the node identifier and the error message, such as “Comment text is missing.”
- **File skipped** — When [select_file](agent-workflow.md) skips a file, record `review_id`, `file_id` and `skip_reason` so the developer can look up which files a review skipped and why.
- **Draft approval decided** — When a reviewer approves or rejects a draft at [approve_email](agent-workflow.md), record the draft ID, the person who made the decision and the outcome.
  - The team lead needs to check who decided on a particular draft and whether they approved or rejected it.

### Deliverable 2 — Log destinations and retention

**Format** — A list. Use one entry for all event types that share both a destination and a retention rule.

**Content and requirements** — Name the event types covered by each entry. Route runtime error events to the dedicated error log and identify its destination and retention rule. Link to the corresponding entry in `data-storage` for any destination or retention rule already agreed there. Supply only the missing destination or retention information. For retained records, give a period or deletion condition. For live output that is discarded, state that once.

**Example** — Suppose the developer uses a named error stream and the hosting platform collects standard output for routine activity.

- **Runtime errors, including unusable model responses** — Write to the `agent-errors` stream. Retain for seven days.
- **File skipped and draft approval decided** — Write to the backend's standard output. The hosting platform keeps these records in the service's activity log for seven days.
