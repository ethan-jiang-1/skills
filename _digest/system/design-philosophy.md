# 设计哲学

## 一句话

这个 skill 体系的根本追求是 **predictability（可预测性）**——agent 每次走同样的**流程**，而不是产出同样的结果。所有设计决策都从这条根上长出来。

## 根本美德：Predictability

来自 `writing-for-agents` 的第一段：

> "the same levers make each one predictable, since the agent takes the same _process_ every run rather than producing the same output."

一个 skill 的目标不是消除模型的创造力，而是让**行为路径**可预期。同样是 interview，每次问的问题会因为具体情况不同而不同——但每次都是"逐轮 frontier 访谈、❓/➡️ 固定格式、fact 自己查、decision 问用户"。流程不变，输出可变。

## 核心张力：Context Load vs Cognitive Load

来自 invocation 模型的二分法：

- Model-invoked → 模型记住 → 付出 context load（description 占窗口）
- User-invoked → 人记住 → 付出 cognitive load（人的记忆）

每个 skill 的设计起点都是这个选择。而这个体系给出的答案是：**偏向 user-invoked，只有模型真的需要自主触达（或被其他流程调用）时才 model-invoked。** 注意 `.agents/invocation.md` 的措辞相反：技术默认是 model-invoked（不写 `disable-model-invocation` 即可），"偏向 user-invoked"是这个仓库的取舍，不是机制默认。

这为 thin-wrapper 模式创造了适用场景——共享逻辑保留在可被其他 skill 触发的 model-invoked 引擎中，user-invoked wrapper 则提供一个不新增模型可见 description 的人类入口。

## 信息层级：Progressive Disclosure

不是所有内容都应该在 `SKILL.md` 里。内容越往下推，主路径越清楚，也越少加载无关 context；代价是材料更难被及时触达。这个张力是每个 skill 内容组织的核心：

```
SKILL.md body (skill 被调用时加载)
  └── disclosed reference (同 skill，按需加载)
       └── external reference (skill 系统外，按需加载)
```

推多少、推什么——这是写 skill 时最难的判断。

## Single Source of Truth

每个含义只存在于一个地方。改行为就是改一个地方。这是 `writing-for-agents` 的核心 pruning 原则。

例子：
- `grilling` 是面试逻辑的 single source of truth——`grill-me` 和 `grill-with-docs` 都不重复它。
- `SKILL-MECHANICS.md` 是 skill 写作侧的机制分支（frontmatter、invocation、router）；两套 harness 的身份同步规则（Claude 侧 `disable-model-invocation` 与 Codex 侧 `policy.allow_implicit_invocation`）以 [调用模型](./invocation-model.md) 为准——`writing-for-agents` 只指向它，不重复定义。

## Leading Words

利用模型预训练中已存在的紧凑概念（如 "lesson"、"red"、"tight"、"relentless"）来锚定行为。不是发明新词，而是激活已有的精确概念。

双重收益：
- 在 body 中锚定**执行**：agent 每次看到这个词触发同样的行为模式
- 在 description 中锚定**调用**：用户 prompt 中的词能更可靠地触发 skill

## 失败模式即设计约束

`writing-for-agents` 现在有七条失败模式，即七条设计约束（第 7 条 Cache 是 2026-08 #682 增补；记在 0002/0003 两条同步记录里）：

1. **Premature completion** → 每个步骤要有 checkable 的 completion criterion
2. **Duplication** → single source of truth
3. **Sediment** → 持续 pruning
4. **Sprawl** → progressive disclosure
5. **No-op** → 每句话都要通过"删掉它行为会变吗"的测试
6. **Negation** → 不靠禁止靠正向描述（被禁止的行为会被拉进 context 变得更可用——粉红大象效应）
7. **Cache** → 文档不应复述 agent 自己查得到的环境事实（`package.json` scripts、目录结构等）。Cache 是环境的副本，只在查询昂贵时才值它的负载。把环境能自曝的真相当作 single source of truth。

## 出发点：四个要修的失败模式

README 的 "Why These Skills Exist" 给出了这个体系被建造的四个动机——每个 skill 都对应解决其中之一：

1. **Agent didn't do what I want**（对齐失败）→ `grill-me` / `grill-with-docs`：先面试对齐再动手
2. **Agent is way too verbose**（话太多）→ 领域语言 / `domain-modeling`：让 agent 和领域专家说同一种语言
3. **The code doesn't work**（代码坏了）→ `tdd` / `diagnosing-bugs`：先写会失败的测试、建 tight feedback loop
4. **We built a ball of mud**（一坨泥球）→ `improve-codebase-architecture`：扫描并深化浅模块（`codebase-design` 提供"深模块"这套词汇）

## Bucket：领域、推广与生命周期

仓库的五个 bucket 不是一条单轴成熟度阶梯，而是同时表达三件事：

- **工作领域**：`engineering` 与 `productivity`
- **发布边界**：promoted（= `engineering` + `productivity`）与非 promoted——promoted 是发布与质量承诺的**状态**，不是一个目录
- **生命周期**：`in-progress` 与 `deprecated`（`personal` 已于 2026-08 整体删除，不再是 bucket）

`engineering` 和 `productivity` 都是 promoted，不存在谁比谁更成熟。一个 skill 从 `in-progress` 进入其中之一，才同时发生“生命周期毕业”和“归入工作领域”。promoted 是发布与质量承诺的边界，不代表其他目录中的 skill 在技术上不可运行。

## 范围治理：把“不做”也写成可引用文件

2026-10（v1.3.2，PR #1179）上游第一次建立治理层。`SCOPE.md` 给提案立了双重门槛，两条都过才留下：

1. **观测到的失败**。必须描述真实会话里发生了什么：你跑了什么、skill 做了什么、你期待什么。假设性的“如果……会更好”不算。
2. **符合既定哲学**。不能撞上 `.out-of-scope/` 里已拒绝的概念，不能是配置项、某个 harness 的特例、或为单个人工作流做的微调；那些属于你自己的 `CLAUDE.md` / `AGENTS.md`，或者一个 fork。

大小无关：一个词的修正和一次重写过同一道门槛；reactions 和 +1 不计数。`.out-of-scope/` 一个概念一份文件，写清拒绝理由和历史请求，提案前要求先读。misc bucket 冻结，新 skill 提案整体关闭（能由现有 skill 组合出来的行为不配新 skill）。无法判断的 issue 给一轮提问并打 `needs-info`，14 天无回复关闭；拒绝标 not planned。

这不是行政文档，而是同一套 single source of truth 原则的延伸：**过去反复争论的“要不要加 X”，现在有一个可指向的文件。拒绝本身也是一种需要唯一来源的决策。** 它同时把边界说清了：仓库只维护作者每天用的那套 skill，个性化需求应该去 fork 或自己的配置，而不是把特例塞进上游。

## 分发主轴：从所有权到更新能力

同一批（v1.3.2）把安装故事从“订阅 vs fork”改成“managed installs first”。判断一条路线是否优先的标准变成：**用户需不需要运行命令才能拿到更新**。Claude Code 官方 marketplace、Codex / Copilot / VS Code 的本仓库 marketplace 属于 managed；skills.sh 和 Gemini CLI 的复制安装属于手动，必须明确标注。所有权差异（只读托管包 vs 你可编辑的文件）仍然存在，但退到第二位。这与 predictability 同向：减少用户必须记住的更新动作。细节见 [安装与分发](./installation.md)。

## Dependency 表达：命名调用 over 物理路径

来自 `invocation.md`（2026-09 #878 成文）：

> "Dependencies are expressed as an explicit instruction to call the Skill tool with the named skill (`Call the Skill tool with "grilling"`), not deep `../other-skill/FILE.md` cross-references…"（源句在此之后还有 "and not a bare `/skill`-style mention left for the model to interpret"）

这仍然意味着 skill 之间的依赖是**符号引用**（调用名），不是**物理引用**（文件路径）：实现可以移动目录或重组辅助文件，只要 skill 名这个调用契约不变，调用方就不需要知道物理布局。变化的是符号的落点——从 `/skill`-style 斜杠散文（靠模型把名字读成命令）升级为显式的 Skill tool 调用（命名工具本身），因为后者命中率更高，而且不带 Claude Code 特有的 `/` 语法，反而更跨 harness。

同一个文件还划了一条 operative/router 界线：只有 skill 自己步骤里的 operative 指令必须用 Skill tool 措辞；`ask-matt` 这类只给人看选项的 router prose 保留 `/skill` 式名字当普通标签。

## 排版即约束：无 em-dash 规则

2026-09 #905 之后，CLAUDE.md/AGENTS.md 有一条正式写作规则：本仓库所有 prose（SKILL.md、docs、README、CHANGELOG、ADR、changeset、代码注释）不出现 em-dash，句子需要停顿时按语境改写为逗号、冒号、句号、括号或连词——明确禁止机械字符替换。这是 "predictability" 哲学在排版层的延续：格式的一致性和行为的一致性同源。（本地 `_digest`/`_faq` 中文层不在此规则约束内：规则列名的文件类型是 SKILL.md、docs、README、CHANGELOG、ADR、changeset、代码注释，不含本地下层文件；中文破折号"——"是既定中文标点风格。）

## 关键洞察

1. **这个体系的设计哲学是一致且自洽的**。从 invocation 模型到信息层级到 dependency 表达方式，每个决策都指向同一个目标：让 agent 的行为可预测。
2. **可预测性不等于确定性，这个区分值得反复强调**。不是让模型每次都输出同样的内容——那不可能也不应该。而是让模型的**决策路径**每次都一样。
3. **这个体系的方法论是可迁移的**。`writing-for-agents` 定义的写 agent 文档的原则——leading words、progressive disclosure、single source of truth——不只适用于这个 repo，而是任何写 AI agent skill 或文档的人都可以用的。
4. **“不做”也需要单一来源。** 治理层把拒绝的理由固定成文件，和把行为固定成 skill 是同一个动作的两面：可预测性既来自“每次都走同一条路”，也来自“不会每次重新讨论要不要开路”。
