## Purpose

Use the agreed workflow to decide which data the current project will keep, when to write it, how long to retain it and where to find it again.

## Filename

`data-storage`

## Creation Condition

A task requires the project to keep data for later use, for example to resume after an interruption, reopen a saved result or reuse a retrieval result.

## Update Conditions

Revisit on new reads, writes, interruption points, summaries, reuse decisions, retention limits or database settings.

**Reference plans** — `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`

## Content Requirements

Trace every saved item to its later use by field key or output name. This plan owns the storage method and database selection. For recovery, identify the saved fields, checkpoint boundary and lookup key. Use existing persistence where suitable. Reference the reuse rule at its lookup and [memory](memory.md) for history compression. Leave continuation to the workflow.

## Format

### Deliverable 1 — Data to save

**Format** — A table with exactly the four columns below, in the order shown. Use one row per item the developer confirms needs to be saved.

**Content and requirements**

- **Data to save** identifies the runtime field or named output. Use its existing name from the dictionary or workflow.
- **Later use** states who or what needs to read the saved data and for which task.
- **When to write** names the workflow event by which the value must be saved, such as entering an agreed pause.
- **How long to keep it** gives the agreed retention period or the event that ends it. Use the developer's decision for the current project.

**Example** — Suppose the developer wants a reviewer to continue a deliberately paused review on a later visit and agrees to clear its saved progress once the review is complete.

| Data to save | Later use | When to write | How long to keep it |
| --- | --- | --- | --- |
| `remaining_file_ids` | The reviewer can resume the same review at the next file on the list. | Save the current list when the workflow enters the paused state. | Delete the saved list when the review is complete. |

### Deliverable 2 — Storage locations and lookup

**Format** — A table with exactly the three columns below, in the order shown. Saved items may share a row when they use both the same storage location and the same lookup rule.

**Content and requirements**

- **Saved items** names the entries from the data-to-save table that use this location.
- **Storage method and location** gives the selected storage technology or file format and its destination. For a database, identify the database and table or collection. Record the confirmed initialization parameters, values and when to apply them once for that database. For files, give the directory and filename or naming pattern. For adjustable locations or parameter values, use their [setting keys](settings-dictionary.md#deliverable-1--settings-dictionary), such as `reviews_db_path`.
- **How to locate the data** explains how to address a write and find the required record, file or group of records on a later read. Use the lookup key, filename convention or fixed path that fits the selected method.

**Example** — A new local database with the project's confirmed initialization policy.

| Saved items | Storage method and location | How to locate the data |
| --- | --- | --- |
| `remaining_file_ids` | SQLite, table `review_progress` in `reviews.sqlite3` in the application's data directory. On creation, apply `PRAGMA auto_vacuum = FULL` before creating the first table. | On pause or resume, use the current `review_id` to locate that review's row. |
