# 智能体开发技能 · v3.0.1

[English](README.md) · [下载技能包](https://github.com/etkuang/agent-development-skill/releases/download/v3.0.1/agent-development-v3.0.1.zip) · [技能主文件](SKILL.md) · [MIT 许可](LICENSE)

这个技能帮助你和 Codex 一起规划、开发和维护智能体。它把会影响代码实现的决定写进项目根目录的 `plan/`，按用途拆成可搜索、可比较、可持续修改的 Markdown 文件。

## 为什么重做这个技能

我用 [v2](https://github.com/etkuang/agent-development-skill/tree/8dcb6ff49680514ab65f2257ca0d8e721b7c7cba) 开发了两个智能体。上一版把六个阶段的计划写成六份 Word 文档，集中审阅时很好读。但写代码时，我经常只想知道某个参数在哪里定义、哪些地方用了它、上次改了什么。按阶段命名的文件给不了编码助手多少线索，搜一个变量、改一行内容都很费劲。

返工的代价更大。计划看起来写完了，框架怎么选、服务要传哪些参数、设置什么时候生效，仍然留给了 AI 在写代码时猜。等我发现理解有偏差，往往已经得改好几个模块。开发中纠正过的错误，换个会话还可能再犯。功能越加越多，原来的目录和文件分工也逐渐跟不上了。

我希望把这些决定提前到改几行计划就能解决的时候。写完第一版代码以后，同一份计划还要能帮助下一次修改。

## 一次回答，怎样用到四份计划里

假设开发者说，“用户可以修改代码评审意见的语言。”这时最值得追问的可能是 **“如果有一轮评审已经开始了，剩下的意见要跟着换语言吗？”**

如果开发者回答“下一轮再生效”，Codex 就可以据此提出具体设计。

| 项目计划 | 这次回答影响的内容 |
| --- | --- |
| [设置字典](references/plans/settings-dictionary.md) | 定义 `feedback_language`，记录谁能改、何时生效、运行时从哪里读取。 |
| [工作流](references/plans/agent-workflow.md) | 标明哪个节点读取本轮开始时确定的值，引用设置字典中的键名。 |
| [前端](references/plans/frontend.md) | 如果项目自己提供设置入口，说明用户修改后会看到什么生效提示。 |
| [测试](references/plans/agent-testing.md) | 在评审中途切换语言，分别检查本轮剩余意见和下一轮意见。 |

每个事实只在一处定义。以后如果开发者希望改成立即生效，Codex 可以按 `feedback_language` 找到受影响的条目，解释哪些要调整，等开发者确认后再改。其他决定继续沿用。

## v3.0.1 新增项目初始化和变更记录

在第一次讨论规划之前，技能会先[初始化项目文件](references/development/project-initialization.md)。也可以在目标项目根目录手动执行下面的命令。需要 Python 3.10 或更高版本，将 `<skill>` 换成解压后的技能目录。

```sh
python "<skill>/scripts/plan_review.py" . --init
```

```text
项目根目录/
├── AGENTS.md
├── CHANGELOG.md
└── plan/
    ├── planning-status.md
    ├── discussion-progress.md
    └── distilled-experiences.md
```

初始化会在项目根目录的 `AGENTS.md` 里加入一段[维护说明](references/development/project-instructions.md)，让接手的编码助手知道该查哪些计划、如何更新状态、进度、经验和变更日志。已有单数 `agent.md` 且没有 `AGENTS.md` 时，沿用原文件。再次执行时会保留原有指令，已添加的说明也只保留一份。

初始化只创建缺失的记录文件。状态总览先列出 17 项计划，具体计划文件随讨论逐份建立。经验文件起初只有标题，确认可供其他智能体复用的经验才写进去。

第一版代码作为起点。此后，使用本技能的编码助手每完成一项改动，就在根目录[记录修改时间、实际动手的 AI 智能体和改动内容](references/development/implementation.md#record-subsequent-code-changes)。初始化命令不会安装后台监控程序。

## v3 改了什么

- **提问顺序和文件结构分开设计。** [9 个讨论主题](references/planning-discussion-order.md)帮助 Codex 选择下一个问题，[17 份计划规范](SKILL.md#planning-guide-format)决定答案记在哪里。一次讨论可以更新多份计划，同一份计划也会随开发持续补充。完整设计有 10 份必选计划，另 7 份按项目需要启用。
- **讨论进度和审批状态分开维护。** [进度记录](SKILL.md#discussion-progress)告诉下次会话从哪里继续。[状态总览](SKILL.md#planning-status-overview)集中记录版本审批、修改时间和哪些计划不适用。上游决定变动后，先复查受影响的条目，未修改的文件保留原审批。
- **技术指导按场景读取。** [25 篇指导](references/technical-guidance/index.md)覆盖并行汇总、操作审批、工具调用失败等具体问题。[框架选型](references/technical-guidance/patterns/framework-selection.md)优先选满足需求的最轻量方案，直接调用 API 也可以。框架实现指导目前覆盖 LangGraph 和部分 LangChain 用法。
- **把设计复查落实到代码。** [编码前复查](references/discussions/design-review.md)要找出实现者还得猜哪些决定。先规划[目录、命名和依赖关系](references/plans/code-structure.md)，功能扩展时再复查模块职责。技能也提供[开发与调试](references/development/implementation.md)和[测试评估](references/development/evaluation.md)指导。
- **纠正过的问题有地方可查。** [只适用于当前项目的经验](references/development/project-lessons.md)留在对应计划、代码、项目指令或回归测试里。明确希望以后开发其他智能体时沿用的做法，才写入项目的 `plan/distilled-experiences.md`。维护者以后可以指定这份文件来更新技能。日常项目开发不会自动改写已安装的技能。

## 开始使用

1. [下载 v3.0.1](https://github.com/etkuang/agent-development-skill/releases/download/v3.0.1/agent-development-v3.0.1.zip)，将解压得到的 `agent-development/` 文件夹放进编码助手的技能目录，保留 `SKILL.md`、`references/` 和 `scripts/` 的相对位置。
2. 打开目标项目，按当前任务发出请求。以下两种都可以直接使用。

> 使用 $agent-development 帮我规划一个代码评审智能体。先解决影响代码实现的决定，每次只问一个问题，暂时不要写代码。

> 使用 $agent-development 帮我评估一项修改。用户希望切换语言后，正在进行的评审立即使用新语言。请找出受影响的计划和测试，先让我看修改建议。

**从 v2 升级时**，保留原有文档供查阅。从本次要改的功能开始，把相关决定整理到 `plan/`，对照现有代码确认，再审阅新版计划。技能不会自动转换 Word 文件或继承原审批。

### 可选的只读复查

在目标项目根目录运行下面的命令，将 `<skill>` 换成解压后的技能目录。[复查命令](scripts/plan_review.py)列出可能的依赖和匹配位置，由开发者判断是否修改。只有使用 `--init` 参数时，脚本才会写入文件。

```sh
python "<skill>/scripts/plan_review.py" . --changed settings-dictionary --term feedback_language
```

### 从源码构建和验证

在本仓库根目录使用 Python 3.10 或更高版本运行。

```sh
python tools/build_release.py
python tests/verify_skill.py dist/agent-development-v3.0.1.zip
```

离线检查覆盖本地链接、指导文件结构、计划示例、复查脚本行为，以及解压后的技能包与源码是否一致。
