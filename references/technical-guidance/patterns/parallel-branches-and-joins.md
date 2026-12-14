# Parallel branches and joins

Use this when steps should run concurrently or a later step needs results from several paths. If each step needs the preceding result and there is no independent work, draw that sequence directly.

## Trace the dependencies

1. Check what each step reads. Show required ordering with arrows. Steps reading the same input and producing separate results can run together if they can also use the needed resources concurrently. Check the [service entries](../../plans/tools-and-services.md) for any sharing restrictions.
2. Identify the step combining results. Reuse the developer's decision about which branches it waits for. If a branch can be skipped or produce no usable result, first consult [partial completion](../../plans/function-contracts.md). Clarify only a missing rule that changes whether the next step runs or what it uses.
3. Trace writes by [runtime field](../../plans/runtime-data-dictionary.md). Separate outputs can be combined by the consuming node. For a shared field, reuse the merge rule or ask how to combine updates. If conflicting writes must follow a particular order, sequence them or assign a single writer. A rule for combining data in memory cannot order writes to an external service.

## Work through two checks

> “Check a document's formatting and its links at the same time, then make a report with both sets of findings.”

Both checks read the document. The report already has an explicit wait condition. Show it on the [workflow flowchart](../../plans/agent-workflow.md).

```mermaid
flowchart TD
    read_document --> check_formatting
    read_document --> check_links
    check_formatting -->|Formatting findings| write_report["write_report<br/>Wait for both checks"]
    check_links -->|Link findings| write_report
```

Use the check nodes' **Result or update** cells for `formatting_findings` and `link_findings`. Reference both keys in **Inputs read** at `write_report`. If both checks instead append to `findings`, describe the agreed combination and any required display order where the updates merge.

If link checking becomes optional and partial completion is still unclear, ask “When link checking is skipped, should the formatting findings alone produce a report?” With agreement, draw the path from the formatting-only check to the report and specify which input is available on that path.

Delay each check in turn. Confirm that the combined report waits for both and includes both results. Where skipping applies, verify that the formatting-only path reaches the agreed outcome.

For Python LangGraph's multi-source edge and concurrent updates, see [joins and reducers](../frameworks/langgraph/parallel.md).
