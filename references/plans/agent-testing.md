## Purpose

Plan test cases, scoring rubrics, metrics and acceptance criteria together for the current agent.

## Filename

`agent-testing`

## Creation Condition

Required.

## Update Conditions

Update the affected cases, scoring, workload or thresholds when behavior, goals, evidence or available examples change. Check existing coverage before adding a regression case.

**Reference plans** — `task-scope`, `function-contracts`, `tools-and-services`, `role-permissions`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`, `logging`, `memory`, `frontend`

## Content Requirements

Keep all four deliverables together. Reference current task identifiers, outputs and partial completion rules. Use unchanged inputs where possible. Include component checks only for an identified need. Verify saved data at the point of use and compare score-based routes against intended branches. Link the relevant log events. Keep [observed results](../development/evaluation.md) with the run.

## Format

### Deliverable 1 — Test cases

**Format** — A table with one row per test case and the five columns below, in order.

**Content and requirements** — Give the developer enough information to repeat the scenario and check its observable result. Use a link for a long input. Keep the scoring rule in the rubric.

**Table fields**

- **Case name** identifies the scenario so that a scoring rule can refer to it.
- **Task** links the exact current task identifier to its definition. Include a node or component when that is the specific subject of the test.
- **Input and source** gives the example input or a link to it and identifies where it came from.
- **Setup and actions** records any preparation or actions needed beyond running the task with that input. Leave it blank when the input is sufficient.
- **Expected result** describes what the user can see or what the system should have changed for this example. Include any required or prohibited effect that matters to the case.

**Example** — The [task output requirements](function-contracts.md#deliverable-1--priorities-inputs-and-outputs-for-current-tasks) specify what the reviewer sees after stopping a review.

| Case name | Task | Input and source | Setup and actions | Expected result |
| --- | --- | --- | --- | --- |
| `stop_after_two_files` | [review_diff](task-scope.md#deliverable-3--task-definitions-and-boundaries) | A three-file diff supplied by the developer. | Stop after the second file finishes and before the third starts. | Show “Stopped (2 of 3 files reviewed)” and keep the draft comments for the first two files. |

### Deliverable 2 — Scoring rubrics

**Format** — A table with one row per independently scored criterion and the four columns below, in order. A single case can have several rows.

**Content and requirements** — Derive the criteria from the expected result of each case. Prefer a programmatic check when the result can be verified directly. When a person or model needs to judge quality, describe what each score means in terms the reviewer can observe. Keep each score tied to one run. Define how to combine scores across runs under **Metrics**.

**Table fields**

- **Case name** reuses the exact name from the test case table. If the same rule applies to several cases, list their names together.
- **Criterion** names the aspect of the result being judged.
- **Evaluation method** identifies who or what checks the result (a program, a model or a person) and which evidence they use.
- **Scoring rule** states the conditions for passing or failing. For a graded criterion, give the conditions for each score instead.

**Example** — In this run of `stop_after_two_files`, each of the two completed files has a draft comment before the reviewer stops the review.

| Case name | Criterion | Evaluation method | Scoring rule |
| --- | --- | --- | --- |
| `stop_after_two_files` | Stopped status and progress | An automated UI test reads the status shown to the reviewer. | Pass if the status reads “Stopped (2 of 3 files reviewed)”. Otherwise fail. |
| `stop_after_two_files` | Retention of completed drafts | The test records each draft's file and text before stopping and compares them with the drafts the reviewer can open afterward. | Pass if every recorded draft remains available under the same file with unchanged text. Otherwise fail. |

### Deliverable 3 — Metrics

**Format** — A table with one row per metric and the four columns below, in order.

**Content and requirements** — Start with the measures the developer cares about in `task-scope`. Reuse the case names and rubric criteria for scored results. For direct measurements such as response time or cost, identify the relevant observations and where measurement starts and ends. Keep the targets for accepting the result under **Acceptance criteria**.

**Table fields**

- **Metric name** identifies what the value measures. Reuse this name in the acceptance criteria.
- **Scope** names the cases or tasks and specifies which runs count.
- **Data source** names the rubric criteria or direct measurements used in the calculation, such as elapsed time, token usage or cost.
- **Calculation and unit** gives the formula and unit. For a rate, specify the numerator and denominator. For a metric that combines several checks, state how their results count within a run.

**Cost and response time** — For a task-level measure, trace the whole path through the chosen model, tool and service calls. Account for billed retries, failed attempts and chargeable tools in the agreed scope. Identify the usage source, applicable price version or date and currency. Keep estimates distinct from billed amounts. For a cost per successful task, divide total in-scope spend by successful completions and report a missing rate if none completed. For elapsed time, use actual start and end events. A user waiting for the first visible text and a user waiting to download a finished file may need different endpoints. Specify the statistic to report and whether waiting for a person counts.

**Example** — The developer wants to know how often an interrupted review both shows the correct progress and preserves the completed drafts.

| Metric name | Scope | Data source | Calculation and unit |
| --- | --- | --- | --- |
| `interruption_pass_rate` | All runs of `stop_after_two_files` with drafts for both files before the stop. | The two rubric results for the same run, **Stopped status and progress** and **Retention of completed drafts**. | Runs passing both checks divided by all runs in scope, expressed as a percentage. |

In ten such runs, suppose the status check fails only on run 3 and the draft check fails only on run 7. Each check passes nine times. Both pass together on eight runs, so `interruption_pass_rate` is 80%.

### Deliverable 4 — Acceptance criteria

**Format** — A table with one row per metric used to decide acceptance and the three columns below, in order.

**Content and requirements** — Reuse the metric names and agreed targets. Leave metrics used only for diagnosis in the metrics table. If several conditions apply, record how to combine them only where this would be unclear. Distinguish a failed condition from missing evidence. An observed outcome the developer explicitly disallows is decisive even if other scores are high.

**Table fields**

- **Metric name** uses the exact name from the metrics table. The scope and calculation stay in that table.
- **Minimum test requirements** records the number of runs or the specific cases the developer requires before judging the result. Leave this blank if the metric's scope already suffices.
- **Pass condition** states the comparison and target with its unit. For a comparison with an earlier version, name the agreed baseline and allowed change. Include an outcome that rules out acceptance regardless of the aggregate score only when the developer specifies one.

**Example** — Suppose the developer sets the following requirements before testing. The values illustrate this case only.

| Metric name | Minimum test requirements | Pass condition |
| --- | --- | --- |
| `interruption_pass_rate` | At least 10 runs within the metric's scope. | At least 90%. |

The ten runs above meet the minimum count. Eight passes out of ten give 80%, so this result falls short of the target. Eight passes out of eight would still leave two runs to complete.
