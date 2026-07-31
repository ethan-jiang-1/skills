# A

**全装。但不是一口气装完——按工作流顺序装，装一组用一组。**

全装的 context 开销很小（model-invoked 只有 9 个，~900 tokens），不用担心。真正重要的是**理解它们怎么串成一条完整的开发流水线**，而不仅仅是有一堆散装的 slash command。

## 安装顺序（按工作流）

### Step 1：基础设施（1 个，必须先装）

```bash
cp -r skills/engineering/setup-matt-pocock-skills ~/.claude/skills/setup-matt-pocock-skills
```

然后**立刻跑一次**：`/setup-matt-pocock-skills`。它会配置 issue tracker、triage labels、domain docs 布局。后续的 `to-spec`、`to-tickets`、`wayfinder`、`triage`、`code-review` 都依赖它产出的配置文件。不跑这一步，后面几个 skill 跑不起来。

### Step 2：主流程 —— idea → ship（9 个）

```bash
cp -r skills/productivity/grilling ~/.claude/skills/grilling
cp -r skills/engineering/grill-with-docs ~/.claude/skills/grill-with-docs
cp -r skills/engineering/domain-modeling ~/.claude/skills/domain-modeling
cp -r skills/engineering/to-spec ~/.claude/skills/to-spec
cp -r skills/engineering/to-tickets ~/.claude/skills/to-tickets
cp -r skills/engineering/wayfinder ~/.claude/skills/wayfinder
cp -r skills/engineering/implement ~/.claude/skills/implement
cp -r skills/engineering/tdd ~/.claude/skills/tdd
cp -r skills/engineering/code-review ~/.claude/skills/code-review
```

这是 `ask-matt` 定义的主流程：面试想法(`grill-with-docs`)→ 产出 spec(`to-spec`)→ 拆 tickets(`to-tickets`)→ 逐个构建(`implement` 驱动 `tdd` + `code-review`)。`domain-modeling` 在面试过程中维护 CONTEXT.md 和 ADR。`wayfinder` 是主流程旁的大型工作导航框架——一个 session 装不下的绿场项目先进 `wayfinder` 画地图，map 清晰后 hand off 回 `to-spec`。

### Step 3：匝道 —— 处理外部输入（2 个）

```bash
cp -r skills/engineering/triage ~/.claude/skills/triage
cp -r skills/engineering/diagnosing-bugs ~/.claude/skills/diagnosing-bugs
```

不是所有工作都从 idea 开始。bug report 和外部 PR 从 `triage` 进入，难 bug 从 `diagnosing-bugs` 进入。两个匝道最终都汇入主流程的 `implement`。

### Step 4：代码健康 + 词汇层（3 个）

```bash
cp -r skills/engineering/improve-codebase-architecture ~/.claude/skills/improve-codebase-architecture
cp -r skills/engineering/codebase-design ~/.claude/skills/codebase-design
cp -r skills/engineering/prototype ~/.claude/skills/prototype
```

有空闲时跑 `improve-codebase-architecture` 扫描 deepening 机会，产出的 idea 重新进入主流程的 `grill-with-docs`。`codebase-design` 提供深模块设计词汇。`prototype` 在主流程中作为可选旁路——碰到需要跑起来才能回答的问题时用。

### Step 5：独立工具 + 路由（5 个）

```bash
cp -r skills/productivity/grill-me ~/.claude/skills/grill-me
cp -r skills/productivity/handoff ~/.claude/skills/handoff
cp -r skills/engineering/research ~/.claude/skills/research
cp -r skills/engineering/resolving-merge-conflicts ~/.claude/skills/resolving-merge-conflicts
cp -r skills/engineering/ask-matt ~/.claude/skills/ask-matt
```

`grill-me` 和 `handoff` 是跨 session 工具。`research` 后台调研。`resolving-merge-conflicts` 处理合并。`ask-matt` 是总路由——任何时候不知道该走哪个 skill，输入 `/ask-matt`。

## 总计：20 个 skill

工程/产品 skill 全装了。没装的只有：`teach`（学新东西）、`writing-great-skills`（写 skill 的元技能）——这两个和日常软件开发不直接相关，需要时装。

> **另一个选项**：Claude Code 用户可以直接 `claude plugins install mattpocock-skills` 装整包（22 个全装、自动更新）。本方案的价值在于按工作流顺序理解这 20 个怎么串起来——即使最后用插件，这个理解也成立。
