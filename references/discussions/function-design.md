## Objective

Set priority and the user-visible contract for each current task.

## Required Context

Read the current task rows and any supplied example of an input or desired result. If priority is already specified, start with the highest-priority open example.

## Discussion Procedure

1. Ask which current task to implement first. Use the developer's priorities to order the remaining current tasks.
2. Walk one input to a visible result or state change. Clarify required formats and preconditions. Propose the concrete result using the task boundary.
3. If users must see evidence, ask how the source and location should appear. If execution can stop early or finish with a partial result, clarify the status and which completed results remain available. Skip both topics when irrelevant.
4. If the developer gives a measurable acceptance goal, keep it for the testing discussion. Avoid designing a score while the result itself is still unclear.

## Plan Updates

Use [function-contracts](../plans/function-contracts.md). Refer to task identifiers in [task-scope](../plans/task-scope.md). Keep goals there and link concrete acceptance conditions from [testing](../plans/agent-testing.md) when decided.

## Completion Criteria

The next task has a usable input and observable outcome. On a first pass, establish the known contracts for current tasks, then open the shared platform plan. A later change can go directly to the affected capability or step.
