# Choose the lightest implementation that fits

Use this when a task needs an implementation choice or a new requirement changes what the current runtime must do. Check the existing code, confirmed platforms and task boundaries first. Skip a fresh comparison when the current implementation already meets the need.

## What would the extra dependency do?

Start with ordinary code and a direct model API call where judgment or generation is needed. Keep fixed steps, simple `if` branches and straightforward retries in code. Compare alternatives only for a concrete gap, including the work of integrating, testing and operating them. See [Anthropic's guidance on choosing a workflow](https://www.anthropic.com/research/building-effective-agents).

| What the task needs | What to compare |
| --- | --- |
| Several features reuse the same sequence of model calls and transformations | Compare ordinary functions with [LangChain composition](https://reference.langchain.com/python/langchain-core/runnables/base/RunnableSequence). Choose a chain when shared interfaces simplify composing or swapping those steps. |
| Code must coordinate several branches, join parallel results, repeat work with shared state or resume at an agreed boundary | Compare the existing runtime with [LangGraph workflows](https://docs.langchain.com/oss/python/langgraph/workflows-agents). Favor an explicit graph when tracking those transitions by hand is more work. Verify persistence against the actual backend. |
| Each new observation can change what to investigate next, and useful paths cannot be enumerated in advance | Consider a bounded model-directed loop for that part of the task. Keep predictable steps outside it. |

## Bound an open-ended investigation

Let the model choose among permitted actions. Have code enforce tool scope, any required approvals and a stopping limit. Define what counts as completion or progress and what the user receives when the loop stalls or reaches the limit.

Compare a small loop in the existing application with adapting [DeepSeek Harness (DSH)](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/core/agent-loop/README.md) only if its tool dispatch, cancellation or saved sessions would replace work the project needs. Weigh that saving against integrating its host, tool registry and session storage. Check that the project can still enforce its action limits and stop conditions. Keep the small loop if it meets those needs with less work.

## Try a representative request

> “Read a support ticket, find the relevant records and draft a reply.”

If the lookup rule is unclear, ask “Which records should we look up after reading the ticket?” Suppose the answer is “Always fetch the order by ID.” Recommend one lookup in code followed by a direct model call. If confirmed, record `Reply drafting` and `Direct model API` in [frameworks and runtime](../../plans/frameworks-and-runtime.md). Put any agreed version after the name.

If instead each result may reveal another lead, agree on the permitted lookups and exit paths in the [workflow](../../plans/agent-workflow.md). Reference any adjustable limit by its [settings key](../../plans/settings-dictionary.md). Test a case where the first record suffices and one where repeated lookups add nothing. Verify the latter stops at the agreed boundary and reports the agreed partial outcome.

For a selected Python LangChain agent, open [agent checkpoints](../frameworks/langchain/agents.md) only when thread continuity affects implementation. Sources checked 2026-12-14. Verify the selected release before relying on a specific interface.
