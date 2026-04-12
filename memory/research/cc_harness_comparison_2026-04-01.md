# CC Harness vs 智合实验室 技能对比报告

> **分析人**: 阿尔法 (CIO)  
> **分析时间**: 2026-04-01 22:00 PM  
> **任务截止**: 2026-04-02 12:00 PM  
> **状态**: ✅ 完成

---

## 📋 执行摘要

**CC Harness Skills** 是一个标准化的 Agent 技能包，包含 6 个核心技能，设计目标是**跨平台复用**（Claude Code / Codex / OpenClaw）。

**核心发现**:
| 维度 | CC Harness | 智合实验室 | 差距评估 |
|------|------------|------------|----------|
| 技能数量 | 6 个通用技能 | 20+ 个垂直技能 | 🟢 我们更丰富 |
| 标准化程度 | 高（统一 SKILL.md 结构） | 中（结构不统一） | 🟡 需改进 |
| 跨平台性 | 强（3 平台兼容） | 弱（绑定飞书/OpenClaw） | 🟡 需改进 |
| 记忆管理 | 系统化（4 类记忆） | 文件化（memory/目录） | 🟡 需学习 |
| 质量保证 | 独立验证环节 | 代码审查技能 | 🟢 我们有实现 |
| 多代理协调 | 显式分工模式 | 隐式 sessions_spawn | 🟡 需学习 |

**建议优先级**:
1. 🔴 学习 `dream-memory` — 改进我们的记忆管理
2. 🔴 学习 `verification-gate` — 增强任务验收质量
3. 🟡 学习 `structured-context-compressor` — 改进会话交接
4. 🟡 学习 `swarm-coordinator` — 优化多代理协作
5. ⚪ 暂缓 `kairos-lite` — 我们的 HEARTBEAT 已覆盖
6. ⚪ 暂缓 `memory-extractor` — 与 dream-memory 功能重叠

---

## 📚 CC Harness 6 技能详解

### 1. CC Dream Memory

**功能**: 将日志、会话、主题记忆整合为简洁的记忆索引

**核心设计**:
```
- MEMORY.md = 索引（非内容堆砌）
- 主题文件 = 持久化记忆
- 规则：合并优于新建，绝对日期优于相对日期
```

**使用场景**:
- ✅ 夜间/手动记忆清理
- ✅ 合并重叠记忆
- ✅ 标准化日期格式
- ❌ 不用于保存单次新记忆
- ❌ 不用于保存易变的代码状态

**脚本**: `dream_memory.py`

---

### 2. CC Memory Extractor

**功能**: 从最近对话中提取 4 类持久记忆

**4 类记忆**:
| 类型 | 说明 | 示例 |
|------|------|------|
| user | 用户偏好 | "喜欢简洁报告，不要冗长" |
| feedback | 工作反馈 | "代码审查要先看风险" |
| project | 项目约束 | "预算 50 万，截止 Q3" |
| reference | 外部引用 | "GitHub 仓库链接" |

**明确排除**:
- ❌ 代码结构/文件位置（易变）
- ❌ 短期任务状态（属于计划）
- ❌ 重复记忆（先检查现有主题）

**脚本**: `memory_manifest.py`

---

### 3. CC Verification Gate

**功能**: 实现后独立验证环节，区分"声称完成"vs"验证完成"

**验证规则**:
```
- 默认只读（不修改代码）
- 发现优先（先列问题）
- 不暗示未运行的验证
- 明确区分：verified / unverified / failed
```

**使用场景**:
- ✅ 实现后验证
- ✅ 检查测试是否真实运行
- ✅ 发现边界情况
- ✅ 回归检查

**脚本**: `verification_context.py`

---

### 4. CC Swarm Coordinator

**功能**: 多代理协调，将大任务拆分为研究/综合/实现/验证

**核心原则**:
```
Coordinator 职责：规划、路由、综合
Worker 职责：有边界的执行
```

**Worker 类型**:
- research（研究）
- synthesis（综合）
- implementation（实现）
- verification（验证）

**使用场景**:
- ✅ 大型代码库探索
- ✅ 跨文件 bug 追踪
- ✅ 并行研究/审查
- ❌ 简单编辑
- ❌ 紧急阻塞任务

**脚本**: `task_board.py`

---

### 5. CC Structured Context Compressor

**功能**: 将长对话压缩为 9 部分延续摘要

**9 部分结构**:
1. primary request and intent（核心请求和意图）
2. key technical concepts（关键技术概念）
3. files and code sections（文件和代码段）
4. errors and fixes（错误和修复）
5. problem solving（问题解决）
6. **all user messages**（所有用户消息）⭐ 最高优先级
7. pending tasks（待办任务）
8. current work（当前工作）
9. next aligned step（下一步）

**核心规则**:
> 保留所有用户消息或等效内容，不要压缩掉改变工作方向的纠正

**脚本**: `render_template.py`

---

### 6. CC Kairos Lite

**功能**: 轻量级主动模式，带调度/睡眠/简报/过期保护

**最小构建块**:
- sleep/wait
- schedule/automation trigger
- brief output channel
- expiry/renewal

**使用场景**:
- ✅ 定期仓库巡逻
- ✅ 无人跟进检查
- ✅ 后台工作后简报
- ✅ 带过期的主动任务
- ❌ 无限制的永久守护进程
- ❌ 无用户同意的后台修改

**脚本**: `job_spec.py`

---

## 📊 智合实验室现有技能对比

### 技能目录结构

```
~/.agents/skills/
├── agent-reach/           # 全网搜索（16 平台）
├── code-review/           # 代码审查
├── lark-base/             # 飞书多维表格
├── lark-calendar/         # 飞书日历
├── lark-contact/          # 飞书通讯录
├── lark-doc/              # 飞书文档
├── lark-drive/            # 飞书云盘
├── lark-event/            # 飞书事件订阅
├── lark-im/               # 飞书即时通讯
├── lark-mail/             # 飞书邮箱
├── lark-minutes/          # 飞书妙记
├── lark-openapi-explorer/ # 飞书 API 探索
├── lark-shared/           # 飞书共享基础
├── lark-sheets/           # 飞书表格
├── lark-skill-maker/      # 飞书 Skill 创建
├── lark-task/             # 飞书任务
├── lark-vc/               # 飞书视频会议
├── lark-whiteboard/       # 飞书画板
├── lark-wiki/             # 飞书知识库
├── lark-workflow-meeting-summary/  # 会议纪要工作流
└── lark-workflow-standup-report/   # 日程待办摘要
```

### 对比分析

#### 1️⃣ 记忆管理

| 维度 | CC Harness | 智合实验室 |
|------|------------|------------|
| 实现 | `dream-memory` + `memory-extractor` | `memory/` 目录（文件化） |
| 分类 | 4 类（user/feedback/project/reference） | 4 类（research/warnings/decisions/daily） |
| 索引 | `MEMORY.md` 简洁索引 | 无统一索引 |
| 清理 | 自动合并/去重/日期标准化 | 手动维护 |
| 脚本 | `dream_memory.py` | 无 |

**差距**: 🟡 我们有记忆目录，但缺少系统化清理和索引机制

**改进建议**:
```
1. 引入 MEMORY.md 索引文件
2. 学习 dream-memory 的合并/去重逻辑
3. 增加日期标准化（相对→绝对）
4. 添加记忆过期检查
```

---

#### 2️⃣ 质量保证

| 维度 | CC Harness | 智合实验室 |
|------|------------|------------|
| 实现 | `verification-gate` | `code-review` skill |
| 时机 | 实现后独立验证 | PR/代码提交时审查 |
| 模式 | 只读挑战模式 | 主动审查 + 修复建议 |
| 输出 | verified/unverified/failed | 审查报告 + 修复 PR |
| 脚本 | `verification_context.py` | 依赖 CodeRabbit |

**差距**: 🟢 我们有 code-review 技能，功能更丰富（可自动修复）

**改进建议**:
```
1. 学习 verification-gate 的"只读挑战"模式
2. 在 code-review 前增加独立验证环节
3. 明确区分 verified vs unverified 状态
```

---

#### 3️⃣ 多代理协调

| 维度 | CC Harness | 智合实验室 |
|------|------------|------------|
| 实现 | `swarm-coordinator` | `sessions_spawn` + `subagents` |
| 分工 | 显式（research/synthesis/implementation/verification） | 隐式（任务驱动） |
| 协调器 | 专职 coordinator | 主 agent 兼任 |
| 边界 | Worker 有明确所有权 | 边界模糊 |
| 脚本 | `task_board.py` | 无 |

**差距**: 🟡 我们有多代理能力，但缺少显式分工模式

**改进建议**:
```
1. 学习 swarm-coordinator 的分工模式
2. 增加 task_board 生成脚本
3. 明确 coordinator vs worker 职责边界
4. 在 gh-issues skill 中应用分工模式
```

---

#### 4️⃣ 上下文压缩

| 维度 | CC Harness | 智合实验室 |
|------|------------|------------|
| 实现 | `structured-context-compressor` | `sessions_history` |
| 结构 | 9 部分标准模板 | 原始消息列表 |
| 用户消息 | 全部保留（最高优先级） | 可选 includeTools |
| 用途 | 会话交接/长对话延续 | 历史记录查询 |
| 脚本 | `render_template.py` | 无 |

**差距**: 🟡 我们有历史记录，但缺少结构化压缩

**改进建议**:
```
1. 学习 9 部分压缩模板
2. 特别关注"保留所有用户消息"原则
3. 增加会话交接专用压缩功能
4. 在长任务中自动触发压缩
```

---

#### 5️⃣ 主动任务

| 维度 | CC Harness | 智合实验室 |
|------|------------|------------|
| 实现 | `kairos-lite` | `HEARTBEAT.md` |
| 调度 | cron 表达式 | 心跳轮询 |
| 输出 | 简报模式 | 心跳确认 |
| 过期保护 | 有 expiry 机制 | 无 |
| 脚本 | `job_spec.py` | 无 |

**差距**: 🟢 我们有 HEARTBEAT 机制，功能覆盖 kairos-lite

**改进建议**:
```
1. 学习 kairos-lite 的 expiry 机制
2. 增加简报模式（简洁输出）
3. 支持 cron 表达式调度
```

---

## 🎯 核心差距总结

### 优势（智合实验室领先）

| 领域 | 说明 |
|------|------|
| **垂直集成** | 20+ 飞书原生技能，深度集成 |
| **代码审查** | code-review 技能可自动修复 |
| **主动任务** | HEARTBEAT 机制成熟 |
| **全网搜索** | agent-reach 支持 16 平台 |

### 劣势（需向 CC Harness 学习）

| 领域 | 差距 | 优先级 |
|------|------|--------|
| **记忆管理** | 缺少索引/清理/标准化 | 🔴 高 |
| **质量保证** | 缺少独立验证环节 | 🔴 高 |
| **多代理分工** | 缺少显式 coordinator 模式 | 🟡 中 |
| **上下文压缩** | 缺少结构化模板 | 🟡 中 |
| **标准化** | SKILL.md 结构不统一 | 🟡 中 |

---

## 📋 改进计划

### 阶段 1：记忆管理升级（本周）

```
目标：引入 dream-memory 核心理念

行动:
1. 创建 MEMORY.md 索引文件
2. 编写记忆清理脚本（参考 dream_memory.py）
3. 实现日期标准化（相对→绝对）
4. 增加记忆合并/去重逻辑

产出:
- memory/README.md（使用规范）
- scripts/cleanup_memory.py
- MEMORY.md 模板
```

### 阶段 2：验证环节增强（下周）

```
目标：在 code-review 前增加独立验证

行动:
1. 创建 verification-gate skill
2. 实现只读挑战模式
3. 明确 verified/unverified/failed 状态
4. 集成到 gh-issues 工作流

产出:
- skills/verification-gate/SKILL.md
- scripts/verification_context.py
- gh-issues 工作流更新
```

### 阶段 3：多代理分工（下周）

```
目标：引入 swarm-coordinator 模式

行动:
1. 创建 swarm-coordinator skill
2. 实现 task_board 生成脚本
3. 明确 coordinator/worker 职责
4. 在大型任务中试点

产出:
- skills/swarm-coordinator/SKILL.md
- scripts/task_board.py
- gh-issues 多代理模式
```

### 阶段 4：上下文压缩（下周）

```
目标：实现 9 部分结构化压缩

行动:
1. 创建 structured-context-compressor skill
2. 实现 9 部分模板
3. 特别保护用户消息
4. 集成到 sessions_history

产出:
- skills/structured-context-compressor/SKILL.md
- scripts/render_template.py
- sessions_history 增强
```

---

## 📊 技能标准化建议

### CC Harness SKILL.md 结构

```markdown
---
name: <skill-name>
description: <一句话描述>
---

# <Skill Name>

## Use It For
- ✅ 使用场景 1
- ✅ 使用场景 2

## Avoid It For
- ❌ 不适用场景 1
- ❌ 不适用场景 2

## Quick Start
```bash
python3 {baseDir}/scripts/xxx.py --args
```

## Core Rules
- 规则 1
- 规则 2

## Supporting Files
- Prompt template: references/prompt-template.md
- Source notes: references/source-notes.md
- Helper script: scripts/xxx.py
```

### 智合实验室技能结构现状

```markdown
# 技能名称

描述...

## 触发场景
当用户...时使用

## 核心功能
1. ...
2. ...

## 使用方法
```bash
lark-cli <command>
```

## 注意事项
...
```

### 标准化改进

```
1. 增加 YAML front matter（name/description）
2. 明确 Use It For / Avoid It For
3. 增加 Quick Start 脚本示例
4. 增加 Core Rules 章节
5. 增加 Supporting Files 清单
```

---

## 🎯 最终结论

> **CC Harness 的核心价值不是技能本身，而是标准化和跨平台设计理念。**

### 学习重点

1. **记忆管理** — dream-memory 的索引 + 清理模式
2. **质量保证** — verification-gate 的独立验证环节
3. **多代理分工** — swarm-coordinator 的显式协调模式
4. **上下文压缩** — 9 部分模板 + 用户消息保护
5. **标准化** — 统一 SKILL.md 结构

### 保持优势

1. **垂直集成** — 飞书 20+ 技能是核心竞争力
2. **代码审查** — code-review 自动修复能力
3. **主动任务** — HEARTBEAT 机制成熟
4. **全网搜索** — agent-reach 16 平台支持

### 行动建议

```
立即行动（本周）:
✅ 创建 MEMORY.md 索引
✅ 编写记忆清理脚本
✅ 设计 verification-gate skill

短期行动（下周）:
✅ 实现 verification-gate
✅ 实现 swarm-coordinator
✅ 实现 structured-context-compressor

中期行动（本月）:
✅ 标准化现有 SKILL.md 结构
✅ 增加脚本工具支持
✅ 发布到 ClawHub
```

---

_阿尔法 | CIO 智合实验室_  
_2026-04-01 22:15 PM_
