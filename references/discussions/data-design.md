## Objective

Identify editable defaults, runtime values and their consumers before designing individual steps.

## Required Context

Use current inputs, outputs and tool contracts. Inspect configuration readers and known framework bindings. Initial principles need no complete node diagram.

## Discussion Procedure

Start with editable values. Confirm even an empty set once. Whenever another discussion reveals a new value, check whether it is already defined. Establish that the developer wants it adjustable before adding a new setting. Skip questions already answered.

- Which settings should developers be able to change in a configuration file? Which should end users be able to edit in the frontend?
- For each setting, what behavior does it control, which values are valid and what value should apply until someone changes it?
- Where should a change take effect? For example, is it a shared project default or specific to a workflow or service? Identify which component uses the loaded value and when it needs it. If a workflow can override a shared default, clarify which value that workflow should use.

Trace the effective value to the service constructor or component property for local options, a run input for a value fixed during execution and a documented option for a value applied by the framework itself. For a Python LangGraph binding consult [runtime](../technical-guidance/frameworks/langgraph/runtime.md). Defer an unknown binding until selection. Check defaults and effective overrides together against real constraints. If values conflict, show the keys, their effective values and the violated constraint. Ask which should change and wait for that decision before editing the entries.

Then walk one task, reusing known setting keys as initial sources.

- What data does the agent need or produce while carrying out the current tasks? Include temporary values and, for tasks that can pause, any values needed to resume the same task.
- Use one of those tasks to discuss shared principles. Which values stay fixed for a run, which changes must later steps see, and which values are used only within a step? If the project uses a runtime feature such as reporting progress, ask what behavior the developer wants across the workflow. Reuse answers already given.
- For each field, what does it mean, what values can it hold and how does it get its first value?

For a LangGraph progress requirement check [progress delivery](../technical-guidance/frameworks/langgraph/progress.md). Leave node exceptions and update rules for workflow design.

## Plan Updates

Maintain [settings-dictionary](../plans/settings-dictionary.md) and [runtime-data-dictionary](../plans/runtime-data-dictionary.md). Refer to their keys from [agent-workflow](../plans/agent-workflow.md). Route a user control to [frontend](../plans/frontend.md) if the project builds it. Reopen deferred bindings when [frameworks-and-runtime](../plans/frameworks-and-runtime.md) changes.

## Completion Criteria

The walkthrough can use stable keys and sources. Later nodes can reveal new fields. Decide persistence after identifying actual writes and later reads.
