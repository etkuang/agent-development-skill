## Purpose

Maintain one dictionary of the agent's adjustable settings, their defaults, who can change them and where the application passes each loaded value.

## Filename

`settings-dictionary`

## Creation Condition

Required.

## Update Conditions

Confirm adjustability before adding a key, including during later discussions. Add or revise the row when a setting, default, override, editor, consumer or binding changes. Replace an empty-inventory statement with the table when the first setting appears.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`

## Content Requirements

Define each adjustable value once. Check defaults and effective overrides together. Resolve conflicting values [with the developer](../discussions/data-design.md) before editing. Record the path from edit location to each consumer, including when a change takes effect. For an open binding, identify the consumer and mark the exact input pending. Per-run progress and results belong in [runtime data](runtime-data-dictionary.md).

## Format

### Deliverable 1 — Settings dictionary

**Format** — A table with one row per adjustable setting and the six columns below. If the developer confirms there are none, record that answer in one sentence.

**Content and requirements**

- **Setting key** gives the name used to refer to the setting in configuration and code.
- **Purpose** states what behavior changes and where the setting applies.
- **Type and allowed values** gives the value type and any applicable options, range or unit. Record a confirmed constraint involving another setting here, referring to that setting by key. For example, the entry for `min_connections` could read “Integer, at most `max_connections` for the same pool.”
- **Default value** gives the agreed value the agent uses until someone changes it. If a workflow has an override, record how its effective value is chosen.
- **Who can edit it and where** identifies the developer and configuration file or the end user and frontend control. Name the specific file or control if it has already been chosen.
- **Runtime destination** identifies the consumer and the exact variable, object field, configuration key or call argument through which it receives the loaded value. Fill this cell for each setting, including values used during initialization.

**Example** — The review API loads its settings from `review.yaml`. The [draft_review_comments](agent-workflow.md#review_diff) node uses a dictionary-shaped run context. Its model exposes a configurable field with the ID `output_token_number`.

| Setting key | Purpose | Type and allowed values | Default value | Who can edit it and where | Runtime destination |
| --- | --- | --- | --- | --- | --- |
| `max_files_per_review` | Limit how many files a review accepts. | Integer, at least 1 | `10` | Developer — `review.yaml` | The review API reads `review_settings.max_files_per_review` before starting the graph. |
| `feedback_language` | Select the language used for review comments. | String, `zh` or `en` | `zh` | End user — language selector in Settings | The `draft_review_comments` node reads `runtime.context["feedback_language"]`. |
| `model_output_limit` | Limit the tokens the review model may generate per call. | Positive integer within the model's output limit | `200` | Developer — `review.yaml` | The model Runnable receives `config["configurable"]["output_token_number"]`. |
