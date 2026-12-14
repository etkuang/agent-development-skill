# Runtime inputs and settings in Python LangGraph

Use this when a project has selected LangGraph and needs to connect a setting to a reader, choose a data source or define shared runtime behavior. Skip framework wiring for a value consumed entirely by application code. In an existing graph, inspect the installed version, invocation and actual reader before proposing a new convention.

## How a setting reaches its consumer

Write the component and its concrete input in **Runtime destination** in the [settings dictionary](../../../plans/settings-dictionary.md). A project-wide model choice might be read by a node or by a configurable model it invokes. Find the reader first.

| Who reads the value? | How to supply it |
| --- | --- |
| An application node or tool that needs a value fixed for a run | Declare its shape with `context_schema`, pass `context=` at invocation and read `runtime.context`. A comment-writing node might read `runtime.context["feedback_language"]` from a mapping. |
| An integration or existing node with an explicit configurable key | Supply the exact key under `config["configurable"]` to that caller. For example, set `config["configurable"]["model"]` only if the selected model component consumes that key. A node needing the invocation config can accept a `config: RunnableConfig` parameter. |
| Graph executor or checkpointer | The executor takes `config["recursion_limit"]` at the top level in graph supersteps. A checkpointer locates a thread using `config["configurable"]["thread_id"]`. Include an execution option as a setting only when someone may adjust it. |
| Code outside the graph | Use the application's own interface. For example, a review endpoint may apply `max_files_per_review` before invoking the graph. That endpoint and its argument are the destination. |

A new configurable key has no effect until a reader consumes it. Prefer explicit context for new application inputs fixed during a run. Keep an existing configurable reader when it already serves the task.

## Agree on shared principles

Use the behavior the task actually needs. Record a shared convention once above the [runtime data dictionary](../../../plans/runtime-data-dictionary.md). In each row identify the field and its source. Put changes in the [workflow node](../../../plans/agent-workflow.md) that makes them.

| What must the next step know? | Choice and consequence |
| --- | --- |
| A fixed value such as `reviewer_id` | The signed-in session supplies it through context on invocation. Confirm who supplies it only if still unclear. |
| Changing progress such as remaining files | Keep a state field and have the processing node return its update. Keep a temporary string used to build one model request local to that node. |
| Progress after pausing this task | Use the thread's checkpoint. In the Functional API with a checkpointer, the entrypoint's `previous` parameter receives the value saved by its preceding invocation on the same thread. |
| A saved preference across conversations | A configured `runtime.store` can look it up in the reviewer's namespace. Keep the recall rule in [memory](../../../plans/memory.md) and the key and location in [storage](../../../plans/data-storage.md). |
| An existing execution identifier | When available, read the node attempt from `runtime.execution_info.node_attempt`. On Agent Server, `runtime.server_info` may provide deployment or user information. Keep identifiers used solely for correlation with their [log events](../../../plans/logging.md). |

For example, `write_report` can read `formatting_findings` and `link_findings` and return a partial update of `{"report_text": rendered_markdown}`. The findings stay available in their original fields. When parallel nodes update the same field, use the agreed [merge rule](parallel.md).

For a task that needs live milestones, idle detection or orderly shutdown, use [progress and execution controls](progress.md). For values injected into a graph tool, see [tool inputs](tools.md).

## Trace one value

> “Reviewers can select the language before they start a review.”

The application already supplies the selected language. If its lifetime is unclear, ask “Should a change during a review affect the remaining comments or just the next review?” For the next review, record the destination as `draft_review_comments` reading `runtime.context["feedback_language"]`. If later comments must change in this review, specify where the workflow receives an edit and which node updates the state field. Reuse the same setting key in either design.

Run two reviews with different choices and inspect the input to the comment-writing node. If the choice is fixed at startup, the first review should finish with its original value.

Checked 2026-12-14 against the Python [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api), [runtime configuration](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes#add-runtime-configuration), [Runtime API](https://reference.langchain.com/python/langgraph/runtime/Runtime), [stores](https://docs.langchain.com/oss/python/langgraph/stores) and [Functional API memory](https://docs.langchain.com/oss/python/langgraph/functional-api#short-term-memory).
