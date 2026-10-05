# retro

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/retro/SKILL.md)

## 一句话

对一个 coding session 做**复盘**——但改进的对象不是代码，而是 agent 的**环境**：让下一次构建从一个更好的环境起步。

## 调用方式

- **user-invoked**（`disable-model-invocation: true`）
- 参数：要回顾的 session（不指定则默认当前 session）

## 核心机制

四个步骤，第三步是主体：

1. **先调 Skill tool 用 `writing-for-agents`** 拿写作风格指南——因为复盘的产出物是给 agent 读的 steering 文件和 check，写法本身要讲究。
2. **读 session 的 primary sources**，可能是翻这台机器上的 session logs；用户没指定 session 就默认当前这个。
3. **按七个类别找改进候选**：
   - **Navigation**：agent 找文件费劲吗？有没有文件间的隐藏依赖？加一个**导航指针**能否解决？_Use when_：session 花了很久才找到某条信息。
   - **Automated checks**：agent 犯的错能否被 lint、typecheck、测试、文件系统 linter 抓住？**先读 repo 自己的 check 命令**（`package.json` 的脚本、CI workflow）——已经存在但没接线、或悄悄坏掉的 check 本身就是 finding，而不是去重新发明一个。**完全没有 guardrail 的仓库（没有 pre-commit hook、没有跑 lint/typecheck/test 的 CI job）本身就是一个 finding**：un-linted 的 repo 不是中立默认，而是一个持续存在的错失机会。
   - **Coding standards**：reviewer agent 是否该多一条规则、删一条规则或澄清一条规则？**先分类违规**：**机械违规**（固定的句法模式、被禁 API、import 形态、文件位置规则）直接上**确定性检查**——repo 自己 linter 里的自定义规则、pre-commit hook 或 CI job，选语言和现有 guardrail 下最便宜的那种。**默认建 check 而非写规则**；`CODING_STANDARDS.md` 只留给真正的**判断题**（跨文件一致性、"贴合周围风格"这类任何 guardrail 都替代不了的东西）。_Use when_：reviewer agent 没能抓住某个错误。
   - **Global AGENTS.md**：有没有该下沉到 coding standards（或自动化检查）的 steering 指令？_Use when_：repo 里或用户全局的 AGENTS.md 特别大。
   - **Tool economy**：agent 有没有做能精简的昂贵 tool call？有没有特别 token 低效的自定义工具（CLI、MCP）？_Use when_：agent 做了一次昂贵的 tool call。
   - **No-ops**：steering 文件里有没有不改变 agent 行为的指令？_Use when_：steering 文件又大又笨重。
   - **Information access**：有没有机会增加 agent 的信息通路——比如 tee dev server logs、对第三方服务的只读访问？_Use when_：关键信息当时对 agent 不可见。
4. **按严重程度排序**，把这些候选呈现给用户。

**Reference 部分**讲两件事：

**Implementation vs Review 的 context pressure 差异**——所有工作都过两个阶段。实现 agent 的 context pressure 最大：负责探索、写代码、调试失败。review agent 的 context pressure 最小：它收到的是 diff，不需要探索，通常也不写代码不调试。所以**应该由 review agent 负责执行 coding standards**，而不是实现 agent。

**各文件层的分工**——
- `CLAUDE.md`/`AGENTS.md`：被推进任何在本 repo 工作的 agent 的 context window，**要极度节制地用**，通常只放指向其他文件的**导航指针**。
- `CODING_STANDARDS.md`：review 时读，不是实现时读。超过 1,000 行就往 docs 文件夹加导航指针。
- Docs：作为被其他文件指向的 reference 文件用；先找现有 docs 再写新的。
- Skills：description 会进 agent 的 context window，适合放 docs 或 user-invoked 命令，写法遵循 `writing-for-agents`。

## 设计意图

复盘的产出物是**"下次跑得更好的环境"**——这把它和常见的 post-mortem 区分开：post-mortem 追问"代码里该修什么"，retro 追问"环境里该改什么，才能让 agent 下次不犯同样的错"。导航指针、自动化检查、coding standards、steering 文件、工具，全是环境的一部分。

贯穿七个类别的是**机械/判断二分法**：能写成确定性检查的违规就不该占用人写的规则文件——机械违规进 linter、pre-commit hook 或 CI job，`CODING_STANDARDS.md` 是留给任何 guardrail 都替代不了的判断题的稀缺资源。同一句话还要求先盘点现有 check：重复造一个已有的 guardrail 是浪费，没接线的 check 比没有更糟。

在 `ask-matt` 的主流程里，retro 是**第 4 步、闭环的一步**：`/grill-with-docs` → `/to-spec`/`/to-tickets` → `/implement`（结尾跑 `/code-review`）之后，跑 `/retro` 回看整个 session，机械错误变成确定性检查、判断题变成 coding standards——而新标准正是 `/code-review` 下次执行的那套标准。bug 流程也路由到它：`/diagnosing-bugs` 修完之后在同一个 session 跑 `/retro`，问"什么本可以预防这个 bug"。这实际上接替了已删除的 post-mortem hand-off（见 [diagnosing-bugs 的解读](diagnosing-bugs.md)）——自动调用让位于人的显式动作，但"追问预防"的思考保留了下来。配套的 context hygiene 提示：**在当前 session 里、clear 之前跑**；已经 clear 了就指向那个 session 的 log。

## 依赖关系

- **依赖**：`writing-for-agents`（第一步就用它拿写作风格指南）。
- **被依赖**：无——没有人调用它，它是 user-invoked 的终点动作。
- **与 `code-review` 的分工**：`code-review` **执行**标准，retro **改进**标准。retro 的 Coding standards 类别改的正是 `/code-review` 要拿去执行的规则集——两者构成"产生标准 vs 执行标准"的闭环。

## 关键洞察

1. **"改环境，不改代码"**。同一个事故，post-mortem 修代码，retro 修环境。环境是复利资产：一次导航指针、一条 linter 规则、一个接线好的 CI job，受益的是之后每一次 run，而不是这一次的 diff。
2. **机械/判断二分法是 steering 文件的预算管理**。`CODING_STANDARDS.md` 和 AGENTS.md 里的每一行都占用 context，只有真正需要判断力的规则才配占这个位置；能被确定性检查覆盖的，降级成 check 反而更可靠——机器不累、不会忘、也不会在长 session 里被挤出注意力。
3. **"没有 guardrail"本身就是一个 finding**。Automated checks 类别把视角从"这次犯了什么错"拉高到"这个仓库的结构性风险"：un-linted 的 repo 不是中立状态，每一个没被抓住的错误都是同一个错失机会的再次发生。
