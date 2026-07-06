# 补充：symlink vs cp

日常使用没区别。Claude Code 不区分 symlink 和真实目录。

| | symlink | cp |
|---|---|---|
| **更新** | `git pull` 自动更新 | 需手动重新复制 |
| **独立性** | 原 repo 删了就断了 | 原 repo 删了也不影响 |
| **可修改** | 改的是原 repo 的文件 | 可以独立修改，不影响原 repo |
| **installer 用的** | 是 | — |

**用 symlink**：你维护着 skill repo，会持续更新。
**用 cp**：你不打算维护 repo，或想定制 skill 内容。
