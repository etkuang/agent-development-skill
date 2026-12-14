# Run, compare and diagnose agent tests

Use this when asked to turn the [testing plan](../plans/agent-testing.md) into executable tests, run them or interpret outcomes. The plan holds the definitions. Reuse the project's runner and normal output location for actual results.

## Choose what to run

1. Find the task, cases, rubric rows, metrics and acceptance conditions affected by the change. When testing a component, include a representative full task if the behavior crosses its boundary. A change to a shared client or score rule may affect several tasks. Use project CI requirements for wider or release runs.
2. Select the agreed sample inputs and any required setup. If no count has been set, clarify the comparison only when it changes the conclusion. Distinguish success on the first attempt, success within a fixed number of attempts and success on every attempt. Use the agreed rule and record the attempt budget with the result. Keep internal retries inside the task's own run.
3. Use isolated data for operations with side effects. Stub a dependency or use an authorized test environment where a replay could otherwise repeat an external write. Identify what a stub cannot test. For a saved task, exercise the agreed pause, restart and continuation from the actual saved boundary when persistence is under test. Use a clean starting state for independent trials.
4. Identify the versions and settings that affect repeatability from the existing code, runner and inputs. To compare alternatives, hold the workload and scoring rules constant and state material differences. If a changed rubric makes earlier scores incomparable, rescore the earlier results where possible or rerun both versions.

## Score the evidence

Read the observable result required by the case, including a stored record or external state when it matters. For user-visible behavior, inspect the interface or the output actually delivered. Use the appropriate restricted test evidence for each check. If the needed evidence is absent, report which observation is missing. An agreed timeout or failed request counts according to its scoring rule.

For a subjective criterion, establish examples of how the developer distinguishes scores. When using an automated judge for a consequential decision, compare its verdicts against agreed examples including difficult distinctions and different valid answers. Show disagreements to the developer. Adjust the rule or judge and recheck before relying on it. Do not change a target just to fit an observed score.

Report the evaluated case and version, test command or method, actual count, result per criterion, calculated metric with units and the acceptance decision. Link existing output rather than maintaining a parallel report. If a failure is under investigation, relate it to the specific node and signal. For an execution that never took place, say what is pending.

## Decide what the results mean

- **Met** — Required observations are available and the agreed conditions are satisfied.
- **Missed** — An agreed disqualifying result occurred, or sufficient evidence shows that a required target was missed.
- **Inconclusive** — The available evidence cannot support a decision. Explain what is missing. A test harness failure can require rerunning a case rather than changing the agent.

For `stop_after_two_files`, ten runs with two different runs each missing one of the required checks give eight complete passes. Under the [example criteria](../plans/agent-testing.md#deliverable-4--acceptance-criteria), eight in ten misses the target. Eight successes in eight runs leave the result inconclusive.

A release decision also uses the project's [deployment procedure](../plans/deployment.md). When the developer needs to observe live behavior, use [operations](../plans/operations.md) to define an authorized sample, the actual signal and the action it supports. Reuse the same metric only when the live observations support its definition.

Further guidance on trials, multiple graders and checking real outcomes is available in [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).
