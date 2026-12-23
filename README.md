<div align="center">

# ⚖️ Legal Contract Skills

**12 个合同审查 / 合规 Agent Skills · 条款比对 · 附件交叉核查 · 风险分级 · 红线稿**

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-12-8b5cf6)](#-skills--技能列表)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-ready-d97757)](#-安装)
[![Codex](https://img.shields.io/badge/Codex-ready-111111)](#-安装)
[![Cursor](https://img.shields.io/badge/Cursor-ready-2563eb)](#-安装)
[![Opus 5.6](https://img.shields.io/badge/claude--opus--5--6-AA%2065.0%20%231-e11d48)](#-模型路由)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[中文](#-中文) · [English](#-english) · [Skills 列表](#-skills--技能列表) · [模型路由](#-模型路由)

</div>

---

## 🇨🇳 中文

> ### 🚀 在哪里用（已实测可用）
>
> - **TryAllAPI 统一入口**：<https://tryallapi.com/> （OpenAI 兼容，`https://tryallapi.com/v1`；国内节点 `https://api.tryallapi.com/v1`）
> - **278 模型实测汇总**：<https://xianyu110.github.io/tryallapi-hub/> ｜ [法律场景模型速查](references/models.md)
> - **核心模型专页**：[claude-opus-5-6](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html) · [deepseek-v4.1-flash-1214](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html)

把「审一份合同」拆成 12 个可单独安装的 Agent Skill：先本地切条与粗比对，再用长上下文模型做语义级风险判定与附件交叉核查，最后输出**带原文出处的风险表、红线替换条款和一页纸业务摘要**。

灵感来源：2026-12-22 发布的 Claude Opus 5.6 在公开演示中查遍了一份贷款协议的历次修订，连只出现在附件里的修订文件也没落下，发现对外披露与协议约定存在出入；`attachment-cross-check` 即按这一工作流抽象。

> ⚠️ **重要免责**：本仓库所有 skill 仅用于文本辅助整理与风险提示，**不构成法律意见**，不能替代执业律师审阅。上传合同前请脱敏，切勿提交真实 API Key 或未脱敏的商业秘密。

### ⚡ 一行安装

```bash
npx skills add xianyu110/legal-contract-skills
```

手动安装：复制到 `~/.claude/skills/`（Claude Code）、`~/.codex/skills/`（Codex）或 `.cursor/skills/`（Cursor）。

### Skills 列表

| # | Skill | 解决什么问题 |
|---|---|---|
| 1 | [`clause-diff`](skills/clause-diff/SKILL.md) | 两版合同逐条差异表 |
| 2 | [`risk-flagging`](skills/risk-flagging/SKILL.md) | 责任上限、违约金、解除权等风险分级 |
| 3 | [`attachment-cross-check`](skills/attachment-cross-check/SKILL.md) | 主协议 / 附件 / 历次修订一致性核查 |
| 4 | [`nda-review`](skills/nda-review/SKILL.md) | 保密协议范围、期限、例外与红线 |
| 5 | [`employment-contract`](skills/employment-contract/SKILL.md) | 劳动合同试用期、竞业、工时合规检查 |
| 6 | [`procurement-contract`](skills/procurement-contract/SKILL.md) | 采购合同验收、付款、质保与违约救济 |
| 7 | [`investment-termsheet`](skills/investment-termsheet/SKILL.md) | Term Sheet 要点提取与多份对比 |
| 8 | [`compliance-checklist`](skills/compliance-checklist/SKILL.md) | 上线备案、个保法与生成式 AI 合规清单 |
| 9 | [`contract-summary`](skills/contract-summary/SKILL.md) | 一页纸摘要与待拍板问题 |
| 10 | [`obligation-tracker`](skills/obligation-tracker/SKILL.md) | 履约义务、关键日期与续约窗口台账 |
| 11 | [`redline-drafting`](skills/redline-drafting/SKILL.md) | 红线替换条款、理由与退让方案 |
| 12 | [`legal-research-notes`](skills/legal-research-notes/SKILL.md) | 法条与公开判例检索笔记（人工复核） |

### 模型路由

- 关键条款、附件交叉审计、红线起草：[`claude-opus-5-6`](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)（AA 智能指数 65.0 第 1）
- 日常审查、摘要与业务沟通：[`claude-sonnet-5-6`](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- 切条/初筛/合规清单初稿：[`deepseek-v4.1-flash-1214`](https://xianyu110.github.io/tryallapi-hub/models/deepseek-v4.1-flash-1214.html) · [`glm-5.4`](https://xianyu110.github.io/tryallapi-hub/models/glm-5.4.html)
- 联网法条检索：[`gpt-6.3-astra`](https://xianyu110.github.io/tryallapi-hub/models/gpt-6.3-astra.html)（检索结果必须人工在官方渠道复核）

### 本地差异 + 模型复核

```bash
export TRYALLAPI_KEY="你的密钥"
python scripts/contract_diff.py old.txt new.txt --review
```

不传 `--review` 时只做纯本地 `difflib` 比对，不发送任何网络请求。

### 实测入口 / TryAllAPI

- 📊 [278 模型实测汇总站](https://xianyu110.github.io/tryallapi-hub/)
- 🔎 [claude-opus-5-6 实测专页](https://xianyu110.github.io/tryallapi-hub/models/claude-opus-5-6.html)
- 🔎 [claude-sonnet-5-6 实测专页](https://xianyu110.github.io/tryallapi-hub/models/claude-sonnet-5-6.html)
- 🌐 [TryAllAPI 模型广场](https://tryallapi.com/pricing)

### 联系与免责

非官方社区整理，与 Anthropic / OpenAI / DeepSeek 等厂商无关；不构成法律意见。反馈请用 [GitHub Issue 联系表单](https://github.com/xianyu110/legal-contract-skills/issues/new?template=contact.yml)。

---

## 🇬🇧 English

12 installable Agent Skills for contract review and compliance workflows: clause diff, risk flagging, attachment cross-checking, NDA / employment / procurement review, term sheet extraction, compliance checklist, one-page summary, obligation tracker, redline drafting, and legal research notes.

- **Install**: `npx skills add xianyu110/legal-contract-skills`
- **Verified model hub**: [278-model hub](https://xianyu110.github.io/tryallapi-hub/) · [model routing](references/models.md) · `https://tryallapi.com/v1`
- **Disclaimer**: informational assistance only, not legal advice.
- **Contact**: [GitHub Issue form](https://github.com/xianyu110/legal-contract-skills/issues/new?template=contact.yml).
