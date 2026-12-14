# Checkpoints for a Python LangChain agent

Use this when a project uses `langchain.agents.create_agent` and a later call must continue the same thread. Skip it for independent calls and fixed chains. [LangChain agents run on LangGraph](https://docs.langchain.com/oss/python/langchain/overview#built-on-top-of-langgraph), so first check whether the existing agent already has the persistence it needs.

## Trace one conversation

1. Find the agent constructor and its invocation. For an embedded agent, inspect the `checkpointer` passed to `create_agent`. For a hosted agent, check whether the runtime supplies it. The [agent invocation guide](https://docs.langchain.com/oss/python/langchain/agents) describes both arrangements.
2. Trace the application's conversation identifier to `config["configurable"]["thread_id"]` in `agent.invoke(..., config=config)`. Reuse the identifier for a follow-up in that conversation. Give an independent conversation its own identifier.
3. Check how long the backing store retains state. An `InMemorySaver` only lasts within the process. For continuity across restarts, verify a persistent backend such as a [database-backed checkpointer](https://docs.langchain.com/oss/python/langchain/short-term-memory#in-production).

## Check the required lifetime

> “The user can return tomorrow to refine the same draft.”

If the application already saves and reloads the draft, ask only if the distinction matters. “Is reopening the saved draft enough, or should the agent also remember the earlier discussion?” A saved draft alone can be passed as input.

Suppose the developer needs the discussion after a restart. Reuse the conversation key in the [runtime data dictionary](../../../plans/runtime-data-dictionary.md) and identify the saved thread state, write point, retention, backend and lookup in [data storage](../../../plans/data-storage.md). Reference any existing storage decision.

Test with a distinctive edit request in one thread. Restart the process, reopen that thread and inspect the restored messages for the request. Open a fresh thread and verify the earlier request is absent.

Python `create_agent` and checkpoint interfaces checked 2026-12-14. Verify the installed release and hosting mode before applying them.
