---
name: agent-development
metadata:
  version: "3.0.1"
description: Initialize project records, plan, implement, test and evolve an LLM agent in the current project. Use for an agent's task scope, model and tool choices, workflows, settings and state, code structure, evaluation, delivery, or changes to an existing agent. Keeps implementation decisions in searchable Markdown and reviews their dependencies with the developer.
---

# Agent development

Work in one target project. Resolve `references/` and `scripts/` from this skill's directory. Write the project's decisions under `plan/` at its root. Keep the skill's guides separate from the project's files. Use the developer's language for explanations and preserve the identifiers below.

## Start with the requested work

Read project instructions and the current task in `plan/discussion-progress.md` when available. Find the relevant project decisions, conventions and tests. Search the affected identifiers. Check `plan/planning-status.md` for revisions you will rely on.

- **Initialize project records.** Before the first planning question, [initialize the project records](references/development/project-initialization.md). Include the maintenance rules in the target project’s `AGENTS.md`. On resumption, fill only missing records or instructions. For setup alone, stop after verifying them. Leave the filesystem unchanged for advice or read-only review.
- **Plan or resume.** Use the [discussion map](references/planning-discussion-order.md) to select one discussion. On first use begin with the current use case. For an existing project, start at the requested change or recorded next decision. If the request changes the focus, save the prior unresolved question with its return condition.
- **Revise a decision.** Locate its defining entry, explain the consequence and [review dependents](#review-dependent-plans-after-a-change). Check actual code and affected references.
- **Implement, debug or refactor.** Use the [development workflow](references/development/implementation.md). For an existing codebase without plans, resolve the relevant decisions from code and the request. After the first implementation, [record each subsequent code change](references/development/implementation.md#record-subsequent-code-changes) in `CHANGELOG.md` at the project root.
- **Learn from a decision or correction.** After a significant correction, repeated problem or useful discovery, [keep the fix discoverable and check its scope](references/development/project-lessons.md). Normally confirm the proposed wording and scope before saving a reusable entry in `plan/distilled-experiences.md`. Use those entries for a [requested skill update](references/development/project-lessons.md#use-the-file-when-updating-the-skill).
- **Evaluate or release.** For missing criteria use [testing design](references/discussions/testing.md). For actual runs use [evaluation](references/development/evaluation.md). Consult [deployment](references/plans/deployment.md) or [operations](references/plans/operations.md) only where needed. Get authorization covering the specific live action and target.

## Advance one decision

1. Use the current discussion's objective, required facts and procedure. Choose the missing decision that blocks the task or changes the most other choices. Reuse known answers. If a fact is missing, resolve that fact in the relevant topic and return. Skip settled questions. Defer a nonblocking choice with a concrete return condition.
2. Read a linked technical pattern only when its situation occurs. For an ambiguous case first distinguish the actual actions. Open a framework guide only for a relevant implementation detail of the selected stack. Check the [installed interface and official documentation](references/development/implementation.md#settle-parameters-before-writing-code). Start with the lightest solution meeting the requirements, including a direct API call. Explain how the trade-off affects this task.
3. Ask one focused question only if a choice still affects behavior, code, configuration or verification. When the developer is unsure about a technical choice, ask about the observable outcome or priority. For example, “If the server restarts while a review is paused, should it resume where it stopped?” Use the answer and the verified interface to recommend a concrete choice and explain its trade-off. Respect the scope of a delegation.
4. For each decision in the reply, follow **Plan Updates** in the topic that owns it, even when it belongs to another discussion. Use [the relevant specifications](#planning-guide-format) to update the defining entries and link consumers. Show proposed edits to approved or dependent entries and obtain agreement before changing them. If a plan is not active yet, keep the confirmed fact, intended owner and return condition under **Deferred decisions** until it can be filed. Return to the open question. Reusing a fact requires no edit.
5. Check the discussion's completion criteria. Continue wherever the next open decision lies. For a first full design, ensure every required plan is covered and resolve the applicability of conditional plans. For a change, review only its affected scope. At [design review](references/discussions/design-review.md), propose the initial code layout before the first planned implementation. Before requesting approval and again before coding, [check what the implementer would still have to guess](references/discussions/design-review.md#check-readiness-for-implementation). Submit [ready revisions together](#planning-status-overview). For planned work, implement only the parts whose required decisions and approvals are in place. A planning request ends with plans.

## Discussion progress

Maintain `plan/discussion-progress.md` as a short resume point when planning. Replace resolved entries. Use the following second-level headings, with `None.` for an empty section.

| Heading | Record |
| --- | --- |
| Current task | Exact task identifier or the requested change if the task is still being defined |
| Current discussion | Topic and specific node, component or case |
| Next decision | One actionable question or review, with the context needed to resume |
| Deferred decisions | Each deferred choice, what reopens it and the owner to revisit |
| Affected plans | Unresolved impact questions with links to the exact entries, proposed options and which work they block |

For example, if a single reply confirms LangGraph and a user-editable language, record the stack and setting once. Link the key from the workflow and any project-owned UI. If the timing is unclear, ask whether an edit affects this run or the next. Keep that question here until settled.

Refresh this file when pausing, changing focus or settling a decision. On return check whether new facts answer a question or reopen a deferred choice. If progress is absent, reconstruct it from the current request and evidence, including any open questions below an older status table. Never infer the next question from file order or approval. Keep approval exclusively in the status table.

## Planning guide format

For a request to browse available techniques, use the [technical index](references/technical-guidance/index.md). Skip the index in ordinary planning.

Each discussion links to plan specifications in `references/plans/`. Read a specification when evaluating its applicability or writing the corresponding plan. For a large file read the shared rules and only the applicable deliverables. **Purpose** identifies its owner. **Filename** resolves to `plan/<name>.md`. **Creation Condition** is `Required.` or a project capability. **Update Conditions** identify events that can affect existing entries. **Reference plans** lists bare plan names for context and impact review. Consult just the needed facts, even from incomplete plans. **Content Requirements** and **Format** define the deliverables. Keep editable Markdown, agreed columns and any specified notation. Produce a reading copy only on request.

### State what is settled

Keep the distinction visible in ordinary language at the owning entry. State what the developer chose or delegated and the reason when it changes the implementation. Label an open suggestion as a recommendation and keep it out of confirmed-only fields. For a consequential fact, cite the relevant code location, test result or official section with the applicable version. Keep the source next to the choice. If evidence is missing, say what remains unverified, how to check it and which decision depends on it.

An agreed starting value can still need measurement. For example, “Start with four concurrent reviews. Verify response time under the agreed workload before increasing traffic.” Four is the selected starting value. The measured capacity remains unknown. Keep actual results with the run and project approval in the status table.

## Naming and cross-references

Use short English `snake_case` identifiers for tasks and executable workflow nodes. Name the action and its object, such as task `review_diff` and node `draft_review_comments`. Task names are unique in the project. Node names are unique within their workflow. When two workflows use the same node name, include the task name with the reference.

Use [code-structure](references/plans/code-structure.md) for project paths, naming conventions and module dependencies. Preserve searchable identifiers when mapping a node or tool to code.

Define each name once and reuse its exact spelling and case. Take tasks and roles from `task-scope`, tools and services from `tools-and-services`, setting keys from `settings-dictionary`, runtime field keys from `runtime-data-dictionary`, nodes from `agent-workflow` and events from `logging`. Keep external names intact. For example, distinguish two tools called `search` by naming their MCP servers. If a setting and its runtime parameter have different names, record the mapping once in **Runtime destination**.

Keep references in the existing plan entries. Once the defining plan exists, link the first mention of its item in each section of another plan, for example `[feedback_language](settings-dictionary.md)`. Link to a specific heading when available. Repeat the exact name in later mentions. In diagrams and code, use the identifier directly and put the link in the accompanying text or table.

Before renaming an item, search `plan/` for its old name, including links, diagrams and tables. Show the developer the definition and references affected. Apply only the changes they confirm and follow the [dependent plan review](#review-dependent-plans-after-a-change).

## Review dependent plans after a change

When `plan/<name>.md` changes, find every guide whose **Reference plans** includes the exact bare name. Also search the project plans for the affected keys, links and component names, including uses of settings and framework choices. Trace downstream references and revisit triggers, including rows marked unnecessary. Compare the changed fact with any [recorded reason for skipping](#why-plans-were-skipped). For a rename search for the old spelling before editing.

Tell the developer which entries need attention and why. Separate confirmed impact from possible impact. Suggest a specific change and ask how to handle it. Keep dependent plans and their approval unchanged until the developer decides. Retain approval on unchanged files even when review is pending. For an unresolved impact, record it in [discussion progress](#discussion-progress) under **Affected plans**, then resolve it when the developer decides. A prior approval alone cannot settle a newly raised conflict.

Apply only agreed edits. Update the changed rows, then check their dependents in turn. Stop tracing a branch once the decision has no further effect. If a reference was added for the first time, check its new consumers as well.

The optional [project helper](scripts/plan_review.py) uses Python 3.10 or later and its standard library. Only the explicit [initialization command](references/development/project-initialization.md#create-missing-records) writes files. These template and review commands are read-only. Run from the target project, replacing `<skill>` with this skill’s directory.

```text
python "<skill>/scripts/plan_review.py" . --template
python "<skill>/scripts/plan_review.py" . --progress-template
python "<skill>/scripts/plan_review.py" .
python "<skill>/scripts/plan_review.py" . --changed settings-dictionary --term feedback_language
```

Use the same manual review without Python. The script reports candidates and literal matches. A match in distilled experience alone has no effect on a project decision. The script cannot judge whether a rule applies or change a plan.

## Planning status overview

Create or reuse `plan/planning-status.md`. Use one row per plan specification, including optional plans. Exclude progress, distilled experience, the changelog and this overview. This table contains the only approval record. Use the same four columns for the lifetime of the project.

| Planning item | Developer approval | Last modified | Marked unnecessary |
| --- | --- | --- | --- |
| task-scope | No | | No |

At feature review, separate blocked revisions from the files ready for approval. For each ready file show its name, changes and revision time. Ask the developer which listed revisions they approve. An explicit approval of the displayed batch covers that batch. Apply a partial answer only to the named files. Agreement on an individual design choice authorizes that decision, without approving the entire document. For a later edit, request approval of the new revision.

- **Planning item** uses the bare name. Once the file exists, use a relative link such as `[task-scope](task-scope.md)`.
- **Developer approval** starts at `No`. Use `Yes` only for the revision the developer approved. A content change resets it to `No` until the developer approves that revision. A missing file or an unreviewed change cannot gain approval by inference. Do not reset approval on an unchanged consumer merely because a definition was edited.
- **Last modified** records the plan's latest content edit, with the UTC offset, for example `2026-12-13T14:30:00+08:00`. Leave it blank before the file exists. An approval alone does not change the timestamp.
- **Marked unnecessary** starts at `No`. Use `Yes` only when an optional unit's trigger does not apply or the developer explicitly skips that optional unit. When the decision changes, reopen that row and check whether its prior contents still apply before reuse. Keep existing files unless the developer requests their removal.

For a new project, initialize the table from the specification filenames. Evaluate conditions as inputs become known. When resuming, reconcile missing or edited files against the table before relying on it. If an older overview lacks a plan row, add just the missing row with the initial values. For an existing file, link it and verify its edit time. Preserve other rows, approvals, open questions and discussion progress. Adding a row does not reopen unrelated work. Resolve open questions relevant to the requested change before coding. Record actual test outcomes with the test run.

### Why plans were skipped

If a reason would help a later review, add one short bullet under `## Why plans were skipped` below the table in `plan/planning-status.md`. Use the bare plan name, the deciding fact and the change that would make it relevant, as in this example.

- `frontend` — The host supplies all controls. Revisit if the project starts building its own settings screen.

Keep the four columns unchanged. Omit the section when unnecessary. A deferred choice stays in discussion progress. If the reason no longer applies, propose reopening the plan. On confirmation update the row and remove or replace the obsolete reason. The read-only review shows reasons for skipped plans.
