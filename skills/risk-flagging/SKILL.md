---
name: risk-flagging
description: 合同风险条款分级标注：责任上限、违约金、解除权、管辖与知识产权。
---

# risk-flagging

> 合同风险条款分级标注：责任上限、违约金、解除权、管辖与知识产权。

## 何时触发

用户要快速审一份合同、给业务方看风险清单时使用。

## 模型路由

- 首选：[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)、[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 按风险清单逐项扫描：责任上限、赔偿范围、违约金、单方解除、自动续约、管辖、IP 归属
2. 用 `claude-opus-5-6` 给出等级（高/中/低）、原文依据与建议谈判口径
3. 用 `claude-sonnet-5-6` 生成一页纸业务摘要，方便非法律同事阅读
4. 输出风险总表与优先谈判 TOP 5

## 验收清单

- [ ] 每条风险附原文条款号
- [ ] 风险等级有判定理由
- [ ] 有可执行的谈判建议

## 边界与合规

- 风险分级为辅助判断，不替代律师意见
- 不同法域（含中国香港/中国台湾/中国澳门及境外）适用规则不同，需注明适用法律

## 示例指令

```text
审这份 SaaS 服务协议，按高/中/低列出责任与数据相关风险，并给出谈判建议。
```
