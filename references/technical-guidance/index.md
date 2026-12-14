# Technical guidance by decision

Use this page to browse the skill or locate one known subject. During planning, follow the matching link in the current [discussion](../planning-discussion-order.md). Read an implementation only when the selected stack matters.

## Choosing an approach

- [Choose the lightest implementation that fits](patterns/framework-selection.md)

## Organizing project code

- [Choose file locations, names and dependency boundaries](patterns/code-organization.md)

## Connecting a capability

- [How long should a tool keep a resource open?](patterns/tool-lifecycle.md)
- [Is the remote operation finished?](patterns/asynchronous-results.md)
- [When can a lookup reuse an earlier result?](patterns/retrieval-reuse.md)

## Drawing a workflow, component or dependency diagram

- [Mermaid notation and readability](patterns/mermaid-diagrams.md)

## Designing a step

- [Clarify the work at one node](patterns/workflow-node-responsibilities.md)
- [Choose the next step and available tools](patterns/routing-and-tools.md)
- [Decline a request outside the task boundary](patterns/out-of-scope-routing.md)
- [Approval before an action](patterns/action-approval.md)
- [Transfer an in-scope task to a person](patterns/human-handoff.md)
- [Parallel branches and joins](patterns/parallel-branches-and-joins.md)
- [Retry a call or choose a recovery path](patterns/workflow-retries-and-fallbacks.md)
- [Detect stalled or repeating work](patterns/stalled-or-repeating-work.md)

## Keeping data

- [What should survive?](patterns/memory-and-resume.md)
- [Which database settings should apply at initialization?](patterns/database-initialization.md)

## Evaluating and operating

- [What counts as one success?](patterns/testing-decisions.md)
- [When should a service change course?](patterns/service-recovery.md)

## Python LangGraph

- [Runtime inputs and settings in Python LangGraph](frameworks/langgraph/runtime.md)
- [Progress and execution controls in Python LangGraph](frameworks/langgraph/progress.md)
- [Routes and tool calls in Python LangGraph](frameworks/langgraph/tools.md)
- [Resume an approval in Python LangGraph](frameworks/langgraph/approval.md)
- [Join parallel checks in Python LangGraph](frameworks/langgraph/parallel.md)
- [Retry a node in Python LangGraph](frameworks/langgraph/retries.md)

## Python LangChain

- [Checkpoints for a Python LangChain agent](frameworks/langchain/agents.md)
