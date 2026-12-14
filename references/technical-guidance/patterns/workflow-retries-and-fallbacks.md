# Retry a call or choose a recovery path

Use this when a real failure or an unknown result changes what the workflow should do. If the existing service entry and workflow already cover that outcome, reuse them. For work that keeps running without progress, see [stalled work](stalled-or-repeating-work.md).

## Determine whether the call can be repeated

After the tools and services walkthrough, inspect the actual operation, its effects and the service's documented guarantees. Record agreed repeatability and any relevant limits in the [integration entry](../../plans/tools-and-services.md). Check the client's automatic retries as well as attempts made by the application.

Once the workflow is drawn, trace each relevant outcome at the node making the call. Ask only when the destination remains unclear. Name that node and explain the consequence of the choice.

| Observed outcome | Decision at this node |
| --- | --- |
| Temporary failure on a safely repeatable operation | Apply the agreed retry condition, attempt limit and any deadline. Identify the next step after the last attempt. |
| Rejected input or missing information | Determine whether the program, model or user can correct it before another attempt. Repeating an unchanged rejected request usually cannot resolve it. |
| Write timed out with no confirmation | The change may already exist. Look up the original operation when supported. Replay only with a documented guarantee that prevents duplication, observing its key, payload and time limits. If uncertainty remains, take the agreed unconfirmed path. |
| Preferred service unavailable | Use a fallback only if it can perform the required operation within the same permissions. Otherwise follow the agreed stop, defer or [handoff](human-handoff.md) branch. |

Put the recovery path on the [workflow flowchart](../../plans/agent-workflow.md) and its effect at the node. Use existing [output requirements](../../plans/function-contracts.md) for showing and keeping completed work.

## Work through ticket creation

> “Create a support ticket, then show its number.”

A timeout at `create_ticket` may leave the agent without a number even though a ticket exists. Suppose the selected service accepts a repeat of the same body with the original operation key within its documented window, and the developer chose one retry. Preserve that key before the first call. Reuse it within the window. If the service offers only a status lookup, check the original request instead.

If the flow ends at the retry, ask “If the ticket number still hasn't arrived, which step should handle the unconfirmed request?” With manual verification, draw `create_ticket → result still unknown → verify_ticket`. Show “Awaiting verification” and display a number only when confirmed.

Test with a service substitute that creates the ticket and loses the first response. Check the key and request body across permitted attempts and verify one ticket. Withhold confirmation throughout a second case and check that the chosen unconfirmed branch runs.

For Python LangGraph, consult [node retries](../frameworks/langgraph/retries.md) when implementing the attempt count and recovery path.
