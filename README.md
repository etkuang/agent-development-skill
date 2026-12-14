# Agent Development Skill · v3.0.1

[简体中文](README.zh-CN.md) · [Download the skill](https://github.com/etkuang/agent-development-skill/releases/download/v3.0.1/agent-development-v3.0.1.zip) · [Skill instructions](SKILL.md) · [MIT license](LICENSE)

Use this skill with Codex to plan, build and maintain an LLM agent. It helps you settle decisions that would otherwise be left to the implementer. The project keeps those decisions in small Markdown files under `plan/`, where both you and your coding assistant can find them again.

## Why I rebuilt it

I used [v2](https://github.com/etkuang/agent-development-skill/tree/8dcb6ff49680514ab65f2257ca0d8e721b7c7cba) to develop two agents. Its six Word documents were convenient to read in a design review. During coding, I needed to find one setting, follow its uses and review a small edit. A document named after a planning stage gave the coding assistant few clues about where to look.

I also found that a complete-looking plan could still leave the assistant guessing which framework to use, what value to pass to a service or when a setting should take effect. I would discover the mismatch after the code was written. Corrections got lost between sessions, and the code layout fell behind as features grew.

I wanted to catch those decisions while changing them still meant editing a few lines of a plan. That goal shaped v3.

## One answer can affect several plans

Suppose a developer says, “Users can change the language of review comments.” A useful next question is **“If a review is already running, should its remaining comments switch languages?”**

If the answer is “Start with the next review,” the assistant has enough information to propose a concrete design.

| Project file | Decision or consequence |
| --- | --- |
| [settings-dictionary.md](references/plans/settings-dictionary.md) | Define `feedback_language`, who can change it, when it takes effect and where the running task reads it. |
| [agent-workflow.md](references/plans/agent-workflow.md) | Identify the node that reads the value captured at the start of the review. Refer to the key where it is defined. |
| [frontend.md](references/plans/frontend.md) | If the project owns the control, explain when a change takes effect. |
| [agent-testing.md](references/plans/agent-testing.md) | Change the language during a review. Check the current review and the next one. |

Each fact has one home. If the developer later wants live changes, Codex can search for `feedback_language`, explain which entries need attention and propose edits for approval. The developer can change the behavior without reopening unrelated decisions.

## Project setup and change history in v3.0.1

Before the first planning question, the skill [initializes the project records](references/development/project-initialization.md). To set them up yourself, run this from the target project's root with Python 3.10+, replacing `<skill>` with the extracted skill directory.

```sh
python "<skill>/scripts/plan_review.py" . --init
```

```text
project/
├── AGENTS.md
├── CHANGELOG.md
└── plan/
    ├── planning-status.md
    ├── discussion-progress.md
    └── distilled-experiences.md
```

Setup adds [maintenance instructions](references/development/project-instructions.md) to the project’s `AGENTS.md`. It reuses an existing `agent.md` when there is no `AGENTS.md`. Existing instructions stay in place. Repeating the command skips the marked section and fills only missing records. The status table covers all 17 plans. Individual files appear as decisions are made. The experience file starts with a title and receives only confirmed reusable lessons.

The first implementation sets the baseline. For each later change, the assistant [records the time, the AI agent and what changed](references/development/implementation.md#record-subsequent-code-changes). The assistant maintains this history while using the skill. The command installs no background process.

## What changed in v3

- **Conversations follow the next decision.** [Nine discussion topics](references/planning-discussion-order.md) guide what to ask. [Seventeen plan specifications](SKILL.md#planning-guide-format) define what to save. A topic can update several files, and a file can grow throughout development. Ten plans apply to a full design and seven depend on the project.
- **Progress and approval are separate.** [Discussion progress](SKILL.md#discussion-progress) records where to resume. [Planning status](SKILL.md#planning-status-overview) tracks revisions, approval and skipped plans. Changing one definition triggers a review of its consumers. Unchanged files keep their approval.
- **Technical advice appears when relevant.** [Twenty-five guides](references/technical-guidance/index.md) cover situations such as parallel work, approval before an action and recovery after a tool call. [Framework selection](references/technical-guidance/patterns/framework-selection.md) starts with the simplest adequate approach, including a direct API call. Framework-specific material covers LangGraph and selected LangChain behavior.
- **Design review reaches the code.** Before implementation, [check for choices the coder would still have to guess](references/discussions/design-review.md). Define [file layout, naming and dependencies](references/plans/code-structure.md), then revisit boundaries when responsibilities change. The skill also guides [implementation](references/development/implementation.md) and [evaluation](references/development/evaluation.md).
- **Corrections have a destination.** [Project lessons](references/development/project-lessons.md) stay in the relevant plan, code, instructions or regression test. Confirmed lessons for future agents go into the project's `plan/distilled-experiences.md`. A maintainer can use that file in a separate, requested skill update. Ordinary project work never rewrites the installed skill.

## Get started

1. [Download v3.0.1](https://github.com/etkuang/agent-development-skill/releases/download/v3.0.1/agent-development-v3.0.1.zip) and extract the `agent-development/` folder into your assistant's skills directory. Keep `SKILL.md`, `references/` and `scripts/` together.
2. Open the project you want to build or change. Try one of these requests.

> Use $agent-development to plan a code review assistant. Start with the decisions that affect implementation. Ask one question at a time and stop before coding.

> Use $agent-development to review a change. Users want language edits to affect an active review. Find the affected plans and tests, then show me the proposed changes.

**Upgrading from v2.** Keep the original documents as a reference. For an existing project, start with the feature being changed. Bring the relevant decisions into `plan/`, compare them with the code and review the new revisions. The skill does not convert Word files or transfer earlier approvals automatically.

### Optional read-only review

From the target project, replace `<skill>` with the extracted directory. The [review command](scripts/plan_review.py) lists potential dependencies and text matches. Only `--init` writes files. The developer decides which changes to make.

```sh
python "<skill>/scripts/plan_review.py" . --changed settings-dictionary --term feedback_language
```

### Build and verify from source

Run in this repository with Python 3.10+.

```sh
python tools/build_release.py
python tests/verify_skill.py dist/agent-development-v3.0.1.zip
```

The offline checks validate local links, guide structure, plan examples, review behavior and the extracted package against the source.
