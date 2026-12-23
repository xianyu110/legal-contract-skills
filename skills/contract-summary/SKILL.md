---
name: contract-summary
description: 一页纸合同摘要：交易结构、关键数字、义务与待决事项。
---

# contract-summary

> 一页纸合同摘要：交易结构、关键数字、义务与待决事项。

## 何时触发

管理层或业务方需要快速读懂一份长合同时使用。

## 模型路由

- 首选：[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)、[gemini-helium](https://xianyu110.github.io/tryallapi-hub/models/gemini-helium.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 抽取主体、标的、金额、期限、付款、交付、违约、管辖 8 类核心字段
2. 用 `claude-sonnet-5-6` 生成一页纸摘要与「需拍板的 5 个问题」
3. 所有数字与日期回链原文条款号，禁止推断未写明的内容
4. 标注「未约定 / 不明确」项，避免把沉默当成同意

## 验收清单

- [ ] 8 类核心字段齐全
- [ ] 数字与日期带出处
- [ ] 未约定项已显式标注

## 边界与合规

- 摘要不替代全文阅读
- 重要决策需法务复核

## 示例指令

```text
把这份 40 页服务合同压成一页纸摘要，并列出管理层需要拍板的 5 个问题。
```
