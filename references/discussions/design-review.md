## Objective

Check that the current feature can be built without guessing and obtain review for the exact affected revisions.

## Required Context

Read discussion progress, approval status and the task's changed definitions and consumers. Check actual code interfaces and versions where binding matters. For the initial layout, use the confirmed runtime, workflow and project-owned components. For an existing project inspect the relevant directories, entry points, public imports and test conventions. Use a component diagram if available.

## Discussion Procedure

1. Start with the selected task. Follow one input through the relevant calls, runtime changes and visible result to its tests. For a change, inspect the actual references as well as [possible impacts](../../SKILL.md#review-dependent-plans-after-a-change).
2. Compare names, field sources, platform bindings, effects and evidence at the affected boundaries. Resolve a gap at its owner. If it needs developer judgment, show the exact conflict, recommended resolution and consequence. Leave unrelated issues outside the batch.
3. Before the first planned implementation, use [code organization](../technical-guidance/patterns/code-organization.md) to propose a minimal layout from the agreed design. Show where one task will be implemented and tested. Explain the important trade-offs and ask only about unresolved boundaries. For an existing feature, inspect just the affected paths. Reuse a suitable layout and propose changes only when the responsibility or dependency warrants it. A missing optional diagram does not block the proposal.
4. [Check readiness](#check-readiness-for-implementation) for the affected work. Group the ready revisions for [developer approval](../../SKILL.md#planning-status-overview). For each blocked revision, show the missing decision, its consequences and the next question separately. A partial answer covers only named revisions.
5. Once contributing revisions are approved, derive a diagram when a multi-component overview is useful. Ask only about conflicts and review the resulting view as a whole. If a source changes, revisit the affected connections. When drawing a Mermaid view, use [diagram guidance](../technical-guidance/patterns/mermaid-diagrams.md).

### Check readiness for implementation

Before submitting a feature for approval, ask yourself “If I implemented this now, which consequential choices would I have to invent?” Repeat for the affected path before coding, especially if the code or a source plan changed. Use the actual task and the existing evidence. Skip unrelated checks.

- Trace a representative input to the visible result. Can the implementer identify the owning module, callable interface, necessary parameter values or accepted defaults, data sources and updates? For relevant exits, check who decides, what has already happened and what comes next.
- For each gap, first inspect the actual code, source plans or applicable documentation. Resolve factual questions yourself. Where developer judgment is needed, show the exact entry and explain one decision in terms of the result the developer wants.
- Hold a revision if competing answers would change the required implementation and there is no agreed choice or delegation. Record the next question in [discussion progress](../../SKILL.md#discussion-progress) and identify affected consumers. Keep an existing approval on an unchanged file while its impact review is open. Continue with independent revisions.
- A measurement can wait if the initial behavior, verification method and point of use are settled. Record the check in the relevant [test plan](../plans/agent-testing.md) or existing operational procedure. Revisit it before relying on that result. Leave private coding details to the implementer when they do not change an agreed boundary.

**Example** — A lookup may make at most two external requests. The client already retries once. An additional workflow retry could exceed the limit. Check both layers and the actual option semantics. If ownership is open, recommend one retry in the client and one workflow invocation. Once agreed, the design can proceed. Verify the count with a controlled failure when the client is available.

## Plan Updates

Update the relevant owners with consent. Put the proposed tree, naming conventions and dependency rules in [code-structure](../plans/code-structure.md). Review that revision with the developer before implementing the proposed layout. Keep the derived view in [project-architecture](../plans/project-architecture.md). Keep progress separate from approval. Route implementation to [development](../development/implementation.md) and use [experience review](../development/project-lessons.md) when a decision or correction could guide another agent.

## Completion Criteria

The developer can locate the task's entry point, its owner and the relevant test location or check. The current implementation depends only on decided, approved revisions with relevant reviews resolved. Otherwise resume at the first blocking decision. Later features can stay deferred.
