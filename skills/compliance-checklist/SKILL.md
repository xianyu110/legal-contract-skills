---
name: compliance-checklist
description: 产品上线合规清单：ICP/公安备案、个保法、生成式 AI 备案与第三方 API 披露。
---

# compliance-checklist

> 产品上线合规清单：ICP/公安备案、个保法、生成式 AI 备案与第三方 API 披露。

## 何时触发

产品在中国大陆上线前需要做合规自查时使用。

## 模型路由

- 首选：[deepseek-v4.1-flash-1214](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html)、[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 按产品形态列出备案、隐私政策、用户协议、数据采集与第三方 SDK 清单
2. 如使用生成式 AI 或第三方模型 API，核对服务提供方、数据留存与标识要求
3. 与已有 [golive-china-skills](https://github.com/xianyu110/golive-china-skills) 的官方来源清单交叉核对
4. 用 `deepseek-v4.1-flash-1214` 低成本生成初稿，`claude-opus-5-6` 复核高风险项

## 验收清单

- [ ] 备案项按产品形态勾选
- [ ] 第三方 API 与数据处理已披露
- [ ] 每条附官方核验入口

## 边界与合规

- 合规要求会更新，必须以监管机构最新公告为准
- 本 skill 不构成法律意见

## 示例指令

```text
我们是一个接入第三方大模型的中文 SaaS，列出上线前必须完成的备案与隐私合规清单。
```
