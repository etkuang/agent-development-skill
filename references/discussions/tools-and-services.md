## Objective

Agree on callable interfaces and any role-specific limits for the current tasks.

## Required Context

Read the affected task contracts. Check wrappers, service definitions and platform constraints for named calls. Defer unrelated platform choices.

## Discussion Procedure

1. Ask the developer, “Which tools and services, if any, should the model be able to call for the current tasks?” Include tools implemented inside the project as well as services provided by others. If the developer confirms there are none, record that answer and skip interface questions. Still check the role condition below.
2. For each named entry, identify the task it serves and confirm its type with the developer based on how the project calls it. Common types are custom function tools, MCP services, CLI tools, A2A agents and subworkflows. If an entry uses another interface, confirm its actual type.
3. Once the types are confirmed, discuss each listed entry in turn. In the inventory specification, read only the common instructions and the matching deliverable heading. Check that the selected interface supports the task's inputs, results and platform constraints. For a gap, compare viable alternatives on the missing capability and confirm the choice. Use only the prompts below that apply to its type and operation. Fill in known details from the project's interface and documentation. Use the [parameter guidance](../development/implementation.md#settle-parameters-before-writing-code) to identify material choices for the selected version, then ask only about decisions the developer still needs to settle.

   - **Custom function tools** — What name and description should the model see? Which arguments, if any, should the model supply, and what values may it pass? Which values come from the runtime? What operation should run, what result should the caller receive, and which external records or runtime fields change, if any?
   - **MCP services** — Which server will the project use and how will the client start or reach it? After checking what the server offers, which tools, resources or prompts does the project need? For each one, where will its arguments come from, which results will the task use, and what external data will the operation change?
   - **CLI tools** — Which command performs the operation for this task? Which arguments are fixed, and where do the remaining arguments, files or standard input come from? Which output or external change does the task use, and which exit codes distinguish its outcomes? Does the command need particular launch settings?
   - **A2A agents** — What goal will the project delegate to which remote agent? Which interface on its Agent Card can the caller use? What instruction and data will it send, how will it recognize completion, and which result will it use? If another exchange is needed, how will the caller get updates or supply the missing input?
   - **Subworkflows** — Which task uses the child workflow, what operation does it delegate, and which entry point will it call? Which parent values supply the child's inputs? What lets the parent continue, and where does it use each returned value or shared state update?
   - **Other interfaces** — Which inputs, settings and results does the project need to agree on for this interface?
   - For a retrieval tool or service, agree on the relevant implementation details of the chosen lookup, including how to compress its results if that is needed. Keep those choices in its entry.
   - When an earlier result could satisfy another lookup, see [reuse](../technical-guidance/patterns/retrieval-reuse.md). If completion outlives the call, check [asynchronous results](../technical-guidance/patterns/asynchronous-results.md). For submitted commands or programs clarify execution and permitted resources only when these affect the task. For Python LangGraph tool bindings consult [tools](../technical-guidance/frameworks/langgraph/tools.md).

4. After the inventory, check for [resources the project manages](../technical-guidance/patterns/tool-lifecycle.md). Check which calls may safely repeat. For failures or an uncertain outcome see [retries and fallbacks](../technical-guidance/patterns/workflow-retries-and-fallbacks.md). Ask only about consequential gaps. Leave next-node routing to workflow design.
5. With at least two user roles, ask once whether the signed-in role changes available calls, parameters or permitted values. Let the developer describe the differences. Reuse known answers.

## Plan Updates

Use [tools-and-services](../plans/tools-and-services.md) even for no calls. Use [role-permissions](../plans/role-permissions.md) only for the role condition. Put confirmed technologies in [frameworks-and-runtime](../plans/frameworks-and-runtime.md). Carry adjustable values and runtime inputs into [data design](data-design.md).

## Completion Criteria

Each needed call has an agreed source of input and a usable outcome or a specific open decision. Resolve gaps that prevent defining data. Return to a deferred interface when its consuming step is clear.
