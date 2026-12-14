# Implement and revise an agent

Use when the developer requests code, a technical choice, a bug fix or a change to an existing agent. Work from the behavior the request changes. Keep the developer's existing project layout, tools and repository rules.

## Locate the decision

1. Read applicable project instructions, relevant conventions and tests, the approval overview and any open impact review in [discussion progress](../../SKILL.md#discussion-progress). Start from the task identifier or a user-visible output and find the exact step in `plan/agent-workflow.md`. Search the same key in code and tests. For a component-only change, start from that component.
2. Read the affected plan entries and their actual implementation. Trace a representative request from the public entry to the changed result. Locate the code that owns each relevant decision and the next consumer. In a project without plans, use the existing code and tests and clarify just the missing choice.
3. Distinguish a change to agreed behavior from a change to how it is implemented. If the developer changes behavior, revise its defining decision and apply the [dependency rule](../../SKILL.md#review-dependent-plans-after-a-change). Surface any conflict with the existing code, an approved decision or a project convention. A change to a private helper that preserves behavior usually needs only the implementation and its tests.
4. Before coding planned work, repeat the [readiness check](../discussions/design-review.md#check-readiness-for-implementation) on the affected path against the current code and approved revisions. If a conflict or unresolved impact changes the implementation, explain the gap and recommend a choice. Wait on the affected work and continue independent authorized parts.

## Settle parameters before writing code

Use this procedure in the discussion that needs the choice. Do not start a parallel parameter document.

- Find the target runtime and exact library or service version from the project's manifests, lockfiles, installed interface, deployment choice or provider configuration. Inspect wrappers and the actual call site. Verify version-dependent parameter names, defaults, units and constraints with official documentation for that version. Link the relevant section with the decision. If the version or behavior cannot be established, identify what is open and avoid claiming a guessed default.
- If the developer does not know a setting, establish which outcome matters. For a request timeout, first check the caller’s deadline and the observed service time. If the choice remains open, ask how long the user can wait and what should happen afterwards. Recommend a value and the layer that enforces it. If the developer delegates the choice, state the basis and distinguish a trial value from a measured result.
- From the task requirements, identify parameters whose values would change a result, data lifetime, capacity, delay, cost or number of effects. For each material choice, explain the consequence in project terms. Propose an explicit value or intentional documented default. Name the consumer and how a developer can observe the effect. Use a starting value and a test when the right choice depends on measurement.
- Keep a platform or framework version in `frameworks-and-runtime`. Keep a callable's argument mapping and resource policy with its integration, database initialization in `data-storage` and a fixed model binding with its workflow step or shared model choice. Put adjustable values in `settings-dictionary` and use their keys elsewhere. For run data, use `runtime-data-dictionary` and define updates at the nodes. Check conflicting defaults and overrides together. When different consumers need different units or names, record the conversion or mapping once at the binding.
- A settled interface should let the implementer identify the real input, invocation, observable result and relevant failure route. If the developer has already provided them, move on. Never turn a hypothetical error into a standard question.

For retries, verify whether the option counts additional attempts or total attempts. Check the [whole call path](../discussions/design-review.md#check-readiness-for-implementation) against the agreed limit. Reuse the integration's safe-retry decision for writes.

## Implement a coherent change

Follow the task from its input through the agreed steps to the observable result. Reuse the component already responsible for an operation. Keep the code's identifiers aligned with the plans where the project controls the names. When adapting existing code, keep the verified callable and reference its name in the node row. Write the model instruction, structured return format and consuming code at implementation time. Iterate on them with the agreed cases.

Choose relevant verification from [running evaluations](evaluation.md). Run the project's applicable checks when possible. Summarize the change, what was actually tested and any remaining uncertainty. If the implementation reveals a new product decision, identify the owning plan and ask the developer to settle it.

## Record subsequent code changes

Treat the first delivered implementation as the baseline. Keep the root `CHANGELOG.md` empty under its header during planning and that initial build. For a project that already has an implementation, start with the current change. Never invent earlier history. If the file is missing, create just this file using the [initial layout](project-initialization.md#create-missing-records).

After checking each subsequent change, append one row per distinct change before reporting completion. Include fixes, refactors, tests and configuration changes. Group edits that implement the same change across files. Record independent changes separately, even within one request. A review, plan-only revision, test run without edits or fully reverted attempt adds no row.

| Changed at | AI agent | Change |
| --- | --- | --- |
| 2026-12-14T15:04:32+08:00 | Codex | Fixed `draft_review_comments` so changing `feedback_language` affects only the next review. |

- **Changed at** uses the actual completion time from the project environment, including its UTC offset. Use the example only to see the format.
- **AI agent** names the assistant that made the edit, such as `Codex`, `DSH` or `Claude`. Credit actual contributors to shared edits. Do not infer the agent from a Git author or the model used by the application.
- **Change** names the affected component or identifier and what changed, in the developer's language. Keep the entry specific enough to find the edit later.

Preserve existing history and the project's established changelog format. Check that each completed change appears once with its time and author. Keep [reusable lessons](project-lessons.md) separate.

## Revisit module boundaries as features grow

Inspect the touched code before adding the next branch and again after the change. Check the relevant [code structure](../plans/code-structure.md) entries against imports, call sites, tests and the next likely edit. For a new feature identify its owner and test location first. If naming, placement, splitting or dependency direction is unclear, use [code organization](../technical-guidance/patterns/code-organization.md).

| Signal in this change | Focused response | Check |
| --- | --- | --- |
| The same policy must be edited in multiple places | Put the rule in its owning module and have the callers use it. Keep rules that happen to look alike separate when they change for different reasons. | Exercise the affected callers against the same policy. |
| One file mixes independent responsibilities | Move a coherent responsibility and its tests behind a small interface. Use file length as a reason to inspect the boundaries. | Trace imports and public callers. Confirm that the moved behavior has one owner. |
| A feature spreads related adapters and helpers across unrelated folders | Group files by the project responsibility they implement. Keep the existing public entry points where callers rely on them. | Run the affected paths after the move and check import direction. |
| Adding a provider requires editing the workflow's provider-specific parsing | Put each provider's translation behind the existing model interface when the differing contracts warrant it. | Replay a representative response for each supported provider and verify the same downstream fields. |

After the change, trace the planned identifier back to its implementation and tests. If a significant path, ownership rule, naming convention or dependency changed, propose a focused update to `plan/code-structure.md` and follow the [review rule](../../SKILL.md#review-dependent-plans-after-a-change). Leave the plan and its approval intact for routine additions within the existing rules.

Keep refactoring proportional to the requested work. Explain larger independent redesigns and let the developer choose their scope. When component ownership or a runtime connection changes, propose the corresponding component edit and regenerate the affected part of the architecture overview only after approval. Retest the requested behavior after moving code.

## Fix a reproducible failure

Start with the observed input, version, actual outcome and agreed expected result. Reproduce safely using the smallest relevant data. Trace the first step whose evidence diverges from the expectation. Separate a defect in the agent from an error in the test, a changed requirement or missing evidence. Check whether an existing case detects the problem. Add a regression case only if the defect is reproducible, the expected outcome is clear and coverage is missing. If that changes an approved test plan, use the normal review process.

Correct the responsible code or agreed decision. Recheck the local cause and the original task, including any affected adjacent behavior. After a significant correction or a verified discovery, [check whether another agent could benefit](project-lessons.md). Keep the local fix and regression evidence in the project. Confirm any reusable guidance separately unless the developer has already specified its scope.
