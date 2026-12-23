---
name: obligation-tracker
description: 履约义务与关键日期抽取：付款日、交付日、通知期与续约窗口。
---

# obligation-tracker

> 履约义务与关键日期抽取：付款日、交付日、通知期与续约窗口。

## 何时触发

合同签署后需要建台账、跟踪履约节点时使用。

## 模型路由

- 首选：[glm-5.4](https://xianyu110.github.io/tryallapi-hub/models/glm-5.4.html)、[deepseek-v4.1-flash-1214](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 抽取所有带日期或触发条件的义务，标准化为 [事项 | 责任方 | 截止日 | 前置条件 | 违约后果]
2. 换算相对期限（如「验收后 15 个工作日」）为待确认日历提醒
3. 用 `glm-5.4` 批量抽取并导出 CSV/JSON，供日历或项目管理工具导入
4. 对「自动续约提前通知窗口」单独高亮

## 验收清单

- [ ] 台账字段完整可导入
- [ ] 相对期限已标注计算基准
- [ ] 自动续约窗口已高亮

## 边界与合规

- 相对期限的节假日规则需人工确认
- 台账仅作提醒，不构成履约确认

## 示例指令

```text
从这份合同抽取所有付款、交付和通知义务，导出 CSV 并标出自动续约通知截止日。
```
