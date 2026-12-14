## Purpose

Plan what a later conversation should recall and how the agent compresses conversation history when the workflow needs it.

## Filename

`memory`

## Creation Condition

The agent recalls information across conversations or automatically compresses conversation history.

## Update Conditions

Revisit when the consuming conversation, recalled fact, correction or expiry, compression trigger, preserved content or saved summary changes.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `role-permissions`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`, `logging`

## Content Requirements

Use only applicable deliverables. Reference runtime keys, the writing and consuming nodes and storage for retained values. Same-task recovery uses workflow and storage. User defaults belong in settings. Retrieval compression stays with the lookup.

## Format

### Deliverable 1 — Recall across conversations

**Format** — One list entry per distinct use of remembered information.

**Content and requirements** — Identify the value, whose conversations may use it, the condition for recalling it and the effect on the receiving node. Refer to the write, correction or removal behavior and its storage location by name. When the project keeps a derived summary, say what a correction or removal means for that summary. Use the existing logging entry if the developer needs a record of the change.

**Example** — In a tutoring project, `explain_topic` uses the signed-in learner's last completed exercise only when the learner asks to continue that topic. `record_completion` writes the exercise reference. A reset removes it and clears the corresponding summary. Use the learner and topic lookup in `data-storage`.

### Deliverable 2 — Conversation compression

**Format** — A short paragraph per distinct compression rule.

**Content and requirements** — Give the trigger, the inputs summarized, what remains intact and where the result is used. Reference the node responsible for replacing the summary and the storage entry if the summary survives the run. For an adjustable threshold, reference its setting key.

**Example** — When the history reaches `history_budget`, `summarize_history` condenses completed explanations. Keep the current problem and unanswered question verbatim. The next tutoring node receives the summary and these two original inputs.
