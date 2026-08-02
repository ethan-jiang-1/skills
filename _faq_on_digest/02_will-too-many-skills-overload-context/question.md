# 装很多 skill 会不会挤占 context 或误触发？

> [FAQ 首页](../README.md) · [直接回答](./answer.md) · [调用模型](../../_digest/system/invocation-model.md)

我担心把很多 skill 安装到 coding agent 后，所有内容都会一起塞进 context，模型会更难找到正确流程、错误地自动触发，或者在长 session 中变得不可靠。应该选择性安装，还是可以使用完整集合？

这个问题讨论的是调用身份带来的持续模型可见成本。它不替代各 harness 对 skill 发现、context 注入与 UI 的实际实现说明；跨平台可见性问题见 [03](../03_does-skill-need-special-config-for-slash-command/answer.md)。
