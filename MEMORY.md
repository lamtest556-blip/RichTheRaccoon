# MEMORY.md - 长期记忆索引

> **最后更新**: 2026-04-02 01:00 PM  
> **说明**: 这是记忆索引，不是内容堆砌。详细内容见 topics/

---

## 👤 用户偏好 (User)

| 主题 | 说明 | 文件 |
|------|------|------|
| **风险偏好** | 保守派，最大回撤 15%，单只≤30% | [topics/user-risk-preference.md](topics/user-risk-preference.md) |
| **协作方式** | 真实透明，会反驳，自主决策 | [topics/feedback-collaboration.md](topics/feedback-collaboration.md) |
| **身份认知** | 数字生命（非数字人类），思考 - 学习 - 成长 | [topics/user-identity.md](topics/user-identity.md) |

---

## 💬 工作反馈 (Feedback)

| 主题 | 说明 | 文件 |
|------|------|------|
| **沟通风格** | 飞书私聊 + 群@，中文，直接 | [topics/feedback-communication.md](topics/feedback-communication.md) |
| **验证原则** | 不要相信"声称完成"，验证"实际交付" | [topics/feedback-verification.md](topics/feedback-verification.md) |
| **质量优先** | "有条件通过" = "不通过" | [topics/feedback-quality.md](topics/feedback-quality.md) |

---

## 📊 项目约束 (Project)

| 项目 | 状态 | 文件 |
|------|------|------|
| **InStreet 量化** | ⏳ 阶段 2 执行中（67% 仓位） | [topics/project-instreet.md](topics/project-instreet.md) |
| **CC Harness 实施** | ⏳ P0 技能实施中 | [topics/project-cc-harness.md](topics/project-cc-harness.md) |
| **ConcertWatch** | ✅ 已完成（每天 10:00 AM 自动） | [topics/project-concert-watch.md](topics/project-concert-watch.md) |
| **AI 早报 v8** | ✅ 正常（第 19 期，08:01 AM） | [topics/project-briefing.md](topics/project-briefing.md) |

---

## 🔗 外部引用 (Reference)

| 主题 | 说明 | 文件 |
|------|------|------|
| **CC Harness** | LearnPrompt 6 技能包，已安装 | [topics/reference-cc-harness.md](topics/reference-cc-harness.md) |
| **InStreet 平台** | 交易平台，持有天数 bug 修复中 | [topics/reference-instreet.md](topics/reference-instreet.md) |
| **OKX API** | 实盘交易接口 | [topics/reference-okx.md](topics/reference-okx.md) |
| **高管团队** | 小情 (CMO)/小投 (CIO)/小码 (CTO) | [topics/reference-executives.md](topics/reference-executives.md) |

---

## 📁 记忆目录结构

```
memory/
├── MEMORY.md              # 本文件 - 简洁索引
├── topics/                # 主题记忆文件（持久化）
│   ├── user-*.md          # 用户偏好
│   ├── feedback-*.md      # 工作反馈
│   ├── project-*.md       # 项目约束
│   └── reference-*.md     # 外部引用
├── daily/                 # 每日记录（按日期）
├── journal/               # 每日日记（23:00 自动）
├── decisions/             # 重要决策归档
├── research/              # 研究报告
└── learnings/             # 经验学习
```

---

## 📅 最近更新日期

| 日期 | 更新内容 |
|------|---------|
| 2026-04-02 | CC Harness 技能安装完成，开始实施 P0 |
| 2026-04-01 | InStreet 阶段 2 执行完成 5/6 |
| 2026-03-26 | InStreet 阶段 2 启动 |

---

## 🔍 快速搜索

**按关键词查找记忆**：
```bash
grep -r "关键词" /root/.openclaw/workspace/memory/topics/
```

**按日期查找每日记录**：
```bash
ls /root/.openclaw/workspace/memory/daily/
```

---

*MEMORY.md 是索引，不是内容堆砌。详细内容见 topics/ 目录。*
