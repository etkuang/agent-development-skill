# When should a service change course?

Use when a release, shared dependency, queue or sustained operating condition affects multiple requests. One failed call uses [workflow recovery](workflow-retries-and-fallbacks.md). Looking up one past error belongs in [logging](../../plans/logging.md).

## Work from an observable decision

Find an existing signal and the action it supports. For a gradual release, compare similar requests on the candidate and the working version over the agreed window. Separate traffic changes from a change in outcomes. When reviewing sampled quality, choose the tasks, evidence and review effort to suit the decision. Verify an apparent regression on comparable cases.

If the project controls capacity, check what happens at the actual limit. Delayed usage reporting can support an alert without enforcing a hard cap. Identify the point that can stop or defer work, where pending jobs remain and the signal to resume. A quota on a single task belongs on that task's exit branch.

> “Roll this version out to the review team first.”

Check the existing deployment procedure and acceptance criteria. If the decision is open, ask “If paused reviews stop opening, should we stop expansion or restore the previous version immediately?” Suppose restoration is agreed. In [deployment](../../plans/deployment.md) identify the candidate group, observation window, failure signal, prior build and recovery check. Verify a paused review opens with its saved drafts. For a published capability also check discovery and an authorized representative call after restoration. Reconcile unresolved external effects separately.

Put recurring actions in [operations](../../plans/operations.md). Reuse existing metric and event identifiers. For an ongoing queue, verify new admissions follow the agreed rule during overload and resume only after recovery. Keep planned actions separate from authorization to execute them.

See Google's [canary release guidance](https://sre.google/workbook/canarying-releases/) and [service monitoring guidance](https://sre.google/sre-book/monitoring-distributed-systems/), checked 2026-12-14.
