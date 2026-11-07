# wizard

> [技能索引](../README.md) · [源码 SKILL.md](../../../skills/engineering/wizard/SKILL.md)

## 一句话

生成**交互式 bash 向导**，引导人类完成 agent 无法自己做的步骤——配 credential、点第三方 dashboard、跑一次性迁移或切换。

## 调用方式

- **model-invoked**（无 `disable-model-invocation`）
- 参数：无
- agent 碰到只有人类才能过的墙时自动触发——不需要用户记得这个 skill 存在。

## 核心机制

一个 wizard 是**一个 bash 脚本**，分阶段引导人类走完 manual procedure——打开每个 URL、精确说明该点哪里和复制什么、捕获输入值、写入目标位置（`.env`、GitHub secrets）、每阶段确认、显示还剩几步。

### 模板驱动

行为骨架由 `template.sh` 提供——阶段式进度、确认门控、跨平台 URL 打开（含 WSL）、隐藏式 secret 输入、幂等 `.env` upsert、`gh secret`/`gh variable` 写入、关闭摘要。**模板的 library 部分是固定的**——每个 wizard 都完全一样，这是一致性的关键。skill 的工作只是确定 procedure 和编写阶段。

2026-10（v1.3.2，#1198 #1237）集中修了一批模板问题：`ask` 改走 Readline（方向键可用）、`write_env` 用单引号写值（空格、`#`、`$`、引号能活过 `source`）、`_existing` 解开双引号、stage 在 `run_wizard` 内运行（中途编辑脚本不会错位）、EOF 处理、opener 缺失时的警告。这些修复让“library 固定”这个承诺真正成立。

### 四步流程

1. **Scope the procedure**：先读 repo（`.env`、`.env.example`、`README`、CI workflows 中的 `secrets.*` 引用等），确定每一步和每步产出的值——它从哪来、写到哪、是不是 secret。然后和用户确认。

2. **Map each stage's journey**：为每步写出精确路径——"Dashboard → Developers → API keys → Reveal test key → copy"。不知道当前 UI 时就说不知道，不要编造可能不存在的步骤。

3. **Author the wizard**：copy 模板，逐个写 stage。用 library helper（`stage`、`open_url`、`say`/`step`、`banner`、`note`、`warn`、`finish`、`ask`/`ask_secret`、`set_var`、`write_env`、`set_secret`、`confirm`、`pause`；并设置 `TOTAL_STAGES`），每个 stage 清屏只显当前步骤，保持每 stage 一个聚焦任务。

4. **Verify and hand off**：`bash -n` 语法检查，可用时再跑 `shellcheck`；静态验证每个值从步骤 1 到落点，`secrets.*` 引用和 `set_secret` 名称完全匹配，脚本可执行（`chmod +x`）。告诉用户怎么运行；如果这是一条要重复使用的 setup 路径，就提交进 repo 并从 README 链接它。

### 生命周期

默认 ephemeral——构建一次、跑一次、删。只有用户希望作为可重复 setup 路径时才提交到 repo。

## 设计意图

`wizard` 填补了 agent skill 体系中的一个空白：**"agent 碰到人机边界时怎么办"**。大多数 skill 都在帮 agent 做事，但总有一些事 agent 自己无论如何做不了——登录第三方服务、点 UI、配 CI secret。wizard 不是绕过这个边界，而是把它结构化：让 agent 生成一个人类可以高效执行的程序。

它是 model-invoked 的，这一点至关重要——agent 不需要用户记住"还有个 wizard skill"。agent 碰到墙自动触发。

## 依赖关系

- **依赖**：自身的 `template.sh`（bash 模板——每个 wizard 的基础设施）
- **被依赖**：ask-matt 路由的 Standalone 区列出它（不在 on-ramp 区）
- **独立可用**：否——需要 `template.sh` 才能产出可用的向导脚本。

## 关键洞察

1. **"steps only they can perform"应该触发一个 skill，不是结束对话**。wizard 把 dead end 变成了下一步的开始。
2. **模板的一致性本身就是 feature**。每个 wizard 的用户体验完全相同——阶段编号、确认门控、隐藏输入——用户不需要重新学习每个向导怎么用。
3. **先读 repo 再问用户**是 agent skill 的标准模式——不冷启动。wizard 尤其如此：`.env.example`、CI workflow 的 `secrets.*` 引用都是"该问什么"的真相源，读完了再列阶段清单给用户确认。
4. **Ephemeral by default** 是故意为之。wizard 解决一次性问题（"帮我配这个新项目的 CI"），只有被标记为"可重复"时才进入 repo——避免把每个一次性向导都变成维护负担。
