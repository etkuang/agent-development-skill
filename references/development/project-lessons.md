# Decide what carries over to another agent

Use this during planning, coding, testing and review when a developer corrects an approach, sets a lasting preference or asks to remember something. Also consider a lesson after a significant fix, a recurring problem or a verified discovery that would change a future design. Skip routine edits with no new decision.

## Decide by scope

A decision, convention, technique or debugging lesson can have either scope. Test each claim separately, even when several occur in one correction.

| Scope | Test | Where it belongs |
| --- | --- | --- |
| Current project only | Would the rule lose its purpose outside this project, or has the developer limited it to this project? | The project's owning plan, code, test or authorized instructions. Exclude it from distillation. |
| Reusable in another agent | Can you describe when the developer would want a different agent project to use this and what the assistant should do differently? | After confirmation, record the reusable part in `plan/distilled-experiences.md` for future skill maintenance. |

A narrowly triggered technique can be reusable. A broad-sounding preference can still be local. Repetition within one repository is a prompt to consider the question, never proof of scope. A preference explicitly intended for future agents needs no prior use in a second project. For example, “Use uv here” stays local. “Use uv for my future Python agents” is reusable within that scope, even on the first project.

## Handle the current work first

Apply authorized corrections to the current work. Keep component decisions in their [owning plan](../../SKILL.md#review-dependent-plans-after-a-change), project conventions in the relevant project instructions when authorized, and reproducible defects in the [regression process](implementation.md#fix-a-reproducible-failure). Respect local approval rules for `AGENTS.md`. When useful, propose an instruction pointing coding assistants to the current project's decisions and tests. Keep the current behavior discoverable even if nothing is distilled.

For a repeated issue, search the affected identifier in the project instructions, plans, code and tests. Find why the earlier correction failed to carry over. Repair an outdated rule at its owner, link a hard-to-find decision from the relevant entry or close a gap in the test that should have caught it. Check the affected path again. Avoid duplicate reminders.

## Propose the portable part and confirm it

1. Remove project-specific names, paths and incidental values. Keep the constraint, any tool or version that matters, the action or preference and the outcome it changes. Imagine a different agent with the same constraint. If no concrete decision survives, keep the item local.
2. If a reusable idea survives, check existing entries for the same meaning. Skip an unchanged confirmed rule. For a new or changed rule, offer the actual wording in the developer's language. Ask by default, “I would carry forward ‘When [condition], [action] because [reason].’ Should I keep this for other agents in that situation, or only for this project?” Clarify a narrower condition if needed. A request to remember something “next time” can mean the next session on this project.
3. Skip the question when the developer has already made the scope clear. Record an explicit future-agent direction as stated. Respect a local-only direction without asking again. If the scope remains unclear, the developer declines, or there is no answer, leave the distilled file unchanged. Continue independent project work.

### Example of a mixed decision

> “For this review assistant, edits to `feedback_language` should take effect on the next review. We lost consistency when it changed halfway through a run.”

Record the timing in the [settings dictionary](../plans/settings-dictionary.md) and check the consuming node. The developer has settled this project's behavior. Another agent might need live changes.

Propose a smaller transferable decision. “For future agents with editable settings and long-running tasks, should I check when a change takes effect before choosing where the value lives?” If confirmed, the entry below captures that design question. If the developer intended only the current fix, stop at the project record.

## Write a confirmed entry

Use `plan/distilled-experiences.md` from [project initialization](project-initialization.md). Leave it empty under its title until the first confirmed reusable item. If an older project lacks this file, create it when saving the entry. Merge matching entries, preserve exceptions and resolve conflicts with the developer. Use a searchable heading and a short statement of applicability and action. Add a reason or observable check when it changes how someone would apply the rule. Preserve personal preferences as preferences. Exclude private details, raw conversations, unverified technical claims and pending suggestions.

> ### Effective time of editable settings
>
> When a user can edit a setting during a running task and timing affects the outcome, check whether the edit applies immediately or at the next run. Reuse a stated choice. Otherwise ask before choosing how the workflow reads the value. Verify by editing during one run and observing that run and the next.

## Use the file when updating the skill

Distilled entries are input for a later, explicitly requested skill update. They confer no project authority, plan approval or permission to edit an installed skill. During ordinary development, use the current project's instructions, decisions, code and tests. A search hit in a distilled file alone establishes no project requirement.

When asked to update the skill from a project's distilled experience, use the selected project's file or the entries the developer supplies.

1. Read one entry at a time. Apply the same scope test to older mixed files. Skip local or ambiguous content, preserve original records and check version-sensitive claims.
2. Search the skill for the same decision, including equivalent wording. If it is already covered, keep one definition. If the guidance exists but would be missed, improve its trigger or link. When two rules disagree, establish their scopes before proposing a replacement.
3. Add only missing guidance within the requested scope. Keep a conditional technique with its trigger in [technical guidance](../technical-guidance/index.md). Put a question in the relevant [discussion](../planning-discussion-order.md) and a deliverable rule in its plan specification. Reserve the main entry point for behavior that applies across topics.
4. Check the updated rule against a case where it should apply and a nearby case where it should be skipped. Report what changed, what was already covered and any unresolved choice. Keep the developer's reusable preference distinct from a general technical requirement.
