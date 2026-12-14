# Is the remote operation finished?

Use when a call returns a handle, an intermediate state or a request for more input. Skip for a complete reply that the caller can use immediately. Transport alone cannot establish whether work survives a disconnect.

## Follow one operation to its result

Check the selected API version for a status lookup, callback or stream, terminal outcomes, handle lifetime, deadlines and cancellation guarantees. Reuse the supported path. For polling, respect documented pacing and specify an exit. Acknowledgment and completion can occur at different times. If another input or authorization is needed, identify who can supply it and how the same operation continues.

> “Start the export and show me the report later.”

Suppose the service returns a job ID and supports a status lookup. Check whether the project already retains the ID. If stopping the wait is ambiguous, ask “Should closing the page leave this export running for later pickup, or request cancellation?” If it should continue, keep the handle with the task and reopen that job. If cancellation is requested, check the terminal state before telling the user it stopped. For uncertain effects, [reconcile before repeating](workflow-retries-and-fallbacks.md).

Record the handle, completion evidence and follow-up method in the [service entry](../../plans/tools-and-services.md). Map any persisted key through [storage](../../plans/data-storage.md). Put the waiting step, callback outcome and user-visible exits in the [workflow](../../plans/agent-workflow.md). Verify that a pending response leaves the task open and a subsequent completion yields the result without creating a second job.

For applicable interfaces see [A2A task lifecycle](https://a2a-protocol.org/v1.0.1/topics/life-of-a-task/) and [long-running operations](https://google.aip.dev/151), checked 2026-12-14.
