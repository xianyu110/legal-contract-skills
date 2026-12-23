# 法律场景模型路由速查（TryAllAPI 实测快照 2026-12-23）

| 模型 ID | 厂商 | 上架日期 | unit_price | 分组倍率(入/出) | 适合场景 | 实测专页 |
|---|---|---|---:|---|---|---|
| `claude-opus-5-6` | Anthropic | 2026-12-22 | $4 | 2 / 5 | 对话,工具,识图,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) |
| `claude-sonnet-5-6` | Anthropic | 2026-12-22 | $2 | 1 / 5 | 对话,识图,工具,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html) |
| `deepseek-v4.1-flash-1214` | DeepSeek | 2026-12-16 | $0.3 | 0.15 / 4 | 对话,工具,思考,识图,1M | [查看](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html) |
| `gpt-6.3-astra` | OpenAI | 2026-12-12 | $8 | 4 / 5 | 对话,工具,识图,思考,1M,联网 | [查看](https://xianyu110.github.io/tryallapi-hub/models/gpt-6.3-astra.html) |
| `glm-5.4` | ChatGLM | 2026-12-02 | $1.4 | 0.7 / 3.14285714286 | 对话,工具,识图 | [查看](https://xianyu110.github.io/tryallapi-hub/models/glm-5.4.html) |

## 口径提醒

实际扣费 = `unit_price` × 令牌分组倍率。长合同建议先用低成本模型做切条与初筛（`deepseek-v4.1-flash-1214` / `glm-5.4`），关键条款与附件交叉审计再交给 `claude-opus-5-6`。

**合规边界**：本仓库全部 skill 仅用于文本辅助整理，不构成法律意见；上传合同前请脱敏，重要结论必须由执业律师复核。
