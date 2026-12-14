# Progress and execution controls in Python LangGraph

Use this when a selected graph needs loop termination, progress messages, an idle timeout or an orderly shutdown. Select only the controls the task needs. A wait for a person's decision follows [resumable approval](approval.md).

## Choose the signal for the job

| Requirement | Implementation |
| --- | --- |
| Stop when the task is done | Use a conditional edge to the next action or `END` based on the agreed state change. A review might finish when `remaining_file_ids` is empty and pause when a pass made no progress. |
| Bound graph execution | Supply top-level `config["recursion_limit"]` to limit graph supersteps. One pass can span several steps, and parallel nodes can share a step. Track a task-specific limit in the workflow when it measures something else, such as files, money or calls. |
| Show live progress | Call `runtime.stream_writer` with an agreed event and consume the graph's `custom` stream mode in the application. Save any progress needed after a restart separately. |
| Detect an idle operation | For async nodes in LangGraph 1.2+, use a `TimeoutPolicy` with `idle_timeout`. Set `refresh_on="heartbeat"` and call `runtime.heartbeat()` after each real milestone when other activity should not refresh the timer. A separate `run_timeout` can cap an entire attempt. |
| Finish current work on shutdown | Where supported, pass a `RunControl` via `control=`, request a drain and check `runtime.drain_requested` if a long node should finish a smaller unit first. Draining normally takes effect between supersteps. It cannot cancel a running external operation. |

Inspect the selected version and the actual progress signals before recommending a timer. A timeout may leave an external result unknown. Use the [agreed recovery path](../../patterns/workflow-retries-and-fallbacks.md).

## Work through a long import

> “Show progress when each phase finishes, but importing a large document needs more frequent updates.”

Use the shared rule above the [runtime data dictionary](../../../plans/runtime-data-dictionary.md). If the importer confirms pages as they complete and the user-facing milestone is open, ask “What should the reviewer see during the import?” For a page count, put “emit the number of pages imported after each page completes” in the import node's **Result or update** cell in the [workflow](../../../plans/agent-workflow.md). The node can emit `runtime.stream_writer({"pages_imported": count})`. Other nodes follow the shared rule.

If completed pages also define progress for an agreed idle timeout, refresh the heartbeat there. Check that pages advance the display. Withhold page completions while other messages continue and verify that a heartbeat-only timer still expires. Skip the timer check when only display updates were requested.

Checked 2026-12-14 against [loop control](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow#create-and-control-loops), [recursion limit](https://docs.langchain.com/oss/python/langgraph/graph-api#recursion-limit), [streaming](https://docs.langchain.com/oss/python/langgraph/streaming), [timeouts and drain](https://docs.langchain.com/oss/python/langgraph/fault-tolerance) and [Runtime](https://reference.langchain.com/python/langgraph/runtime/Runtime).
