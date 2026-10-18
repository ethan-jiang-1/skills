# pr

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/pr/SKILL.md)

## 一句话

写 PR body 的固定三段模板——**Summary**（一个最小的视觉，让 reviewer 一眼看懂改动）、**Evidence**（before/after 证明它 work）、**Merge Danger**（one-way or two-way door + blast radius）——把"快速可审"做成结构，而不是靠自觉。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，description："Use when writing a PR body"——agent 写 PR body 时自动触发）
- 参数：无

## 核心机制

整个 `SKILL.md` 就是一个模板加三个 section 的说明：

```markdown
## Summary

<diagram, diff-sketch, or tree>

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>
```

全局规则：跳过所有 preamble，prose 简短，用 `GLOSSARY.md` 里用户的域语言。

### Summary——最小可视化

原则是"pick the smallest view that makes the key point clear"——按要表达的东西选最合适的一种，而不是默认全上：

- **逻辑/算法** → 伪代码（`on(save)` 的缓存判断）
- **运行时控制流** → call tree（`submitForm → createSession → …`）
- **UI 结构** → 组件树，**包含重要的 state 和模块边界**（`<RunSkillButton> (packages/ui)` 这种标注）
- **文件职责/大重构** → 浅文件树（每行一个目录配一句注释）
- **组件交互、控制流、数据流** → Mermaid（如 sequenceDiagram）
- **diff**——当"要点就是改动本身"且周围结构已经存在时用，且 diff 的形状要匹配主题：组件变更 diff 组件树，文件布局变更 diff 目录树，调用链变更 diff call tree，状态/控制流变更 diff 伪代码
- **整块代码**——当大部分是新的、省略上下文会掩盖归属或顺序、或读者需要可复制的目标形状时

Guidance 一节收尾：视觉放在它支撑的短文字旁边；只保留回答当前问题所需的 calls、files、props、states、boundaries；可以用一种、可以几种，几乎不可能全用——用判断力，别淹没读者。

### Evidence——before/after

改动能 work 的**具体证据**，必须有 before 和 after：

- **截图是 S-tier**——环境支持且改动是视觉性的（可配 `![before](before.png)` / `![after](after.png)` 图片对照）
- **执行类证据是 A-tier**——测试结果、console 输出；用伪代码展示"现在失败/通过的那个具体测试"

### Merge Danger——door + blast radius

- **Door**：one-way or two-way。two-way door 能走回来，one-way door 不能。回滚便宜的 PR 风险低；涉及破坏性操作或难以逆转的决策的是 one-way door。
- **Blast Radius**：这个 PR 引入的改动的潜在影响范围，**一词描述**（布局位移、消费者破坏、移动端响应式等都是例子），可再选配潜在后果说明。

## 设计意图

"Pick the smallest view that makes the key point clear." 是这个 skill 的灵魂：最小的视觉（一棵 call tree、一个 diff）比一段文字描述更快传达改动的本质。文字要求读者在脑中重建结构，视觉直接给出结构。

三个 section 各自强制一种诚实：

- **Summary 强制"看得懂"**——作者被迫挑一个最小的视图，这个挑选过程本身就是对"改动要点是什么"的检验。写不出最小可视化，往往说明自己还没想清楚。
- **Evidence 强制"证明它 work"，而不是"声称它 work"**——before/after 是硬约束，S-tier/A-tier 的分级则承认现实：截图最好，但执行输出总是可得。
- **Merge Danger 把不可逆性显式化**——one-way/two-way door 是 Bezos 的决策框架：two-way door 可以放心 merge（走错了走回来就是），one-way door 需要更多审查。把判断写在 PR body 里，reviewer 就不用自己去猜。**blast radius 一词描述**则是强制作者给出量级——一词逼你选"consumer-breaking"还是"cosmetic"，含糊的段落做不到这一点。

## 依赖关系

- **独立模板 skill**——不调用其他 skill，无硬依赖（CREDITS.md 明确说明：show-me 不在本 repo，硬依赖会破坏独立安装，所以内容是复制进来的，而不是指向）
- **与 `code-review` 在收尾阶段互补**——`code-review` 审 diff（代码对不对），`pr` 塑形 PR body（改动怎么被理解），两者解决 reviewer 的不同问题
- **被使用**：agent 完成 ticket 工作、准备开 PR 时

## 关键洞察

1. **PR body 的三段是三种不同的读者问题**：Summary 回答"改了什么"，Evidence 回答"凭什么信"，Merge Danger 回答"merge 错了有多糟"。大多数 PR body 只有第一段（甚至只有一句话），reviewer 不得不自己去回答后两个问题——这个模板把答案前置了。
2. **"最小可视化"是筛选器，不是装饰**。SKILL.md 反复强调 smallest view、keep only what's needed、don't overwhelm——视觉太多和没有一样糟。选哪种视觉、diff 形状如何匹配主题，都是"作者理解改动"的试金石。
3. **one-way/two-way door 把 merge 决策从"感觉"变成"分类"**。风险不是二值的好/坏，而是可逆性的差异：回滚成本决定审查强度。让 PR 作者自己先做这个分类，等于把一部分 review 的判断力内建到了提交格式里。
