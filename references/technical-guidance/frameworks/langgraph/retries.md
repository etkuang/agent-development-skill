# Retry a node in Python LangGraph

Use this when a selected graph needs to retry a failed node or continue after its attempts are exhausted. First check [whether the operation is safe to repeat](../../patterns/workflow-retries-and-fallbacks.md). An unknown write without a duplicate-prevention guarantee needs a result check or the agreed unconfirmed path. A normal result carrying a status can be routed with a conditional edge.

## Translate the attempt limit

Inspect the exceptions raised by the actual client, any retries it already performs and the total deadline. A `RetryPolicy` supplied as `retry_policy=` to `add_node` selects exceptions through `retry_on`. Its `max_attempts` includes the first attempt. If the developer has agreed to one retry, two node attempts suffice only when each attempt makes one request.

For example, suppose `lookup_ticket` performs one read per invocation and exposes the built-in `TimeoutError` for a transient timeout. With one retry agreed, the node registration can use the following policy.

```python
from langgraph.types import RetryPolicy

builder.add_node(
    "lookup_ticket",
    lookup_ticket,
    retry_policy=RetryPolicy(max_attempts=2, retry_on=TimeoutError),
)
```

A retry restarts the entire node. A failed attempt's graph updates are discarded, but a remote system can already have committed a write. If `create_ticket` supports safe replay with an operation key, create and save the key in a preceding step and read it on each attempt. Verify that the request body and key stay within the service's replay conditions.

## Connect the remaining path

For Python LangGraph 1.2 or later, a node's `error_handler` can direct recovery after the retry policy stops retrying. Use the project's existing error handling when it already supplies the agreed next step. If still unresolved, ask “Where should this request go if the last attempt times out?” Put the destination on the [workflow](../../../plans/agent-workflow.md) and keep the call guarantee in [tools and services](../../../plans/tools-and-services.md).

Make a test double time out twice. Verify the actual number of external calls and that the agreed recovery step handles the result. For a write, also simulate success with a lost response and check that the original operation is reconciled.

Checked 2026-12-14 against [LangGraph fault tolerance, retry policies and external effects](https://docs.langchain.com/oss/python/langgraph/fault-tolerance).
