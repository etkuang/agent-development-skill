## Objective

Turn expected behavior into reproducible checks and decide what evidence is sufficient for acceptance.

## Required Context

Read current tasks, goals, examples, affected branches and outcomes. Look up existing cases and available measurements for this change.

## Discussion Procedure

Work through one case at a time, then group the resulting measurements. Reuse known answers.

- Start with the current tasks and agreed output requirements. Which tasks and outcomes should the tests cover? Where can we get representative inputs for those cases?
- For each example, use the agreed task behavior to propose the expected result. If the plans leave a choice open, what would count as a correct result for this input?
- If a particular scenario needs specific starting data or actions, which details are still missing?
- For each expected result, propose what to check and how to check it. When a judgment is still needed, who or what should make it and what distinguishes the possible scores? Ask only about criteria the existing decisions leave open.
- Use the project goals, test cases and rubrics to propose the metrics. Which cases and runs should each metric cover? If several checks matter, should the metric report each separately or count runs where they all pass together? Ask only when the distinction affects what the developer wants to measure.
- For a task the developer cares about, discuss cost and response time here. Reuse known targets. If the distinction affects implementation, clarify which task or workload to measure, where timing ends and whether cost is per attempt or per successful task. Keep a measure for diagnosis only when it serves a concrete purpose.
- Reuse any targets already agreed in `task-scope`. Which metrics determine acceptance, and what result must each reach? Ask about a minimum number of runs or required cases only if this affects the decision. Confirm any missing acceptance conditions before evaluating the results.

For subjective grading, variable runs or combined checks, see [choosing evidence](../technical-guidance/patterns/testing-decisions.md). Test routing thresholds on examples with agreed destinations. For a reproducible bug with a known outcome, check whether an existing case detects it before adding one. Use examples unchanged unless a particular scenario needs setup.

## Plan Updates

Keep cases, rubrics, metrics and acceptance together in [agent-testing](../plans/agent-testing.md). Propose specific missing evidence at its source, such as [logging](../plans/logging.md). Revisit [deployment](../plans/deployment.md) and [operations](../plans/operations.md) if their decisions depend on these measurements. Use [evaluation](../development/evaluation.md) for actual runs.

## Completion Criteria

Expected outcomes are testable. Acceptance measures have agreed evidence and pass conditions. Keep diagnostic measures separate. Record which later run can settle a measurement that requires implementation.
