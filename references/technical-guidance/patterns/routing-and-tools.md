# Choose the next step and available tools

Use this when a node selects a handler, filters or loads tools, or reads outside content that could influence a call. Draw a fixed sequence directly. For a fixed tool set with known permissions, list the existing tool names and proceed.

## Who chooses the next step

Start with the [task boundaries](../../plans/task-scope.md) and the developer's routing rules. A single handler is enough when all requests use the same behavior. For stable, unambiguous conditions, prefer a direct rule. Introduce a classifier or model choice only when the request requires interpretation.

> “Send each support ticket to Billing or Technical Support.”

Inspect the form. If it already captures a team selection and the developer wants that choice honored, application code reads `selected_team`. If the model chooses, it reads the agreed ticket text and returns a team name. If both could choose and disagree, ask only “When the form says Billing but the text suggests Technical Support, which should decide?” Suppose the developer says to respect an explicit selection and infer the team only when it is absent.

Put the rule and executor in **Work and executor** at `route_ticket` in the [workflow](../../plans/agent-workflow.md). Under **Inputs read**, list `selected_team` and the text read on the inference path. Label each outgoing arrow with its team and connect it to that queue. When separate steps perform the check and inference, give each executable step its own row.

Check a request that could actually reach the node. If a mixed request or a missing detail leaves the next action unclear, describe that case and ask only for the missing condition, destination or response. A clearly excluded request follows [out-of-scope routing](out-of-scope-routing.md).

For score-based routing, use the agreed intervals and destinations on the arrows. Resolve an unclear cutoff, including which route gets an exact boundary value. Check the actual branch against the expected branch on [representative cases](../../plans/agent-testing.md). When tuning a threshold, use separate requests for final evaluation. Treat model-reported confidence as a score until its relationship to observed outcomes has been tested.

## Tools and runtime fields at a node

Use names from [tools and services](../../plans/tools-and-services.md). A fixed set needs only the names. If the node filters by request, identify the selection rule. If definitions load on demand, identify when loading happens. A reusable procedure that always applies can be called directly.

When external content could influence a call, apply the existing [role permissions](../../plans/role-permissions.md). Check both the choices shown to the model and the operations the executor allows. If still open, ask “Which operations may this step call, and what should the executor do if it requests another one?” Record the answer at the node. Keep parameter definitions and effects in the service entry.

For example, `summarize_ticket` may call `read_ticket`. Its executor rejects a request to close a ticket. Exercise a ticket containing a request to close it and verify that its status stays unchanged. For the earlier routing example, try a conflicting selection and text, then omit the selection and verify the intended queue.

For a Python LangGraph implementation that needs conditional edges, tool execution or runtime injection, see [routes and tool calls](../frameworks/langgraph/tools.md).
