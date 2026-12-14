## Purpose

Describe the data the agent uses or produces, where it comes from and how the workflow should use it by default.

## Filename

`runtime-data-dictionary`

## Creation Condition

Required.

## Update Conditions

Revisit on a new input, result, consumer, recovery need, type change or runtime capability. Recheck sources after choosing a framework.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `settings-dictionary`

## Content Requirements

Define each key once, including same-task recovery values. Reference a setting key if it supplies the initial value. State the common runtime principles before the table, in project terms if the framework is undecided. Nodes own update rules and exceptions. Use [memory](memory.md) for recall across conversations and [storage](data-storage.md) for persistence.

## Format

### Deliverable 1 — Runtime data dictionary

**Format** — A table with one row per runtime field. When the developer agrees on shared principles, write them in a short paragraph immediately above the table.

**Content and requirements**

- **Field key** gives the name used for the field in the workflow and code.
- **Meaning and use** describes the value and what the task uses it for. Identify its scope if it matters, such as the current review or conversation. Indicate here if a paused task needs the value to resume.
- **Type and allowed values** gives the type or structure and any applicable options, range or unit. For a collection, describe its entries.
- **Initial value or source** identifies the starting value or its source, such as a task input, a tool result or a setting. When the framework supplies a value the project uses, name the source here. Indicate if the field starts unset.

**Example** — The signed-in reviewer stays fixed for a review. All review steps use the current list of remaining files.

| Field key | Meaning and use | Type and allowed values | Initial value or source |
| --- | --- | --- | --- |
| `reviewer_id` | Identifies the reviewer for this run. | String | The signed-in session supplies the ID when the review starts. |
| `remaining_file_ids` | Files still to review in this task, including on resume. | Ordered list of file IDs (strings) | File IDs selected in the review request. |
| `review_comments` | Comments the reviewer can read or revise during this task. | List of records with `comment_id`, `file_id` and `text` (strings) | Empty list at the start of the task. |
