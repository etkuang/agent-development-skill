## Objective

Decide what the selected path needs beyond a single execution, from saved results to operation after launch.

## Required Context

Start with actual nodes, reads and writes. Use confirmed output, platform, role and interface constraints. Do not require decisions about unrelated components.

## Discussion Procedure

1. Start from a concrete interruption or later read. “When the user returns, what must still be available?” Skip storage if nothing must persist. Clarify write point and lifetime, then trace one lookup to choose the store and key. Prefer existing storage when sufficient. For a repeated lookup check [reuse](../technical-guidance/patterns/retrieval-reuse.md) even if the outcome is always fetch fresh. For an actual database choice use [initialization](../technical-guidance/patterns/database-initialization.md).
2. After considering storage, identify what the developer needs to look up after a run. Trace that question to an event, node and fields. Include a dedicated error log. For events the developer needs to find together, reuse a shared ID if possible and clarify only records it cannot distinguish. Reuse retention decisions. Only if actions must be verified later clarify what and by whom. Resolve missing destinations or retention.
3. For [recall, resumption or history compression](../technical-guidance/patterns/memory-and-resume.md), distinguish the later task from the current one. Revisit storage if a new fact or summary must survive.
4. If the project owns a user interaction, walk it from launch to visible result. Locate each editable setting. At a decision, what does the user see and what does each control send? Skip UI work supplied entirely by a host.
5. For delivery, inspect launch scripts and platform constraints. Clarify what ships together, how clients reach it, and any consequential workload, limit or recovery decision. For recurring operational work, identify the condition, evidence, response and recovery check. Consult [release and service decisions](../technical-guidance/patterns/service-recovery.md) for staged rollout or service-wide action. For a resource limit clarify whether to queue, defer or return a specific response. For periodic work identify the trigger and affected records. Defer unresolved measurement thresholds to testing and return to these decisions afterwards.

## Plan Updates

Use [data-storage](../plans/data-storage.md), [logging](../plans/logging.md), [memory](../plans/memory.md), [frontend](../plans/frontend.md), [deployment](../plans/deployment.md) and [operations](../plans/operations.md) only as their conditions specify. Reuse [tool entries](../plans/tools-and-services.md). Add new confirmed platforms to [frameworks-and-runtime](../plans/frameworks-and-runtime.md). Route configurable values to [settings](../plans/settings-dictionary.md) and propose changed reads or writes at the owning node.

## Completion Criteria

Each applicable feature connects to a task, later read, interface or operating need. Resolve gaps that prevent testing. Record the event that reopens any pending decision. Planning authorizes no external action.
