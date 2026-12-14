# Decline a request outside the task boundary

Use this when the same entry point can receive supported and excluded requests. Skip it when only supported tasks can reach the step. A supported task missing an input follows its [input requirements](../../plans/function-contracts.md). A supported task that a person must finish follows the [handoff path](human-handoff.md).

## Decide where to branch

1. Compare a supported request and a clearly excluded one using the [task boundaries](../../plans/task-scope.md). Find where the workflow already selects a task. A structured command name may settle it. An existing free-text router can return an explicit `out_of_scope` result.
2. By default, route a clearly excluded request to a refusal before starting the task or calling its tools. End this request after the response. Use the agreed [routing rule](routing-and-tools.md) if the request still has more than one plausible interpretation.
3. Reuse the location and format the developer chose. Ask only for a missing location or format. Put both details on the refusal branch in the [workflow](../../plans/agent-workflow.md). When the project owns the screen, its [frontend plan](../../plans/frontend.md) can refer to that branch.

## Work through a review request

> “The assistant comments on proposed changes in chat. It cannot merge them.”

“Review this patch” goes to the review step. “Merge this patch” takes the excluded branch. If chat is already the destination, ask only “Should the refusal appear as an ordinary reply or as a status notice?” If the developer chooses a reply, record the branch below.

`Merge requested → Show “Merging is outside the scope of this review” as a chat reply → End this request`

Try both messages. Check that the merge request reaches neither the review handler nor a merge tool. A third request, “Review my changes” without a patch, should reach the agreed missing-input path.

If a selected Python LangGraph router must dispatch a named outcome, see [conditional routes](../frameworks/langgraph/tools.md).
