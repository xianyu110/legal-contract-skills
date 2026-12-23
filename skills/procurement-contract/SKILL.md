---
name: procurement-contract
description: 采购与供应商合同审查：交付验收、质保、付款节点与违约救济。
---

# procurement-contract

> 采购与供应商合同审查：交付验收、质保、付款节点与违约救济。

## 何时触发

用户要签采购、外包或供应商协议时使用。

## 模型路由

- 首选：[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)、[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 核对标的规格、交付时间、验收标准与异议期
2. 检查付款节点是否与验收挂钩、质保期与售后响应 SLA
3. 审查违约金上限、解除权、转包限制与知识产权归属
4. 用 `claude-opus-5-6` 汇总谈判优先级与替代条款

## 验收清单

- [ ] 验收标准可量化
- [ ] 付款与验收已绑定
- [ ] 违约救济双向平衡

## 边界与合规

- 不构成法律意见
- 涉及大额采购或关键供应商需律师与业务共同确认

## 示例指令

```text
审这份设备采购合同，重点看验收、付款、质保和违约金条款是否偏袒供应商。
```
