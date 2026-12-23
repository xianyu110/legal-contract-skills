---
name: employment-contract
description: 劳动合同与员工手册合规检查：试用期、工时、加班、竞业与社保。
---

# employment-contract

> 劳动合同与员工手册合规检查：试用期、工时、加班、竞业与社保。

## 何时触发

HR 或企业主要审查劳动合同/员工手册条款时使用。

## 模型路由

- 首选：[claude-sonnet-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)、[glm-5.4](https://xianyu110.github.io/tryallapi-hub/models/glm-5.4.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 逐项核对试用期长度与工资下限、工时与加班费口径、休假、社保与解除条件
2. 标记竞业限制范围/补偿、违约金等可能无效或需调整的表述
3. 用 `claude-sonnet-5-6` 生成修订建议，并附需人工核对的法条清单
4. 输出风险表与待办清单

## 验收清单

- [ ] 关键条款逐项勾选
- [ ] 标注需核对的最新法规
- [ ] 给出可直接替换的条款草稿

## 边界与合规

- 劳动法规地区差异与更新频繁，输出必须由法务/律师复核
- 不得用本 skill 替代正式劳动合同模板

## 示例指令

```text
审这份劳动合同，标出试用期、竞业限制与加班约定中的合规风险。
```
