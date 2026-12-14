# Detect stalled or repeating work

Use this when a step could wait indefinitely or repeat the same unfinished work. An intentional wait for [approval](action-approval.md), a person or an external result follows the agreed waiting rule. Skip loop controls on a fixed sequence that already ends.

## Find the decision at the node

Start with what one pass should accomplish. Look for an observable change such as completing an item, advancing a cursor or receiving a new result. Identify the normal exit. A model-directed loop also needs a way to recognize when another action would repeat unchanged work.

For a long operation, use a milestone the integration actually emits. If it reports only completion, a deadline can trigger a status check. If the result remains unknown, use the [recovery decision](workflow-retries-and-fallbacks.md). An elapsed timer alone cannot tell whether an external write succeeded.

Record the change that counts as progress in **Result or update** in the [workflow](../../plans/agent-workflow.md). Put exit conditions and destinations on its flowchart. Reuse the [task's partial completion rule](../../plans/function-contracts.md). When the developer has set a hard time, cost or step limit, show the exit where the application enforces it. For a shared adjustable limit reference its [setting key](../../plans/settings-dictionary.md). Ask only about missing thresholds or destinations that would change the implementation.

## Work through a file review

> “Each pass reviews one file. Keep completed reviews and intervene after one pass that makes no progress.”

When a review completes, `review_file` removes that ID from `remaining_file_ids`, even if the file has no issues. An empty list ends the review. Finishing a pass without reviewing the file leaves the same work pending.

The threshold and retention decision are clear. Ask “Where should the workflow go if this pass finishes without reviewing the file?” Suppose the developer chooses to pause.

```mermaid
flowchart TD
    review_file --> check_progress{"check_progress<br/>Outcome of this pass"}
    check_progress -. All files reviewed .-> return_review
    check_progress -. File reviewed and more remain .-> review_file
    check_progress -. No file reviewed .-> pause_review["pause_review<br/>Keep completed reviews"]
```

Try a clean file and a pass that leaves the same file untouched. The first should advance. The second should pause with prior reviews intact. Check any agreed hard limit separately.

For a Python LangGraph loop, idle timer or progress message, see [progress and execution controls](../frameworks/langgraph/progress.md).
