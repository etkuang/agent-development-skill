## Purpose

This plan establishes which tools and services the model can call for the current tasks and how the project will invoke each one.

## Filename

`tools-and-services`

## Creation Condition

Required.

## Update Conditions

Revisit a callable when the inventory, version, interface, effects, ownership, result reuse or safe retry decision changes. Recheck platform compatibility.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`

## Content Requirements

Define each entry point once across tasks. Classify a custom function wrapping an SDK by its exposed interface. Name the SDK in implementation. Preserve decision-relevant lifecycle and retry behavior in the entry. A node owns the next step after a failed call.

## Format

Write one table per confirmed integration type with at least one entry. Include only those tables and their headings in the project plan. If the developer confirms an empty list, the entire plan is one sentence recording that the model has no tools or services to call for the current tasks.

In each table, **Tasks and purpose** uses the exact task identifiers from `task-scope` and describes the operation each current task needs. The examples below use task identifiers from their respective projects. Include the implementation version when it affects the call.

Record the agreed lifecycle in the affected entry. Use **Implementation and effects** for a custom function, **Connection settings** for an MCP client, **Launch settings** for a CLI process, **Completion** for an A2A task or **Parent continuation** for a subworkflow. If several tools share a resource, describe its lifecycle once and refer to that entry from the others. Carry the decision into workflow planning.

For a lookup, record source details only when the developer volunteers them during design. Put the source, how the tool reads it (for example, live or from a snapshot), and any stated coverage or freshness needs in the existing operation description. Include any source fields the developer wants returned, such as a snapshot date, in the existing result description.

Record the developer's choice about reusing retrieval results in that lookup's operation description. If they choose reuse, specify when the tool may return the earlier result and when it must fetch a fresh one. For example, the developer might allow reuse within a session for the same query and handbook version, with a fresh lookup when either changes. Carry the choice into [data storage planning](data-storage.md) for any results the project will keep.

For an entry that executes model- or user-supplied code or commands, use an **Execution environment** column to record where it runs, the isolation between tasks or users, and the allowed filesystem and network access. Add this column to the applicable table when needed. If the project uses another interface directly, such as a platform-hosted tool or a prebuilt connector, agree on the columns for that type with the developer.

### Deliverable 1 — Custom function tools

**Format** — A table with one row per function exposed to the model and six basic columns. Add **Runtime inputs** when at least one function needs data from the runtime. Add **State updates** when at least one function changes application state used by later steps. Leave an optional cell empty for functions to which it does not apply.

**Content and requirements** — Describe the interface the model sees and the behavior the developer must implement.

- **Tool name** gives the exact name the model uses in a tool call.
- **Tasks and purpose** names the current project tasks that need this function and why they use it.
- **Tool description** gives the text shown to the model explaining what the function does and when to call it.
- **Model-supplied parameters** describes the function's own arguments. A function can have zero, one or several. For each argument, give its name, meaning, type, whether it is required, and any default. Where relevant, give allowed values, units or ranges. For an array, describe its elements. For an object, describe its fields. Write `None` if the model calls the tool with an empty argument object (`{}`).
- **Runtime inputs** names each value the application or framework provides and its source, such as the active document ID from graph state or the current user ID from session context. Use the project's runtime data dictionary names when available.
- **Implementation and effects** identifies the callable to implement or reuse and the operation it performs. Identify any external API or SDK operation it uses and any file or external record it creates or changes.
- **Tool result** describes what the caller receives. Give the type and meaning, the fields of a structured result, or the acknowledgment or file reference returned by an action.
- **State updates** names the runtime fields the tool writes for later steps and how it sets their new values. Use the project's runtime data dictionary names when available.

**Examples**

| Tool name | Tasks and purpose | Tool description | Model-supplied parameters | Runtime inputs | Implementation and effects | Tool result | State updates |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `get_draft_title` | [review_draft](task-scope.md) — Identify the open document. | Read the title of the draft open in this session. | `None` | `active_draft_id` from graph state. | Call `draft_repository.get_title` with the active draft ID. | The draft title (string). | |
| `export_draft` | [deliver_draft](task-scope.md) — Provide a downloadable copy. | Export the open draft in the requested format. | `file_format` (string, required) selects `pdf` or `docx`. `include_notes` (boolean, optional, default `false`) includes reviewer notes when true. | `active_draft_id` from graph state. | Call `draft_exporter.render` and write the generated file to project storage. | An object with `download_url` (string) for the generated file. | |
| `set_draft_language` | [draft_document](task-scope.md) — Set the language for subsequent drafting steps. | Switch the drafting language for this run. | `language` (string, required) selects `en` or `zh`. | Tool call ID from the runtime to identify the acknowledgment. | Implement `set_draft_language` to apply the selected language to the current run. | A tool message confirming the selected language. | Set `draft_language` to `language`. |

### Deliverable 2 — MCP services

**Format** — A table with one row per configured MCP server. When a row covers several tools or other capabilities, label their inputs and results with the corresponding capability names.

**Content and requirements** — For an existing server, use its published interface or documentation to fill in known details. The client can discover tool names, descriptions and input schemas through `tools/list`. Some tools also publish an `outputSchema`. Confirm the project's choice of capabilities, argument sources and use of results with the developer. For a server the project will build, agree on the names, input types, required arguments, defaults and results for the selected capabilities. Consulted 2026-12-10. [MCP 2026-07-28 tool specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) and [transport specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

- **Server** gives its name in the client configuration and identifies the package, hosted service or project component behind it. Include a version when the integration depends on it.
- **Tasks and purpose** names the current tasks and the operation each needs from this server.
- **Transport** names the transport supported by this deployment that the client will use, such as `stdio` or Streamable HTTP.
- **Connection settings** gives the executable and ordered startup arguments for `stdio`. Include a working directory or launch settings when the server requires them. For Streamable HTTP, give the full MCP endpoint URL. If the connection requires authentication, record the method in this cell.
- **Selected capabilities** lists the exact names of the tools the project will call. For a resource the project reads, give its URI or URI template. For a prompt the project retrieves, give its published name.
- **Argument mapping** maps each argument the project uses, including any URI template variable, to its source. Name the model-supplied value, runtime field, configuration setting or fixed value. Record a server default when the project relies on it. For a tool or prompt with no arguments, write `None`. For a resource at a fixed URI, identify that URI as fixed.
- **Results and effects** gives the content or result fields the task uses and what it uses them for. For a write, identify the external record or file changed and the acknowledgment or identifier the project needs.

**Examples**

| Server | Tasks and purpose | Transport | Connection settings | Selected capabilities | Argument mapping | Results and effects |
| --- | --- | --- | --- | --- | --- | --- |
| `helpdesk` (project module `helpdesk_mcp`) | [review_ticket](task-scope.md) — Read the ticket and add a follow-up comment. | `stdio` | Executable `python` with arguments `-m`, `helpdesk_mcp`, run from the project root. | Tools `get_ticket` and `add_comment`. | Both tools take `ticket_id` from the runtime field `active_ticket_id`. For `add_comment`, the model supplies the comment text in `body`. | `get_ticket` returns the live record's `status` for the ticket summary. `add_comment` appends the text to the ticket and returns `comment_id` for the confirmation. |
| `handbook` (hosted staff handbook service) | [explain_leave_policy](task-scope.md) — Read the published handbook to answer a policy question. | Streamable HTTP | Endpoint `https://handbook.example.org/mcp` using the service's OAuth flow. | Resource `handbook://policies/leave`. | Fixed URI with no arguments. | Read the Markdown policy text to answer the question. |

### Deliverable 3 — CLI tools

**Format** — A table with one row per distinct command the project will invoke. Give subcommands with different operations their own rows. Reuse a row when several tasks call the same command in the same way. Use the five basic columns below and add either optional column when at least one row needs it.

**Content and requirements** — Use the selected tool's command reference or built-in help to establish its syntax, output formats and exit codes. Record which operation the project needs, how the application will supply its inputs and which outcomes it will use.

- **Command** names the executable and any subcommand or script entry point. Give the path or version when the project depends on a particular installation.
- **Tasks and purpose** names the current tasks and the operation the command performs for each.
- **Arguments and input** lists flags, their values and positional arguments in the order passed. Give fixed values explicitly. For each variable value, name its source, such as a model choice, runtime field or project setting, and any required format or allowed values. State when the caller includes an optional argument or relies on a default. For a file or standard input, give its source and format.
- **Output and effects** identifies what the caller reads from standard output, standard error or a file. Give its format, the fields or file path the task uses, and any change to files or external records. If the task uses only the exit status, say so here.
- **Exit status** gives the meaning of each exit code the caller needs to distinguish, including codes for expected task outcomes and codes treated as failure.
- **Launch settings** (optional) gives the working directory, required configuration or environment settings, or noninteractive mode when the call depends on them.
- **Execution environment** (optional) applies when the command executes code or commands supplied by a user or model. Record where they run, the agreed isolation between tasks or users, and the allowed filesystem and network access.

**Examples**

| Command | Tasks and purpose | Arguments and input | Output and effects | Exit status | Launch settings | Execution environment |
| --- | --- | --- | --- | --- | --- | --- |
| `git diff` | [summarize_changes](task-scope.md) — Read the patch between two commits. | Pass the fixed flag `--exit-code`, then the commit IDs from `base_commit` and `head_commit` in that order. | Read the patch text from standard output to summarize the changes. | `0` means the two commits have identical content. `1` means they differ and the patch is ready to use. Treat other codes as failure. | Run in the checked-out repository. | |
| `python` | [render_chart](task-scope.md) — Run a model-generated script on the uploaded CSV. | Pass the generated `script_path`, the fixed `--output` flag and the task's `chart_path`. Send the uploaded UTF-8 CSV to the script through standard input. | The script writes a PNG to `chart_path`. Return that file as the chart. | The script returns `0` when the PNG is ready. A nonzero code marks the render as unsuccessful. | | One sandbox per task. Mount the generated script for reading and the task's results directory for writing. Disable network access. |

Git documents the two expected comparison results for `--exit-code`. Consulted 2026-12-10. [Git 2.52 git-diff manual](https://git-scm.com/docs/git-diff/2.52.0).

### Deliverable 4 — A2A agents

**Format** — A table with one row per remote agent called through A2A. Use six basic columns. Add **Follow-up** when at least one delegation needs another exchange. When several tasks use the same agent, identify each task in the request, completion and result cells where those details differ.

**Content and requirements** — Use the Agent Card to identify the agent's advertised skills, interfaces, authentication requirements, input and output media types, and update capabilities. Use the agent's documentation to check the behavior of the selected skill. Agree with the developer on the goal, message, completion condition and result their application will use. For an agent under development, agree on the interface its card will advertise. Consulted 2026-12-10. [A2A v1.0.1 specification](https://a2a-protocol.org/v1.0.1/specification/) and [Life of a Task](https://a2a-protocol.org/v1.0.1/topics/life-of-a-task/).

- **Remote agent** gives the name the project uses for the agent and identifies the service or deployment it refers to.
- **Tasks and purpose** names each current project task and the goal delegated to the remote agent. Record a matching advertised skill by name or ID when it helps identify the capability.
- **Agent Card and endpoint** gives the card URL or registry entry, then the selected interface's A2A protocol version, binding and service endpoint. Include the authentication method when the service requires it.
- **Request** gives the instruction and the source of each text, structured data or file part. For a file, specify whether the caller sends its contents or a URI the remote agent can read. Include media types when the choice affects the exchange.
- **Completion** states whether the remote agent may return a direct `Message`, a `Task` or either. Record what counts as success for each applicable response. For a `Task`, distinguish successful completion, which can occur in the first reply, from work in progress, a request for input or an unsuccessful outcome such as failure or cancellation.
- **Result** identifies the reply part or task artifact the caller consumes, its format or required fields, and how the project uses it.
- **Follow-up** (optional) specifies how the caller continues an exchange. For an unfinished task, use the returned task ID and choose polling, streaming or push notifications according to the capabilities the agent supports. For push notifications, identify the receiving callback. If the task requests more input, identify its source and send it with the same `taskId` and `contextId`. For a conversation that continues through direct messages, use the `contextId` to keep the exchanges together.

**Examples**

| Remote agent | Tasks and purpose | Agent Card and endpoint | Request | Completion | Result | Follow-up |
| --- | --- | --- | --- | --- | --- | --- |
| `title-translator` (editorial translation service) | [localize_draft](task-scope.md) — Translate the title using the `translate_title` skill. | Registry entry `title-translator` advertises A2A 1.0 over JSON-RPC at `https://translate.example.org/a2a`. | Ask it to translate the current `draft_title` into the language selected in `target_language`. Send both as text. | The service replies with a `Message` containing the translated title. | Use the reply's text part as the localized title. | |
| `report-agent` (report analysis service) | [summarize_report](task-scope.md) — Delegate the summary of a long PDF to the `summarize_pdf` skill. | Read the card at `https://reports.example.org/.well-known/agent-card.json`. Use A2A 1.0 over HTTP+JSON at `https://reports.example.org/a2a` with the advertised OAuth scheme. | Ask for a Markdown summary of the PDF. Send the accessible PDF URI from `report_uri` and the desired length from `summary_length`. | The service returns a `Task`. Use the summary once the task is completed and the `summary` artifact is available. | Read the `text/markdown` part of `summary` as the report summary. | Poll by the returned task ID. If the agent asks which pages to cover, send the user's page selection with the same `taskId` and `contextId`. |

### Deliverable 5 — Subworkflows

**Format** — A table with five basic columns and one row per callable subworkflow. When several parent tasks use the same entry point, list it once and label any differences in inputs, completion conditions or outputs by task.

**Content and requirements** — For an existing child workflow, inspect its entry point, declared inputs, outputs and supported ways of starting a run. For a planned child, agree on the callable interface before implementation. Confirm how the parent will use that interface. Use the project's runtime data dictionary names when available. The child workflow's own definition describes its internal steps.

- **Workflow reference** identifies the entry point the parent calls, such as a module and callable name or a platform workflow ID. Include the version when the parent selects a specific version.
- **Tasks and purpose** names each current parent task and the operation it delegates to this child.
- **Input mapping** pairs each child input with its source in the parent, a setting or a fixed value. Give types, formats, conversions or defaults when they affect the call. If the child reads shared state, name the fields it reads here.
- **Parent continuation** states what lets the parent proceed, such as a successful return or acknowledgment that a background run has started. If a later step needs that run's result, identify the completion signal and how the caller matches it to the run. Include a pause or failure signal when it changes whether the parent can continue.
- **Return mapping** pairs each child output the parent uses with its destination field or use. Identify the format of a returned file or reference when relevant. For shared state, name the fields the child updates and the change the parent sees. If the child only performs an action, record its effect and whether the caller expects an acknowledgment.

**Examples**

| Workflow reference | Tasks and purpose | Input mapping | Parent continuation | Return mapping |
| --- | --- | --- | --- | --- |
| `render_report_pdf` in the project's `reports.workflows` module | [export_report](task-scope.md) — Render the approved report as a PDF. | Pass the parent's `report_markdown` as the child's `markdown` input (Markdown text). | Wait for a successful render before offering the download. | Assign the child's `pdf_path` to the parent's `download_path`. |
| `render_cover_preview` in the project workflow registry | [prepare_report_page](task-scope.md) — Render the cover while the parent prepares the page metadata. | Pass the parent's `report_id` as the child's `document_id`. | Continue preparing metadata once the child returns a `run_id`. Add the preview after a `preview_ready` event for that run. | Map the initial `run_id` to `preview_run_id`. On completion, map the event's `image_uri` to `cover_image_uri`. |
