# Resume an approval in Python LangGraph

Use this when a selected LangGraph workflow must pause for a person and continue from the same task. Skip it for a notification or when another system owns the entire wait and continuation. Use the [approval decision](../../patterns/action-approval.md) to identify the approver and both outcomes.

## Pause and resume

1. Compile the graph with a checkpointer. Supply a stable `configurable.thread_id` for the pending task. Inspect how the application associates this thread with the task and the person who may decide. If the lifetime is unclear, ask “Should the sender still be able to approve after the application restarts?” Use durable storage when the wait crosses restarts.
2. In `approve_email`, call `interrupt({"recipient": state["recipient"], "draft": state["draft"]})`. Send this JSON-serializable proposal to the sender through the existing application. Keep the send operation out of the pause node.
3. For a Boolean decision, the application calls `graph.invoke(Command(resume=decision), config=config)` using the same thread. The decision becomes the return value of `interrupt()`. Route approval to `send_email` and rejection to `keep_draft`.

The node restarts when the graph resumes. Code before the interrupt runs again. Constructing the proposal from saved fields is safe to repeat. A mail operation before the pause could send twice.

Record the pause and branches in the [workflow](../../../plans/agent-workflow.md). Reference the saved task, write point, lifetime and thread lookup in [data storage](../../../plans/data-storage.md) when persistence is needed. Reuse an existing checkpoint backend if it meets the requirement.

For a durable wait, pause, restart the application and resume with rejection. Check that the same draft survives and that the sending tool has no calls. Run a separate approved case and check the recipient and number of sends.

Checked 2026-12-14 against [LangGraph interrupts and replay](https://docs.langchain.com/oss/python/langgraph/interrupts). Match the interrupt result format to the project's installed Python API.
