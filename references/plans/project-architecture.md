## Purpose

The project architecture overview brings the components, responsibilities and connections defined in approved project plans into one diagram. Keep file locations and import rules in [code-structure](code-structure.md).

## Filename

`project-architecture`

## Creation Condition

A current task spans multiple components and developers need a shared view of their responsibilities or what they exchange.

## Update Conditions

Recheck the affected components and edges when ownership, data exchange, hosting or an integration changes. Refresh the view after the changed sources are approved.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `role-permissions`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`, `logging`, `memory`, `frontend`, `deployment`, `operations`

## Content Requirements

Derive one view from approved contributing plans. Trace calls to workflow nodes, integrations to the inventory, stores and log destinations to their owning entries. Include only applicable UI, memory, hosting and operating components. Keep internal steps in the workflow. Resolve conflicting sources before reflecting their decisions here.

## Format

### Deliverable 1 — Component diagram

**Format** — A fenced Mermaid diagram followed by a short list of links to the contributing project plans. When drawing or revising it, use the [component arrow and readability checks](../technical-guidance/patterns/mermaid-diagrams.md).

**Content and requirements** — Give each node the component name and responsibility recorded in its source plan. Draw each documented connection from sender to receiver and label it with the request, result or event exchanged. Beside each source link, name the components or connections it explains.

**Example diagram** — The frontend plan specifies that the review UI sends selected comment IDs to the API and receives a file. The workflow for `export_draft_comments` specifies that the API loads the comment text and locations and passes them to the Markdown exporter, which returns the formatted document.

```mermaid
flowchart LR
    ui["Review UI (collects the selection)"]
    api["Review API (loads selected comments)"]
    exporter["Markdown exporter (formats the document)"]
    ui -->|Selected comment IDs| api
    api -->|Comment text and locations| exporter
    exporter -->|Markdown document| api
    api -->|File download| ui
```

- [Frontend](frontend.md) defines the selection and download.
- [Workflow](agent-workflow.md) describes the review API and Markdown exporter.
