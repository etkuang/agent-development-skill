# Join parallel checks in Python LangGraph

Use this when a selected LangGraph workflow needs to start independent branches or merge simultaneous state updates. A single sequence needs ordinary edges. First resolve [which results are needed](../../patterns/parallel-branches-and-joins.md) on each route.

## When both branches run

Suppose the document report needs both checks and all four nodes are already registered on a `StateGraph` builder.

```python
builder.add_edge("read_document", "check_formatting")
builder.add_edge("read_document", "check_links")
builder.add_edge(["check_formatting", "check_links"], "write_report")
```

Both checks can start from the same input. The last edge waits for every named source. If one check is skipped, that edge alone cannot start the report. When the requirement is unclear, ask only whether the remaining findings should produce a report.

For an approved formatting-only path, one option is to keep both nodes scheduled and let the link node return a distinct skipped status without calling its tool. If the graph really bypasses the link node, use a separate route with its own completion condition. Keep the two routes distinct so the combined report cannot start from the formatting result alone.

## Choose a state update

Separate keys such as `formatting_findings` and `link_findings` let the report node combine them in the desired order. When both nodes update the same state key in one superstep, define a reducer for that key implementing the agreed merge. For example, list concatenation can collect independent findings. If the report must show formatting first, keep the source with each finding and order them when rendering.

Record the wait condition on the [workflow flowchart](../../../plans/agent-workflow.md) and the merge behavior in the node descriptions. Verify that swapping completion order still yields one complete report. If a branch can be skipped, exercise that route too.

Checked 2026-12-14 against the [StateGraph edge API](https://reference.langchain.com/python/langgraph/graph/state/StateGraph/add_edge) and [Python Graph API parallel branches](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow).
