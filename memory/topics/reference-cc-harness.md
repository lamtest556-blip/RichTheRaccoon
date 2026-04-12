# CC Harness 技能包

**创建**: 2026-04-02  
**更新**: 2026-04-02  
**来源**: LearnPrompt/cc-harness-skills

---

## 概述

CC Harness 是从 Claude Code 编码 agent 代码库中提取的便携式技能包，包含 6 个可安装技能。

**仓库**: https://github.com/LearnPrompt/cc-harness-skills

**安装位置**: `~/.agents/skills/`

---

## 6 个技能

| 技能 | 功能 | 优先级 | 状态 |
|------|------|--------|------|
| **dream-memory** | 记忆整合 + 索引 + 清理 | 🔴 P0 | ✅ 已安装 |
| **memory-extractor** | 4 类记忆提取 | 🟡 P1 | ✅ 已安装 |
| **verification-gate** | 独立验证环节 | 🔴 P0 | ✅ 已安装 |
| **swarm-coordinator** | 多 Agent 分工 | 🟡 P1 | ✅ 已安装 |
| **structured-context-compressor** | 9 部分会话摘要 | 🟡 P1 | ✅ 已安装 |
| **kairos-lite** | 轻量主动任务 | 🟡 P1 | ✅ 已安装 |

---

## 核心设计理念

1. **记忆是索引，不是内容堆砌** — MEMORY.md 要简洁
2. **验证必须独立** — implementation ≠ verification
3. **多 Agent 分工要有边界** — 每个 worker 有明确 scope
4. **会话压缩要保留用户纠正** — 关键决策不能丢
5. **主动任务要有过期保护** — 不能变成失控 daemon

---

## 实施状态

| 技能 | 实施状态 | 备注 |
|------|---------|------|
| dream-memory | ⏳ 进行中 | 2026-04-02 开始 |
| verification-gate | ⏳ 待实施 | 等待 dream-memory 完成 |

---

## 对比分析

**智合实验室 vs CC Harness**：

| 方面 | 智合实验室 | CC Harness | 差距 |
|------|-----------|------------|------|
| 记忆结构 | daily/journal/weekly | MEMORY.md + topics/ | 需统一索引 |
| 验证环节 | 子代理 QA 循环 | verification-gate | 需独立验证 |
| 多 Agent | 高管团队 | swarm-coordinator | 类似 |
| 会话压缩 | working-buffer | structured-context-compressor | 需 9 部分格式 |

**详细报告**: `memory/research/cc_harness_comparison_2026-04-02.md`

---

## 相关记忆

- [对比分析报告](../research/cc_harness_comparison_2026-04-02.md)
- [记忆系统升级](project-memory-upgrade.md)

---

*最后更新：2026-04-02*
