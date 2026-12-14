# What should survive?

Use when a user wants to “continue later”, asks for recall in another conversation or needs long histories compressed. An editable preference belongs with [settings](../../plans/settings-dictionary.md). Compressing a search result belongs to the lookup.

## Follow the next read

Look up the task, identity keys and actual persistence first. Ask “When they come back, are they resuming this unfinished run, starting a new conversation that should use a fact, or just opening a saved result?” Skip the question when the next action is clear.

- **Same work.** Identify the last completed step, next step and values required to continue. Reuse the saved task key and [runtime fields](../../plans/runtime-data-dictionary.md). Put the checkpoint boundary, lifetime and lookup in [storage](../../plans/data-storage.md). Reconcile a write with an unknown outcome before repeating it. A finished artifact alone needs only its own lookup.
- **New conversation.** Find one future answer that should change. Use [memory](../../plans/memory.md) to identify whose fact is read, under what condition and how to correct or expire it. Include derived summaries in corrections. Use the writing and reading [nodes](../../plans/agent-workflow.md) for updates. Link retained records to storage and any requested trace to an actual event.
- **Long conversation.** Check the selected model's usable input budget after instructions, tools and expected output. Recommend a trigger based on observed history sizes. Keep unfinished work and exact references required verbatim. Summarize completed material. Reference the adjustable threshold by key. Test the result on both sides of the trigger.

> “When I return to tutoring, pick up where I left off.”

Suppose this means a new chat about the same topic. Use the learner and topic to look up the last completed exercise. After a reset, verify a new chat no longer uses that fact or an older summary. If the learner means reopening an unfinished exercise, restore that exercise and check the pending question instead.

For the selected Python stack, check [LangGraph runtime](../frameworks/langgraph/runtime.md) or [LangChain thread checkpoints](../frameworks/langchain/agents.md) when binding the agreed behavior. See [thread and cross-thread memory](https://docs.langchain.com/oss/python/langgraph/add-memory) and [store scopes](https://docs.langchain.com/oss/python/langgraph/stores), checked 2026-12-14.
