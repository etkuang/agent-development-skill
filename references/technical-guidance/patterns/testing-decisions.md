# What counts as one success?

Use when repeat runs disagree, several checks must hold together or acceptability needs judgment. A deterministic check of a single known value can go directly in the [test plan](../../plans/agent-testing.md).

## Match the evidence to the claim

Check what the runner observes. For “sent” inspect the resulting record or receipt. Score a particular step only when the task requires that action. Prefer an exact check for a deterministic fact. For judgment, use examples at the boundary and include valid alternative answers. Compare a proposed judge with agreed human judgments on examples held out of calibration. Investigate disagreements before treating the score as decisive.

> “At least 90% of interrupted reviews must report incomplete and keep completed drafts.”

The two checks apply to one review. Give each a rubric row. Count a run as successful only when both pass. If ten runs each have evidence and different runs miss each check, eight succeed. Separate 90% scores for the two criteria would hide that failure.

If “succeeds after three tries” remains ambiguous, ask “Does any of three attempts need to succeed, or must all three succeed?” Hold the budget and starting conditions fixed. Count groups that meet the rule over tested groups. Keep internal retries within their run. A smaller sample than required leaves evidence incomplete. Do not assume independent trials when state carries over.

For a routing cutoff use examples around the boundary with their expected destinations. For a cost or speed change compare the same workload and outcomes, including extra calls and the actual denominator. A cached prefix may still incur a model call. Verify observations under the selected version's pricing. Write the calculation and acceptance condition separately, then [execute and verify](../../development/evaluation.md).

Method reference, checked 2026-12-14 — [Anthropic on agent trials, graders and outcomes](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).
