# 补充：非 promoted skill

**能用。installer 不显示只是因为它们不在 `plugin.json` 的白名单里。**

| Bucket | 定位 | 怎么用 |
|---|---|---|
| `misc/` | 保留但不推广 | 手动拷过去 |
| `personal/` | 作者自己的设置 | 一般不适合你 |
| `in-progress/` | 草稿，未完成 | 手动拷，但可能不稳定 |
| `deprecated/` | 已废弃 | 避开 |

只有 `engineering/` 和 `productivity/` 是 promoted——进 `plugin.json`、有文档页、被 installer 展示。这是质量担保的边界，不是功能边界。
