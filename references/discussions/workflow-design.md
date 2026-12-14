## Objective

Turn a described task into an executable path with responsibilities for each step.

## Required Context

Use the task boundary, result, calls, permissions, data keys and shared defaults. For changes inspect the affected code first.

## Discussion Procedure

Open with “Walk me through one current task. When a request arrives, what do you want to happen, step by step, until the user gets the result?” If the developer has already described the path, sketch it from their account and continue at the first open decision.

- Draw fixed steps in the order the developer describes. At a branch, ask whether application code applies a rule or a model selects the next step only if the developer has left that choice unclear and the answer would change the implementation.
- Early in workflow planning, use any model-selection preference the developer has already given. If a model is involved and the preference is open, ask once whether the developer wants a shared selection principle or prefers to specify the model for each node. Write the shared principle once near the beginning of the workflow plan and apply it to model calls. For individual assignments, record the developer's choice at each relevant node as it is discussed. Check quality, cost and response-time targets in [testing](testing.md).
- When discussing what will run this workflow, consult its entry in `frameworks-and-runtime`. If the choice is open or the route needs new capabilities, use [framework selection](../technical-guidance/patterns/framework-selection.md). Record their choice in that shared plan as soon as they confirm it. [Frameworks and runtime guide](../plans/frameworks-and-runtime.md)
- Apply the shared runtime principles from the [runtime data dictionary](../plans/runtime-data-dictionary.md) as the developer describes each node. If a particular node needs different behavior and the walkthrough leaves an implementation choice open, ask about that node. For example, if the workflow normally reports progress when a phase finishes, what progress should a long import show before it finishes?
- For a lookup, name the service and the information the step requires. Check the agreed coverage and freshness against the service entry. Apply its result reuse decision and the role's permitted operations and parameters. If a delegated task could either change a record or return a suggestion and this is unresolved, clarify who performs the change.
- Derive the [node responsibilities](../technical-guidance/patterns/workflow-node-responsibilities.md) when ownership or reuse is unclear. For Python LangGraph check [runtime access](../technical-guidance/frameworks/langgraph/runtime.md) or [progress](../technical-guidance/frameworks/langgraph/progress.md) only for an applicable interface. Check [parameters](../development/implementation.md#settle-parameters-before-writing-code) at actual model calls.

Open the relevant guidance as a step arises. Explain its consequence at this step and reuse confirmed decisions. For “someone should look at it”, clarify whether they authorize an action or continue the work.

| Evidence at this step | Read | Skip for |
| --- | --- | --- |
| Choosing a branch, resolving rule or score priority or selecting tools dynamically | [Routing and tools](../technical-guidance/patterns/routing-and-tools.md) | Fixed sequence or fixed list |
| Request outside the agreed boundary | [Refusal](../technical-guidance/patterns/out-of-scope-routing.md) | Missing input for supported work |
| Permission before the agent acts | [Approval](../technical-guidance/patterns/action-approval.md) | Notification alone |
| A person continues the work | [Handoff](../technical-guidance/patterns/human-handoff.md) | Permission alone |
| Concurrent steps or a join | [Parallel branches](../technical-guidance/patterns/parallel-branches-and-joins.md) | Serial steps |
| Waiting or repeating without progress | [Stopping rules](../technical-guidance/patterns/stalled-or-repeating-work.md) | One bounded step |

When drawing or revising a Mermaid flowchart, use [diagram guidance](../technical-guidance/patterns/mermaid-diagrams.md). After drawing the flow, check calls again. For [failure or an unknown outcome](../technical-guidance/patterns/workflow-retries-and-fallbacks.md), reuse the repeat policy. When a failure, an unknown outcome or a developer-specified hard limit leaves the next step unclear, point to the affected node and ask the developer to choose. Carry score thresholds into testing.

## Plan Updates

Keep the diagram, model principle and node rows in [agent-workflow](../plans/agent-workflow.md). Link [tools-and-services](../plans/tools-and-services.md) and [role-permissions](../plans/role-permissions.md). Refer new choices to [frameworks-and-runtime](../plans/frameworks-and-runtime.md) or [data design](data-design.md).

## Completion Criteria

Trace each selected path, data change and visible stopping point. Resolve uncertainty about control and effects. Pass concrete persistence, interface and testing needs to the corresponding discussion.
