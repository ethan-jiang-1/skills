# prototype

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/prototype/SKILL.md)

## 一句话

构建**一次性代码**来回答一个设计问题——要么是"这个状态机/logic 感觉对不对"（可分享的 HTML demo），要么是"UI 应该长什么样"（多变体切换）。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`，trigger：想验证 state model、logic 是否对、UI 应该长什么样）
- 参数：无

## 核心机制

`prototype` 是一个**分叉 skill**——先判断问题类型，再分发到两个完全不同的分支：

**分支 A：LOGIC.md — "这个逻辑/状态机感觉对吗？"**
- 构建一个**单文件 HTML demo**——双击打开，无需安装，可邮件分享给非开发者
- 核心是纯逻辑模块（reducer、state machine、纯函数，或逻辑真拥有内部状态时：有清晰 method surface 的 class/module），在单个 `<script>` 块中，没有 DOM、没有 `document`——它可以被直接提升到生产代码
- 页面用**领域语言**而不是代码术语——按钮和状态读起来像业务，不像 reducer
- 包含两种交互：**free-play 按钮**（随意按随意探索）和 **guided walkthroughs**（分 tab 的场景，每个 tab 描述一个场景 + 逐步按钮，每次从已知初始状态开始）

**分支 B：UI.md — "这个应该长什么样？"**
- 在一个路由上生成多个**结构上不同**的 UI 变体
- **Sub-shape A（默认，强烈偏好）**：把变体嵌进已有的真实路由，用 `?variant=` URL param 切换。Sub-shape B（只在原型确实没有附近的现成页面时才用）：新建一个临时页面承载变体。**默认走 A**——空页面会掩盖真实数据才能暴露的设计问题。
- 底部有浮动的切换栏，`NODE_ENV !== 'production'` 门控——不会意外合并到生产环境
- "三个稍微调整过的卡片网格不是 UI prototype，是壁纸"——变体必须在结构上不同

**两个分支共同规则：**
- 从第一天就标注为一次性代码
- 一条命令启动（UI 原型；logic demo 是双击 HTML 即开）
- 无持久化（除非问题本身涉及数据库）
- 不写测试、不做错误处理（只做到能跑）
- 每次操作后输出完整状态
- **Capture it when done**——把验证后的决策 fold 进真正的代码（进 main），但原型本体（含落选变体、switcher、HTML shell）**提交到 throwaway branch 作为 primary source**，在实现 ticket 上留一个指向该 branch 的 context 指针。main 只保留验证过的决策。

## 设计意图

`prototype` 解决的是"在纸面上很难回答"的设计问题。在 `ask-matt` 的主流程中，它是可选的旁路——当 `grill-with-docs` 的面试碰到一个需要实际跑起来才能回答的问题时，通过 `/handoff` bridge 进入 `/prototype`，得到答案后再 `/handoff` 回来。

关键设计选择：
- **"throwaway from day one"**——不是"先写一个 V1 再慢慢改"。这个心理设定很重要：不能把 prototype 代码当产品代码维护。
- **纯逻辑模块可提升**——HTML shell 归档，但被页面驱动的纯逻辑模块可以原封不动进入生产。这是"纯逻辑核心 + 一次性外壳"的分层（LOGIC.md 的说法是 "a thin shell over a pure module"）。
- **归档为 primary source**——原型作为决策证据存入 throwaway branch，并由 context pointer 连接回实现工作。落选变体为什么落选、switcher 怎样支持比较，都保留在证据中。
- **先判断问题类型**——"getting this wrong wastes the whole prototype"。为逻辑问题建 UI prototype 或反过来，都会完全浪费。

## 依赖关系

- **依赖**：自身的 `LOGIC.md` 和 `UI.md`（disclosed reference，硬依赖——分叉逻辑依赖它们）
- **被依赖**：主流程的可选旁路
- **独立可用**：是。整个目录拷出去就能用。

## 关键洞察

1. **"throwaway from day one" 是一种心理安全机制**。明确标注"这是一次性的"消除了"但我们已经花了时间写这个，不能扔"的沉没成本谬误。
2. **LOGIC.md 的 "a thin shell over a pure module" 是巧妙的分层**：不是整个 prototype 都扔掉——纯逻辑部分（最需要验证的部分）可以存活。HTML 页面只是验证的载体。
3. **单文件 HTML 的设计决定让 prototype 可分享给非开发者**。设计师、PM、领域专家可以双击打开自己操作——不需要安装。guided walkthrough 让场景可复现，不仅是可以自己乱按。
4. **"capture it when done" 把 prototype 变成决策审计线索**。验证后的答案进入 main，原型连同落选变体归档，让未来的读者能重建当时为什么这样决定。
5. **UI.md 要求变体"结构上不同"——不是样式不同**。三个颜色不同的按钮网格不算 prototype。结构差异意味着不同的信息架构、不同的交互流、不同的组件树。
