---
name: legal-research-notes
description: 法条与公开判例检索笔记：问题拆解、来源核对与引用格式。
---

# legal-research-notes

> 法条与公开判例检索笔记：问题拆解、来源核对与引用格式。

## 何时触发

用户需要围绕某条法规或公开裁判做初步资料整理时使用。

## 模型路由

- 首选：[gpt-6.3-astra](https://xianyu110.github.io/tryallapi-hub/models/gpt-6.3-astra.html)、[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 把法律问题拆成「适用法域 / 生效时间 / 构成要件 / 例外」四栏
2. 使用联网模型 `gpt-6.3-astra` 或 `claude-sonnet-5-6` 检索官方法规与公开裁判来源
3. 逐条核对生效版本与条文编号，记录来源 URL 与访问日期
4. 输出结构化笔记：结论假设 | 依据 | 反例 | 待律师确认问题

## 验收清单

- [ ] 每条依据附官方来源与生效日期
- [ ] 标注地区与法域
- [ ] 明确列出不确定项

## 边界与合规

- AI 检索可能引用废止条文或虚构案例，**所有法条与案号必须人工在官方渠道复核**
- 不构成法律意见

## 示例指令

```text
整理「生成式 AI 服务标识义务」在中国大陆的现行规定与官方来源，标出生效日期。
```
