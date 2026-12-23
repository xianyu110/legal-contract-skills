---
name: nda-review
description: 保密协议（NDA）审查：范围、期限、例外、泄密责任与竞业边界。
---

# nda-review

> 保密协议（NDA）审查：范围、期限、例外、泄密责任与竞业边界。

## 何时触发

用户要签或审单/双向保密协议时使用。

## 模型路由

- 首选：[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)、[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 判定单向或双向、保密信息定义是否过宽、例外条款是否完整
2. 核对保密期限、返还/销毁义务、泄密通知时限与责任上限
3. 用 `claude-sonnet-5-6` 出修改建议，复杂跨境场景升级 `claude-opus-5-6`
4. 输出可直接发给对方的红线意见清单

## 验收清单

- [ ] 保密信息定义与例外已检查
- [ ] 期限与销毁义务明确
- [ ] 红线意见按重要性排序

## 边界与合规

- 不构成法律意见
- 涉及个人信息/数据出境时另行做合规评估

## 示例指令

```text
审这份双向 NDA，指出保密信息定义过宽、期限过长和缺少法定例外的问题。
```
