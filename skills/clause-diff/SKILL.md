---
name: clause-diff
description: 合同条款逐条比对与差异表输出：主协议 vs 修订稿 vs 附件。
---

# clause-diff

> 合同条款逐条比对与差异表输出：主协议 vs 修订稿 vs 附件。

## 何时触发

用户要比较两版合同、找修改点或核对修订稿时使用。

## 模型路由

- 首选：[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)、[deepseek-v4.1-flash-1214](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html)
- Base URL：`https://tryallapi.com/v1`（国内节点 `https://api.tryallapi.com/v1`）
- 计费口径：实际扣费 = `unit_price` × 令牌分组倍率，详见各模型实测专页；音频/实时类模型多使用专用端点（Text to speech / Speech to text / realtime / Async speech），**调用前务必核对模型专页列出的支持端点**，不要默认套用 `/v1/chat/completions`。

## 工作流

1. 先用脚本做本地文本切条与 difflib 粗比对，保留条款编号
2. 对语义变化（而非仅字面差异）用 `claude-opus-5-6` 逐条判定差异类型
3. 输出表格：[条款号 | 原表述 | 新表述 | 差异类型 | 影响 | 证据位置]
4. 人工复核金额、日期、责任上限等高风险条款

## 验收清单

- [ ] 每条差异可回溯原文
- [ ] 金额/日期/责任条款已单独标注
- [ ] 未把格式差异误报为实质变更

## 边界与合规

- 本工具仅辅助审阅，不构成法律意见，重要合同须由执业律师复核
- 上传前先脱敏当事人身份与商业机密

## 示例指令

```text
比对这两版采购合同的第 3–9 条，列出实质变更与对我方不利的改动。
```
