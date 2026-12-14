## Objective

Identify the work this agent should do and the point where its responsibility ends.

## Required Context

Use the developer's request and any existing scope or real example. In an existing project check which roles and boundaries this change affects.

## Discussion Procedure

1. Start with one use case. “Who is trying to do what today, and what should be better with the agent?” Keep the existing process as background. Ask whether the developer has a measure, target or baseline in mind.
2. Ask once which known constraints affect the code or technology choices. Keep a supplied answer in the background paragraph.
3. Identify roles by responsibility. For each task, propose a short English action-and-object identifier, state what the role receives and ask where the agent should stop if that is unclear.
4. Clarify which tasks are current, deferred or excluded. If a developer says “review a patch”, distinguish providing comments from publishing or editing only when the boundary is open. Do not ask them to design a refusal here.

## Plan Updates

Write the use case, roles and task decisions in [task-scope](../plans/task-scope.md). When the role list changes, revisit the applicability of [role-permissions](../plans/role-permissions.md) after the callable inventory is known.

## Completion Criteria

The current task, user and stopping point are clear enough to discuss an actual input and result. If there is no current task, keep the scope decision and ask what work to advance before planning an implementation.
