# Routes and tool calls in Python LangGraph

Use this when implementing a selected graph's conditional dispatch, model-requested tools or runtime-supplied arguments. A fixed sequence can use ordinary edges. A function the application always calls with known arguments can run directly inside its node.

## Map a decision to a route

Start with the [routing decision](../../patterns/routing-and-tools.md). Suppose `route_ticket` has already selected a team from the form or the agreed model result. A conditional edge can map the state value to a registered destination.

```python
builder.add_conditional_edges(
    "route_ticket",
    lambda state: state["team"],
    {"Billing": "queue_billing", "Technical Support": "queue_technical"},
)
```

Use this mapping when those are the two possible outcomes. If the agreed selector also returns `out_of_scope`, map it to the refusal node. Ask only about a reachable outcome that still lacks a destination. Record the selector, inputs and destinations in the [workflow](../../../plans/agent-workflow.md).

## Connect the tool executor

1. Read the [tool entry](../../../plans/tools-and-services.md). Distinguish model-supplied arguments from runtime inputs. For `read_ticket`, the model might supply `ticket_id` while the signed-in identity comes from the application's run context.
2. When the selected model supports tool binding, bind only the tools the current step should see. A graph using `ToolNode([read_ticket])` can execute its registered tool in response to a model tool call. Enforce the actual permission and argument restrictions at execution. An executor shared across steps may require narrower rules than its full registry.
3. With a compatible injected `ToolRuntime`, the tool can read `runtime.context` and `runtime.state` without asking the model for those values. For a tool returning a state change via `Command(update=...)`, include the matching `ToolMessage` with `runtime.tool_call_id` in the message history. The prebuilt `ToolNode` propagates command updates. A custom executor must apply them itself.

If the developer wants to load different tools by request, reuse the filtering rule at the model call and check permissions at dispatch. Put changes to shared fields in the writing node's **Result or update**. Define the fields once in the [runtime dictionary](../../../plans/runtime-data-dictionary.md).

Try each team and inspect the queue reached. For a read-only summary step, check that the caller identity comes from the session, that a permitted read returns the expected result and that a requested close operation cannot change the ticket.

Checked 2026-12-14 against [LangGraph routing and ToolNode](https://docs.langchain.com/oss/python/langgraph/workflows-agents), [model tool binding](https://docs.langchain.com/oss/python/langgraph/quickstart), [Runtime and ToolRuntime](https://reference.langchain.com/python/langgraph/runtime/Runtime) and [Command inside tools](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command#use-inside-tools).
