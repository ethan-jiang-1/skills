# improve-codebase-architecture

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/improve-codebase-architecture/SKILL.md)

## 一句话

扫描代码库，找到 **deepening opportunities**（把浅模块变深模块的重构机会），生成可视化 HTML 报告，然后对用户选中的候选项进行设计面试。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：可选（指明模块、子系统或痛点方向时按该方向扫描；不指明则从 commit 历史推断热点）

## 核心机制

三步流程：

### 1. Explore — 有机探索

不按死板的启发式规则——用一个 sub-agent 走代码库，**感受摩擦**：
- 哪里理解一个概念需要在很多小模块之间跳转？
- 哪些模块是 shallow 的（接口几乎跟实现一样复杂）？
- 哪些纯函数被抽出来只是为了测试，但真正的 bug 藏在它们怎么被调用里？
- 哪些紧耦合模块把细节泄漏过了 seam？
- 哪些部分没有测试、或测起来很痛苦？
- 应用 **deletion test**：删掉这个模块，复杂度是集中了还是只是转移了？

**Scope before you scan: YAGNI**：深化一个模块的收益体现在"未来改它更容易"，所以把权重放在**最近频繁变更**的部分。先决定看哪里，再看：
- 用户指了方向（模块/子系统/痛点）→ 直接用，跳过推断
- 否则走一段 commit 历史（`git log --oneline`）找代码库的热点

### 2. Present — HTML 报告

写一个自包含的 HTML 文件到 OS temp 目录（Tailwind CDN + Mermaid CDN），每个候选项一张卡片：
- **Files** — 涉及的文件
- **Problem** — 当前架构为什么造成摩擦
- **Solution** — 平实的英文描述
- **Wins**（HTML-REPORT 的字段名，每条 ≤6 词的 bullet，用 locality / leverage 的词汇解释），以及测试怎么改善
- **Before/After 可视化** — 手绘图，展示浅→深。五种图模式：Mermaid graph、手绘 boxes-and-arrows、cross-section、mass diagram、call-graph collapse。**硬规则：如果图需要一段话才能看懂，重画图。**
- **Recommendation strength** — Strong / Worth exploring / Speculative

术语纪律极其严格：必须用 `codebase-design` 的词汇（module、interface、seam、depth），禁止用 component、service、API、boundary。

### 3. Grilling loop

用户选定候选项后，运行 `grilling` 走决策树，`domain-modeling` 在旁记录术语和决策。如果用户 reject 了一个候选项且有 "load-bearing reason"，记录为 ADR 防止未来重新建议。

## 设计意图

在 `ask-matt` 的路线图中，这是 **codebase health** 路径——不是 feature work，是维护。它的角色是**发现**（survey），不是**设计**（design）。`codebase-design` 是设计工作台，你拿着 `improve-codebase-architecture` 找到的候选上去设计。

关键设计选择：
- **报告写进 temp 目录，不写进 repo**——产物是临时的，不污染项目。
- **不提出接口方案，直到用户选定候选项**——报告纯粹是诊断性的；确想探索备选接口时，SKILL.md 的出口是调用 `codebase-design` 的 design-it-twice（并行子 agent 各拿一份技术 brief 出方案再比较）。
- **词汇白名单**——module 不是 component，seam 不是 boundary。这是整个体系里最 opinionated 的术语纪律。
- **ADR 冲突标注**：只有"值得重新讨论 ADR"的摩擦才会被标记——不是每个理论上的重构都要列出来。

## 依赖关系

- **依赖**：`codebase-design`（词汇）、`grilling`（设计面试）、`domain-modeling`（领域建模）、自身的 `HTML-REPORT.md`（disclosed reference——HTML 报告脚手架、图表模式、样式规范）
- **被依赖**：产出 deepening 候选项，可能进入主流程（→ `grill-with-docs`）
- **独立可用**：需要这些 skill 一起安装

## 关键洞察

1. **"感受摩擦"比"遵循检查清单"更有效**。这个 skill 明确反对 rigid heuristics——它让 agent 像人一样走代码库，注意哪里理解起来费劲。这是把 agent 的认知体验本身当作架构质量的探测器。
2. **词汇纪律不是 pedantry**。坚持说 module 不说 component、seam 不说 boundary，是因为这些词在 `codebase-design` 中有精确的操作性定义。用错词 = 丢失了精确定义所带来的推理能力。
3. **报告是 HTML 不是 markdown**——因为架构的可视化需要 before/after 图、mass diagram、collapse animation。这是把视觉推理引入代码审查的一个有趣选择。
