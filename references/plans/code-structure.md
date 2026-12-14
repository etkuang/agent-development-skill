## Purpose

Map the agent's responsibilities to the project paths that implement them. A developer or coding assistant should be able to locate an entry point, find the owner of a change and identify its tests.

## Filename

`code-structure`

## Creation Condition

Required.

## Update Conditions

Draft the initial layout during [design review](../discussions/design-review.md) before the first planned implementation. Check the affected area before and after a feature change. Revise the relevant entries when a key path, responsibility, naming convention or module dependency changes. An ordinary file addition within an established boundary needs no plan edit.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`, `logging`, `memory`, `frontend`, `agent-testing`, `deployment`, `operations`, `project-architecture`

## Content Requirements

Use the agreed responsibilities and the actual repository. Distinguish existing paths from proposed additions or moves. Preserve established entry points and conventions unless a change is agreed. The optional [component diagram](project-architecture.md) supplies context when available. This plan owns code locations and import rules. Leave runtime control flow in [agent-workflow](agent-workflow.md).

For a single script, the tree can have one entry, the conventions one short bullet and the dependency rule a statement that there are no internal module dependencies. Expand the plan only when the project gains meaningful boundaries.

## Format

### Deliverable 1 — Annotated project tree

**Format** — A fenced text tree rooted at the project directory. Annotate significant directories, entry points and key files with their responsibilities. Include the test location when known. Mark proposed paths individually or label the whole tree if all paths are proposed.

**Example** — Proposed layout for the [review_diff](agent-workflow.md#review_diff) task in a Python command-line project.

```text
.
├── review/
│   ├── cli.py             # Accept the diff and display comments
│   ├── workflow.py        # Run review_diff and select the next step
│   ├── comments.py        # Implement draft_review_comments
│   └── model_client.py    # Translate model requests and responses
└── tests/
    └── test_comments.py   # Check comments against a supplied diff
```

### Deliverable 2 — Naming and organization conventions

**Format** — A short list of project decisions. State how to name and place new code and tests. Cite the existing repository rule when it already defines the convention. Include a mapping when the planned identifier and code name differ.

**Example**

- Use short lowercase Python module names. Separate words with underscores when this improves readability.
- Keep related comment operations in `review/comments.py`. Use the workflow node ID as the function name, such as `draft_review_comments`.
- Place the corresponding tests under `tests/test_<module>.py`.

### Deliverable 3 — Module dependency rules

**Format** — A list of allowed and restricted dependencies, or a Mermaid diagram with an explicit arrow meaning. When drawing or revising the diagram, use the [module dependency and readability checks](../technical-guidance/patterns/mermaid-diagrams.md). Identify the public entry points and who owns an external adapter or shared contract when relevant.

**Example**

- `cli.py` imports `review_diff` from `workflow.py`. The workflow calls `draft_review_comments` from `comments.py`.
- Only `model_client.py` imports the model provider SDK. The workflow supplies its model call to `draft_review_comments` so tests can pass a local substitute.
- Keep the model client independent of the workflow and CLI. A provider response change stays in the client when its public result is unchanged.
