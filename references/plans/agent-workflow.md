## Purpose

Help the developer design how the agent will carry out each current task, from the user's request to the result they receive.

## Filename

`agent-workflow`

## Creation Condition

Required.

## Update Conditions

Revise affected paths and node rows when boundaries, inputs, tools, available models, effects, handoffs, runtime updates or control decisions change.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `role-permissions`, `settings-dictionary`, `runtime-data-dictionary`

## Content Requirements

Group each diagram and table under its task identifier. Record the shared model-selection principle and any shared binding once near the start, or assign models at individual nodes. Reference the relevant permission, tool, setting and runtime keys. Show node-specific exceptions in the affected cells. Reference [storage](data-storage.md) for saved progress and [memory](memory.md) for prior conversations.

## Format

### Deliverable 1 — Workflow flowchart

**Format** — A flowchart. When drawing or revising a Mermaid flowchart, follow the [diagram conventions and checks](../technical-guidance/patterns/mermaid-diagrams.md). Embed it in a fenced `mermaid` block and use each executable node's identifier as its diagram ID. Display the identifier on the node. Keep branch labels, roles and explanations in plain language.

**Content and requirements** — Show where the task starts, which steps run and how it ends. Draw fixed steps in sequence. At a branch, label the arrow to each next step with the outcome that leads there. For branches that meet again, show when the step combining their results may run. Arrows indicate execution order.

- Put agreed precedence or score ranges on the affected branches when rules can conflict with a model decision or a score selects a route. Verify thresholds in [testing](agent-testing.md).
- Where an entry point can receive an out-of-scope request, decline it by default. Record where and in what form the user sees the refusal on that branch.
- Where an action requires approval, put the approval node immediately before it and name the approver. Label the **Approved** and **Rejected** exits with their agreed next steps. Only the approved path can execute the action.
- Where a person takes over an in-scope task, label the incoming branch with the trigger and the node with the receiving person or role. On or beside the node, record what information the agent may send and what the end user sees.
- When the developer describes steps that should run in parallel, draw the branches and show which results the downstream step waits for. If several branches write the same field, record how their updates are combined. Reuse the task's agreed partial-result behavior.
- Show the route for a failed call or an unknown outcome where applicable. Follow the integration's safe retry policy and the task's partial-result requirements.
- When the developer describes a step that could wait indefinitely or repeat the same unfinished work, label its exits with the agreed conditions and next steps.
- When the developer specifies a hard task limit, show the exit branch at the node that enforces it. Use the task's [Interruption or partial completion](function-contracts.md#deliverable-1--priorities-inputs-and-outputs-for-current-tasks) entry for how to display the status and whether to keep completed results.

### Deliverable 2 — Workflow node descriptions

**Format** — A table in the same workflow plan, with one row per executable node in the flowchart. Assemble the four columns below from the developer's walkthrough and decisions already recorded in the project plans.

**Content and requirements**

- **Node name** is a short English `snake_case` identifier unique within this workflow. Use the exact identifier shown in the flowchart. Describe the step in **Work and executor**.
- **Work and executor** describes the action and who or what performs it, such as application code, a model or a person. At a branch, name who decides and what the decision is based on. For a model call, apply the shared selection principle or name the model the developer specified for this node. For a fixed set of tools, list their names from the project inventory. For a lookup, identify the service and required information. Reuse the agreed access and reuse rules. When revising an existing workflow, use this cell in each affected node's row to state what will be reused, replaced or added. Include the function name when it can be verified in the current project's code.
- **Inputs read** identifies the inputs this step actually uses, including runtime fields by key. For a model call, specify which of those inputs the model receives.
- **Result or update** describes the returned result, external effect or runtime change. For a field update, name the dictionary key, say when the change occurs and what the node writes, corrects or removes. Include expiry where it applies. For a step that could wait indefinitely or repeat unfinished work, identify the observable result or change that counts as progress.

For a model node, agree on its task, the inputs the model receives and the result the workflow needs. Write and refine the prompt text while implementing that node. If downstream code reads a structured result, implement the response schema and the code that reads its fields together.

Keep routes on the flowchart, field definitions in the runtime data dictionary and tool parameters in the tools and services plan.

If the developer gives a reason for choosing between materially different implementations, keep it with the node.

When a node filters tools by request or loads definitions on demand, record the selection condition or loading point. If outside content can influence a call, record which operations the node may invoke and how the executor handles an out-of-scope call.

For a delegated step, use the subtask's node row and any applicable tool, service or subworkflow entry to record its permitted work, inputs and returned result. Reuse agreed input and return mappings. [Tools and services](tools-and-services.md)

**Example** — The following excerpt shows the last file of a review and the successful return of draft comments. The task heading links to the scope plan.

#### [review_diff](task-scope.md)

```mermaid
flowchart LR
    draft_review_comments[draft_review_comments] -. Last file reviewed .-> show_review_comments[show_review_comments]
```

| Node name | Work and executor | Inputs read | Result or update |
| --- | --- | --- | --- |
| `draft_review_comments` | The model reviews the changed lines in the selected language. | The model receives the current file's diff and [feedback_language](settings-dictionary.md). | After reviewing the file, append any drafts to [review_comments](runtime-data-dictionary.md) and remove the file ID from [remaining_file_ids](runtime-data-dictionary.md). |
| `show_review_comments` | Application code displays the review. | `review_comments` | Show editable comments with links to the changed lines, or a brief summary if the review found no issues. |
