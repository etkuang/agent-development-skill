## Objective

Record the known environment and recommend the least complex implementation that satisfies the task.

## Required Context

Use the task contract and existing project constraints. Inspect available manifests, installed interfaces, entry points and wrappers. A complete workflow is not required to record a confirmed platform.

## Discussion Procedure

1. Establish the client platforms, hosting targets, runtimes and constraints the developer can already confirm. “Where must this part run, and what do you already use?” Skip known details.
2. For orchestration, start with the simplest working path, including a direct model API call and ordinary code. When deciding whether a chain, a graph or an adaptive loop adds necessary behavior, read [choose an orchestration approach](../technical-guidance/patterns/framework-selection.md). Name the concrete requirement the lighter option cannot reasonably meet. Check the existing stack before proposing a new dependency.
3. If the developer cannot compare frameworks, use the task to elicit the missing requirement. For example, “After a reviewer pauses work, should reopening the app show the saved draft or continue the exact unfinished step?” Check existing persistence and explain which option meets that requirement with the least additional work. If the behavior is already settled, go straight to the recommendation.
4. If the path is still unknown, defer just that decision until the workflow reveals it. Do the same for retrieval, hosting or routing technology until the relevant component is discussed. When a specific option is proposed, use [parameter discovery](../development/implementation.md#settle-parameters-before-writing-code) and ask only about trade-offs the developer must settle.

## Plan Updates

Open [frameworks-and-runtime](../plans/frameworks-and-runtime.md) after the initial task contracts, even if empty. Add confirmed choices as they arise. Record “Direct model API via existing client” when that is the decision. Keep an adjustable setting with [settings-dictionary](../plans/settings-dictionary.md) and workflow behavior with [agent-workflow](../plans/agent-workflow.md). If the same reply confirms a project-owned control, refer it to [frontend](../plans/frontend.md).

## Completion Criteria

Known platform constraints are recorded. The next discussion can proceed without guessing a binding. Record the specific fact that will reopen a deferred selection. Recheck selection when the flow evolves.
