# Transfer an in-scope task to a person

Use this when a person takes over and continues the work. If the person only permits the agent to act, see [action approval](action-approval.md). A request outside the agreed service may instead need an [out-of-scope response](out-of-scope-routing.md).

## Trace the transfer

1. Identify the event that changes who handles the task. Label that branch on the [workflow flowchart](../../plans/agent-workflow.md). Name the person, team or role on the handoff node.
2. Trace the actual channel from the [service entry](../../plans/tools-and-services.md) and the integration code. A signal asking the application to initiate a transfer can still require a separate call to assign a ticket or connect a live chat. Identify which operation actually transfers the work.
3. Map only the information the developer allows to the receiving system's fields. Use existing runtime keys for the node inputs. Record the permitted information and agreed notice in the node description or alongside it.
4. Match the notice to the strongest event the integration can confirm. A successful submission may precede a queue receipt. Even when a queue confirms receipt, a specialist may still be unassigned. Show that someone has taken the task only after a confirmed acceptance.

## Work through a support request

> “When the customer requests a person, send the ticket to support and show that they are waiting.”

The trigger, destination and notice are clear. Check what the ticket service reports. If the allowed fields are still open, ask “Which ticket details may the specialist receive?” Suppose the answer is the ticket ID and issue summary. Record `ticket_id` and `issue_summary` as the inputs of `queue_ticket`.

```mermaid
flowchart TD
    handle_ticket -. Customer requests a person .-> queue_ticket["queue_ticket<br/>Send ticket ID and summary to support"]
    queue_ticket -. Queue confirms receipt .-> show_waiting_status["show_waiting_status<br/>Show 'Waiting for a support specialist' in chat"]
```

Where the project owns the interface, reference that waiting state in the [frontend plan](../../plans/frontend.md). If an agreed response deadline can expire without anyone accepting, clarify the next action only if it is missing. Use [operations](../../plans/operations.md) for ongoing queue monitoring only when required.

Simulate receipt without acceptance. Check that only the agreed fields reached support and that chat still shows the waiting message. If the service has no acceptance event, keep the last confirmed status.
