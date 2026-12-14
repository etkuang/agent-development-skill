# Approval before an action

Use this when an action must wait for a person's decision. A notification alone needs no approval node. If the person will finish the work, see [human handoff](human-handoff.md). When “someone needs to review it” is ambiguous, ask “Will they decide whether the agent can continue, or take over the task?”

## Place the decision

1. Locate the action that changes something outside the workflow. Composing an email can proceed while sending must wait.
2. Insert an approval node immediately before that action. Use the named approver and show the proposed action with the available details they need, such as the draft and recipient.
3. Leave the action unexecuted while the decision is pending. Reuse the agreed outcome for each choice. Ask only about a missing approver, a missing detail that changes what they see or a path that still has no destination.

## Work through a draft

> “Show the recipient and the draft to the sender. Send only if they agree.”

The sender and the approved path are clear. If no earlier decision covers rejection, ask “Where should the draft go if the sender rejects it?” Suppose they want to keep the draft and end the request.

```mermaid
flowchart TD
    prepare_email --> approve_email{"approve_email<br/>Sender approves sending?"}
    approve_email -. Approved .-> send_email
    approve_email -. Rejected .-> keep_draft
    send_email --> finish([Request complete])
    keep_draft --> finish
```

Put both paths on the [workflow flowchart](../../plans/agent-workflow.md). In the node descriptions, `approve_email` reads the recipient and draft and returns the decision. Only `send_email` invokes the sending tool. If the sender approves and a specialist then takes over, put the transfer on the approved path.

Check with a test mailbox. A pending decision leaves the mailbox empty. Rejection retains the draft. Approval sends the displayed draft to the selected recipient.

For a Python LangGraph workflow that must pause and resume, consult [resumable approval](../frameworks/langgraph/approval.md).
