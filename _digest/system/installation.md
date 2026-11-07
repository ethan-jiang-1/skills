# 安装与分发

## 一句话

这套 skill 按「**能否自我更新**」分层分发：能自动更新的走 managed route（Claude Code 用官方 marketplace，Codex / Copilot / VS Code 用本仓库自己的 marketplace），不能自动更新的走 skills.sh 或 Gemini CLI，把文件复制给你、由你手动更新。

## 六条路线

| 路线 | 适用 harness | 安装命令 | 更新方式 | 文件所有权 |
|---|---|---|---|---|
| 官方 marketplace | Claude Code | `claude plugin install mattpocock-skills@claude-plugins-official`（session 内：`/plugin install mattpocock-skills@claude-plugins-official`） | 默认自动 | 托管，只读 |
| 本仓库 marketplace | Codex | `codex plugin marketplace add mattpocock/skills`，再 `codex plugin add mattpocock-skills@mattpocock` | 启动时自动 | 托管，只读 |
| 本仓库 marketplace | Copilot CLI | `copilot plugin marketplace add mattpocock/skills`，再 `copilot plugin install mattpocock-skills@mattpocock`；并在 `~/.copilot/settings.json` 加 `extraKnownMarketplaces`（`autoUpdate: true`） | 一次性 opt-in 后自动 | 托管，只读 |
| 本仓库 marketplace | VS Code | 命令面板 **Chat: Install Plugin From Source**，输入 `https://github.com/mattpocock/skills` | 每日自动 | 托管，只读 |
| 复制安装 | Gemini CLI | `gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering`（productivity 同理） | 手动重跑这两条命令 | 复制到本地的文件，你拥有 |
| 复制安装 | 其他 agent、想编辑或选子集的人 | `npx skills@latest add mattpocock/skills -a <agent>` | 手动：`npx skills@latest update`，再 `add` 一次以拿到新 skill | 复制到本地的文件，你拥有 |

没被验证过的 harness（Auggie、Droid、Qwen、Goose 等）仍停在 skills.sh，直到有人真的跑通。同一个 harness 里只装一条路线；装两条会让每个 skill 出现两遍。

## 主轴：更新能力，不是所有权

2026-10 之前，安装故事按**所有权**分叉：托管 plugin（订阅）对可编辑文件（fork）。现在是按**更新能力**排序：先给能自我更新的路线，再给手动路线并明确标注 "manual updates"。

所有权差异仍然存在（managed route 是只读包，skills.sh 是你拥有的文件），但它不再是首要分类轴。判断一条路线是否算 managed 的标准很硬：**用户不需要运行任何命令就能拿到更新**。所以：

- Copilot 的一次性 `autoUpdate: true` 必须写在安装命令旁边，不能藏起来；
- Gemini 的 `gemini skills install` 是复制，不算 managed；
- 不要承诺 "instant"：managed route 的更新时机取决于 marketplace 何时看到新的 `plugin.json` version。

## 托管路线怎么判断「该更新了」

- Claude Code 从官方 marketplace 安装，默认 auto-update；更新随官方 listing 的 pin 移动到达。
- 本仓库 marketplace 的三条路线（Codex、Copilot、VS Code）只在 `plugin.json` 的 `version` 变化时重装。
- `scripts/sync-plugin-version.mjs` 在 `npm run version` 时把 `package.json` 的版本复制进 `plugin.json`，Release workflow 会跑它。因此用户看到一个 release，实际触发点是 **"chore: version skills" 那个提交合入 main**。
- `marketplace.json` 没有 `version` 字段，所以它不会和 `plugin.json` 漂移。

## 安装之后还要做什么

分发只解决「harness 能发现 skill」。第一次在一个 repo 中使用 engineering flow 前，还要运行一次：

```text
/setup-matt-pocock-skills
```

它配置 issue tracker、triage label 和文档位置。这是项目初始化，不是分发机制。2026-10 之后它还多做三件事：确认 GitHub/GitLab 的 remote 真的可达（不可达就停下来要 URL）、补建 tracker 缺失的 triage label、发现 legacy `CONTEXT.md` / `CONTEXT-MAP.md` 时提供 `git mv` 到 GLOSSARY 名字。

## 共同契约与平台差异

六条路线最终都要让 harness 发现一个包含 `SKILL.md` 的 skill 目录，但安装位置、扫描方式和附加元数据由 harness 决定：

- `SKILL.md` 定义名称、调用元数据和执行正文。
- `agents/openai.yaml` 提供 Codex 的界面与调用策略元数据。
- Claude Code plugin 还通过 manifest 明确声明分发哪些目录。
- Codex 接受 `skills` 字符串数组，并在没有 `.codex-plugin/` 时回退读 `.claude-plugin/`；它仍会丢弃 symlink。

跨 harness 的共同点是**skill 目录契约**，不是「所有平台都扫描同一个固定目录」。

## Manifest 与版本同步

- `.claude-plugin/plugin.json` 的 `skills` 数组明确列出 plugin 分发的 promoted skill（当前 27 个）。
- `.claude-plugin/marketplace.json` 让这个 repo 成为自己的 marketplace。2026-10 起它是**除 Claude Code 外所有托管路线的主路径**，不再只是装 fork 的兜底。
- 修改任一 manifest 后跑 `claude plugin validate . --strict`。

## 关键洞察

1. **分发与配置是两层。** 安装让 harness 看见 skill；`setup-matt-pocock-skills` 让工程 skill 看懂当前项目的约定。
2. **排序依据从所有权换成更新能力，是一次真实的观念变化。** 旧故事问「你想订阅还是拥有」，新故事问「你的 harness 能不能自己更新」。所有权差异还在，但退到了第二位。
3. **版本自动同步是 managed route 的开关。** 没有它，`plugin.json` 的 version 会漏更新，用户就永远停在旧版。现在 release workflow 自动做，所以「合并 version 提交」等于「用户拿到新版」。
4. **手动路线不是二等公民。** skills.sh 仍然是唯一能选子集、能编辑、能覆盖未验证 harness 的路径；只是它必须被明确标注为手动更新，而不是和托管路线混在一起讲。
