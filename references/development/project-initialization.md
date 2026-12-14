# Initialize the project's records

Use this before the first planning discussion in the target agent project, on an explicit setup request, or when resuming planning with missing records. Read the project's instructions and existing records first. Work in the target project root. A request for advice, inspection or a read-only review leaves the filesystem unchanged.

## Project instructions

Include the [project records section](project-instructions.md) in the target project's root `AGENTS.md`. It explains how to find and revise plans, maintain approval and progress, keep confirmed lessons and log code changes. Reuse an existing `agents.md` or `agent.md` if there is no `AGENTS.md`. When both names exist, use `AGENTS.md`. Keep the guidance in one place.

Inspect the project's instructions before running setup. The command appends the section once and preserves all earlier text. Its first line is a marker so rerunning setup keeps local edits. If existing rules already cover the same work under different headings, or local instructions require approval, use the manual steps below. Respect those rules, merge only missing guidance and preserve the project's conventions.

## Create missing records

From the project root, replace `<skill>` with the installed skill directory. With Python 3.10+ run the [project helper](../../scripts/plan_review.py) once.

```sh
python "<skill>/scripts/plan_review.py" . --init
```

The command adds the instructions, creates `plan/` if needed and reports what it added or kept. For manual setup, use the same [instructions](project-instructions.md) including their marker, and create only missing records as UTF-8 Markdown.

| Project path | Initial contents |
| --- | --- |
| `plan/planning-status.md` | The [four-column overview](../../SKILL.md#planning-status-overview). Use one row per filename in the skill's `references/plans/`, including conditional plans. Start with the bare name, `No`, a blank edit time and `No`. |
| `plan/discussion-progress.md` | `# Discussion progress` and the five [progress headings](../../SKILL.md#discussion-progress), each with `None.` until there is something to record. |
| `plan/distilled-experiences.md` | Only `# Distilled experiences`. Add [reusable lessons](project-lessons.md#write-a-confirmed-entry) after confirmation. |
| `CHANGELOG.md` | `# Changelog` and the empty [change table](implementation.md#record-subsequent-code-changes) at the project root, alongside `plan/`. |

Only actual plans receive approval rows. Create each plan file when its first content is ready. Leave the individual plans, example decisions, sample lessons and change history out of setup.

## Verify and continue

1. Check the four records and verify that the root instructions contain one copy of the maintenance rules. On a new project, verify the status rows against the specifications and confirm that the progress sections, lesson file and changelog have no invented entries. Never reset existing files to the templates.
2. On an existing project, keep its approvals, current question, lessons and history. Reusing the command keeps all four records intact and adds the instructions only if missing. When resuming, [reconcile the status table](../../SKILL.md#planning-status-overview) with actual plan files and reconstruct any missing progress from the request and earlier records. Never infer approval from a file's presence.
3. If the developer asked only for initialization, report what was created or kept and stop. Otherwise follow the [discussion map](../planning-discussion-order.md). Start with the use case for a new agent or the next unresolved decision for an existing one. Ask one question at a time.
