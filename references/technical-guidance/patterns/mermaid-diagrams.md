# Draw and check a Mermaid diagram

Use this when drawing or revising a Mermaid diagram. Start with the question the reader needs to answer. Keep each arrow's meaning consistent throughout the diagram.

| View | What does an arrow mean? | Check against |
| --- | --- | --- |
| [Workflow](../../plans/agent-workflow.md) | The target runs next when the path is taken. | Executable node rows, decisions and exits |
| [Components](../../plans/project-architecture.md) | The sender passes the labeled request, result or event to the receiver. | Approved component responsibilities and exchanges |
| [Module dependencies](../../plans/code-structure.md) | State the rule beside the diagram, for example “A → B means A may import B.” | Project paths, public interfaces and allowed imports |

For example, a review API sends comment text to an exporter and receives a file. Those exchanges need two component arrows. If the API imports the exporter, the dependency diagram needs only the arrow from the API module to the exporter. Returning a file creates no reverse import.

## Show the next step

Use a solid arrow (`-->`) for an unconditional path. For a conditional path use a dashed arrow (`-.->`) and label it with the trigger, as in `a -. Approved .-> b`. Use rectangles for actions, diamonds for decisions and rounded shapes for start and finish. See Mermaid's [flowchart syntax](https://mermaid.js.org/syntax/flowchart.html) and [labeled dotted links](https://mermaid.js.org/syntax/flowchart.html#dotted-link-with-text), checked 2026-12-14.

> “Once the review finishes, show the comments or tell me the review found no issues.”

Assume the review has finished and `review_comments` contains the final list. If an empty list could also mean the review stopped early, first check the task's partial completion rule.

### `display_review`

```mermaid
flowchart TD
    start([Review complete]) --> check_findings{check_findings}
    check_findings -. Comments found .-> show_comments[show_comments]
    check_findings -. No comments .-> show_summary[show_summary]
    show_comments --> finish([Result displayed])
    show_summary --> finish
```

| Node name | Work and executor | Inputs read | Result or update |
| --- | --- | --- | --- |
| `check_findings` | Application code checks whether the list is empty. | `review_comments` | Choose the matching display path. |
| `show_comments` | The UI displays each comment beside its source line. | `review_comments` | The reviewer sees the findings. |
| `show_summary` | The UI displays a fixed message. | None | The reviewer sees “No issues found.” |

The start and finish markers describe boundaries. Only executable nodes need rows.

## Check the rendered result

1. Trace each outcome. In this example an empty list reaches only `show_summary`, and a list with one finding reaches only `show_comments`. Match every executable ID to its row. For a retry, trace both the return path and the exit when attempts run out.
2. Render at the intended reading width. Keep the main path centered and easy to follow from top to bottom. Give retries and error paths room to the side. In a component view, give the focal service room for incoming and outgoing labels.
3. Favor horizontal and vertical segments with short diagonals for clearance. Check that every arrowhead is distinct, each line is long enough to show its direction and each label sits beside the correct edge. If lines overlap or cross text or nodes, shorten labels or rearrange the branches and render again.
