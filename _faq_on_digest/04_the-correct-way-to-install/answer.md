# A

**一条新路径先说清楚：Claude Code 现在可以直接装整包插件（`claude plugins install mattpocock-skills`），订阅式、自动更新——但它是整包，不能挑。下面的分层方案走的是 npx 勾选/手动拷贝的可选安装，适合想只装一部分的人。**

**起步装 `grill-me` + `grilling` + `ask-matt`，但工程师实际需要的不止这些。按使用频率分三层：**

## 第一层：每天必用（7 个）

```bash
cp -r skills/productivity/grill-me ~/.claude/skills/grill-me
cp -r skills/productivity/grilling ~/.claude/skills/grilling
cp -r skills/engineering/ask-matt ~/.claude/skills/ask-matt
cp -r skills/engineering/implement ~/.claude/skills/implement
cp -r skills/engineering/tdd ~/.claude/skills/tdd
cp -r skills/engineering/code-review ~/.claude/skills/code-review
cp -r skills/engineering/diagnosing-bugs ~/.claude/skills/diagnosing-bugs
```

`grill-me` 面试任何想法 → `implement`（内部驱动 `tdd` + `code-review`）构建 → `diagnosing-bugs` 修 bug。这是一条完整的日常循环。`ask-matt` 在你不确定时指路。

## 第二层：常用（3 个）

```bash
cp -r skills/engineering/grill-with-docs ~/.claude/skills/grill-with-docs
cp -r skills/engineering/domain-modeling ~/.claude/skills/domain-modeling
cp -r skills/productivity/handoff ~/.claude/skills/handoff
```

有 codebase 时用 `grill-with-docs`（比 `grill-me` 多了持久化的领域建模）。session 太长或换 agent 时用 `handoff`。

## 第三层：按需随用随装（11 个）

- 大功能拆解 → `to-spec` + `to-tickets` + `setup-matt-pocock-skills`
- 大型迷雾项目规划 → `wayfinder`（+ `research`、`prototype` 配合）
- 管理外部 issue → `triage`
- 快速验证想法 → `prototype`
- 调研 → `research`
- 模块设计 → `codebase-design`
- 架构健康检查 → `improve-codebase-architecture`
- 合并冲突 → `resolving-merge-conflicts`
- 学东西 → `teach`
- 写 skill → `writing-great-skills`

这些不是每天用的——碰到了再装，`ask-matt` 会告诉你什么时候需要。
