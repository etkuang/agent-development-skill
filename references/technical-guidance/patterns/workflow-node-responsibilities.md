# Clarify the work at one node

Use this when the developer's walkthrough and existing decisions leave a detail that would change the code. If those sources already determine the executor, inputs and result, draft the node directly. For a choice between destinations or available actions, use [routing and tools](routing-and-tools.md).

## Identify what remains open

Start with the step the developer named. Compare its inputs with its expected result. For example, “generate” can mean filling a fixed template in application code or asking a model to draft new text. Explain the difference using this project's output. Ask only if the choice is still open.

- Reuse the exact English `snake_case` identifier from the [workflow flowchart](../../plans/agent-workflow.md) and keys from the [runtime dictionary](../../plans/runtime-data-dictionary.md). Branch destinations stay on the flowchart.
- In **Work and executor**, specify who does the work. Apply the agreed shared model-selection principle. When models are chosen individually, include the selected model here. Name a called tool using its [service entry](../../plans/tools-and-services.md).
- For a model step, distinguish the inputs used to prepare the call from the actual text or fields sent to the model. Describe what the next step needs back. Write the prompt and any response parser when implementing the node.
- In **Result or update**, name the effect or field key and say when and how it changes. Include corrections, expiry and removal when the design calls for them. A rule shared by the workflow needs repeating only where a step behaves differently.

When revising a workflow, inspect the current project's code first. In each affected node's **Work and executor** cell, state what to reuse, replace or add. Include the function name when verified. For example, if the existing export function is `render_markdown`, retain it for Markdown and add a CSV path for the requested export. Avoid guessing an existing function name.

## Work through a report

> “Once formatting and link checks finish, generate the review report.”

The two inputs and the wait condition are already clear. Look at the [output requirements](../../plans/function-contracts.md). If the method is still open, ask “Should the program place the existing findings under their headings verbatim, or would you like a model to write a conclusion from them as well?”

If the developer already chose original findings under fixed headings, their walkthrough supplies this row directly.

| Node name | Work and executor | Inputs read | Result or update |
| --- | --- | --- | --- |
| `write_report` | Application code fills the agreed Markdown template. | `formatting_findings`, `link_findings` | On rendering, set `report_text` to the completed Markdown report. |

Check a report with one finding of each kind. The headings should contain the original text. If the task also calls for a conclusion, specify what evidence the model receives and how the application includes the conclusion.

For Python LangGraph, see [runtime inputs and state updates](../frameworks/langgraph/runtime.md) when deciding how values reach the node.
