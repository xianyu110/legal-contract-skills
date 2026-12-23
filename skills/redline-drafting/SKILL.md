---
name: redline-drafting
description: 红线修改稿起草：给出替换条款、修改理由与谈判退让空间。
---

# redline-drafting

> 红线修改稿起草：给出替换条款、修改理由与谈判退让空间。

## 何时触发

用户要向对方发修改意见、需要可直接粘贴的条款文本时使用。

## 模型路由

- 首选：[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)、[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 基于风险清单确定「必须改 / 可交换 / 可接受」三档
2. 用 `claude-opus-5-6` 逐条起草替换文本，保持原合同术语与编号风格
3. 每条附修改理由（商业理由 + 风险依据）与备选退让方案
4. 输出红线对照表与可直接发送的邮件说明

## 验收清单

- [ ] 替换条款可直接粘贴
- [ ] 每条有理由与备选方案
- [ ] 未改动条款保持原样

## 边界与合规

- 修改文本须经律师确认后再发送
- 不要在对外文件中暴露内部底线

## 示例指令

```text
把责任上限改为「不超过过去 12 个月已付服务费」，给出三条递进退让方案。
```
