## Purpose

Decide how the project will package, start, update and recover the agent when delivery needs project-specific work.

## Filename

`deployment`

## Creation Condition

The project must package or distribute a client, run a service, configure shared capacity or control a rollout beyond its existing development environment.

## Update Conditions

Revisit when delivery targets, launch, configuration, capacity, build, evidence, rollout or recovery decisions change.

**Reference plans** — `task-scope`, `function-contracts`, `frameworks-and-runtime`, `tools-and-services`, `role-permissions`, `settings-dictionary`, `runtime-data-dictionary`, `agent-workflow`, `data-storage`, `logging`, `memory`, `frontend`, `agent-testing`

## Content Requirements

Reference platform selections, setting keys, storage and [test criteria](agent-testing.md). Identify the source of a secret by name only. Distinguish proposed limits from observed capacity. Record only project-specific work. An agreed procedure does not authorize its execution.

## Format

### Deliverable 1 — Delivery and startup

**Format** — A list with one entry per component the project delivers.

**Content and requirements** — Identify the artifact or entry point and the target environment. Give the project command or platform action, its required settings, the other components it needs and the observable sign that startup worked. Use commands verified from the repository when available. For new code, label a proposed entry point as such. Include only applicable connection, capacity, queue and shutdown choices. When a platform supplies a behavior, reference that choice.

**Example** — The review API runs on the agreed backend host and listens on `review_port`. The web client uses `review_api_url`. The launch check sends a small local review fixture and confirms that the client can display the returned file and line reference. The framework version stays in the shared platform plan.

### Deliverable 2 — Release and recovery

**Format** — A short ordered list of actions for the selected delivery method.

**Content and requirements** — Identify the version to deliver, applicable acceptance checks, how to expose it, what would stop the change, how to restore the last working version and which observation confirms recovery. Reference existing build and test records. If a change affects a saved task, agree how an in-flight task can finish or resume. If calls can have external effects, reuse the workflow's outcome check before any repeat.

For an incremental rollout, name the initial audience, the observation window and the signal for expansion or reversal. Reference a comparison or recovery test in the testing plan when it changes the release decision. A single install can use one verification and one restoration step.

**Example** — For a limited release to a review team, verify the approved interruption criterion on the candidate build. If the agreed stop condition occurs, stop expansion, restore the previous API build and check that a known paused review still opens with its drafts. [Canary release guidance](https://sre.google/workbook/canarying-releases/)
