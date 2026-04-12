# CC Harness 设计模式溯源

**日期**: 2026-04-04  
**来源**: CC Harness source-notes + Claude Code 公开信息

---

## 🔍 源码可访问性

**Claude Code 官方仓库**: `anthropics/claude-code`
- 仓库公开 ✅
- 源码细节 ❌（`src/` 目录 404）
- 原因：Anthropic 未完全开源内部实现

**CC Harness 价值**：
> LearnPrompt/cc-harness-skills 已经做了"反向工程"工作——
> 从公开文档、行为观察、泄露片段中提取设计模式，
> 然后重写为 portable skills。

---

## 📚 6 技能设计溯源

### 1. dream-memory

**Claude Code 源码位置**（来自 source-notes）:
- `src/services/autoDream/autoDream.ts`
- `src/services/autoDream/consolidationPrompt.ts`
- `src/memdir/memdir.ts`

**核心设计**:
- 自动记忆整理（auto-dream）
- 索引 + topics 结构
- 不存储代码状态事实

**CC Harness 提取决策**:
- ✅ 保留：工作流程和 gating 思想
- ❌ 丢弃：Anthropic-specific feature flags 和 analytics
- 🔄 替换：用纯 helper 脚本 + portable prompt 替换 host-specific 逻辑

**智合实验室应用**:
```python
# scripts/dream_memory_cleanup.py — 已实现
# scripts/dream_memory_fix.py — 已实现
```

---

### 2. verification-gate

**Claude Code 概念来源**:
- forked agent review flows
- task-based separation between implementation and verification
- stricter internal prompt rules around honesty and explicit validation

**核心设计**:
- 验证独立于实现
- read-only 审查模式
- "findings first" 输出格式
- 不信任"声称完成"

**CC Harness 提取决策**:
- ✅ 保留：verifier read-only 行为
- ✅ 保留："findings first" 输出
- ❌ 丢弃：host-specific task APIs

**智合实验室应用**:
```markdown
# docs/verification-gate.md — 已创建
# AGENTS.md — 已更新
```

---

### 3. structured-context-compressor

**Claude Code 源码位置**:
- `src/services/compact/prompt.ts`
- `src/services/compact/compact.ts`
- `src/query.ts`

**核心设计**:
- 9 部分会话摘要格式
- 用户消息逐字保留
- 压缩技术细节，扩展决策

**CC Harness 提取决策**:
- ✅ 保留：9-section 结构
- ✅ 保留：用户消息强调
- ❌ 丢弃：host-specific cache-editing 和 transcript-boundary 机制

**智合实验室应用**:
```markdown
# 待实施：升级 working-buffer.md 为 9 部分格式
```

---

### 4. swarm-coordinator

**Claude Code 源码位置**:
- `src/tasks/InProcessTeammateTask/`
- `src/utils/swarm/permissionSync.ts`
- teammate mailbox 和 leader-mediated permission patterns

**核心设计**:
- coordinator-worker 角色分离
- research → synthesis → implementation → verification 流程
- 权限同步和 mailbox 机制

**CC Harness 提取决策**:
- ✅ 保留：coordinator-worker 分离
- ✅ 保留：4 阶段流程
- ❌ 丢弃：pane management 和 AppleScript automation

**智合实验室应用**:
```markdown
# 高管团队（小投/小码/小情）— 类似设计
# 待实施：明确定义 4 种工人角色边界
```

---

### 5. memory-extractor

**Claude Code 源码位置**:
- `src/services/extractMemories/extractMemories.ts`
- `src/services/extractMemories/prompts.ts`
- `src/memdir/memoryTypes.ts`

**核心设计**:
- 4 类记忆分类（user/feedback/project/reference）
- 不记忆代码状态事实
- 按主题组织，非时间线

**CC Harness 提取决策**:
- ✅ 保留：4-type taxonomy
- ✅ 保留："do not remember code-state facts" 规则
- 🔄 替换：用 manual/scheduler 替换 hook 时机

**智合实验室应用**:
```markdown
# MEMORY.md topics/ — 已对齐 4 类分类
```

---

### 6. kairos-lite

**Claude Code 源码位置**:
- `src/tools/SleepTool/`
- `src/tools/BriefTool/`
- `src/tools/ScheduleCronTool/`
- `src/tools.ts`

**核心设计**:
- sleep/brief/schedule/expiry 核心循环
- 轻量级主动任务
- 过期保护（不变成失控 daemon）

**CC Harness 提取决策**:
- ✅ 保留：核心 4 要素
- ❌ 丢弃：Anthropic-only feature gating 和 push-notification 内部逻辑
- 🔄 替换：用 portable job spec 表达主动任务

**智合实验室应用**:
```markdown
# HEARTBEAT.md — 已有定时检查
# 待实施：添加过期保护（>24 小时无响应→通知 Lam）
```

---

## 🎯 学习收获

### 设计模式共性

| 模式 | Claude Code | CC Harness | 智合实验室 |
|------|------------|------------|-----------|
| **记忆索引** | memdir.ts | MEMORY.md + topics/ | ✅ 已实现 |
| **独立验证** | forked review | verification-gate | ✅ 已实施 |
| **会话压缩** | compact.ts | 9 部分格式 | ⏳ 待升级 |
| **多 Agent** | InProcessTeammateTask | swarm-coordinator | ✅ 高管团队 |
| **记忆分类** | memoryTypes.ts | 4 类分类 | ✅ 已对齐 |
| **主动任务** | Sleep/Brief/Schedule | kairos-lite | ✅ Heartbeat |

### CC Harness 提取质量评估

| 维度 | 评分 | 说明 |
|------|------|------|
| **完整性** | ⭐⭐⭐⭐ | 6 技能覆盖核心设计模式 |
| **可移植性** | ⭐⭐⭐⭐⭐ | 完全 host-agnostic |
| **可理解性** | ⭐⭐⭐⭐ | SKILL.md + prompt 模板 + source-notes |
| **可操作性** | ⭐⭐⭐⭐ | 有 scripts/ 和示例 |

**结论**: CC Harness 是高质量的"设计模式提取"，不需要原始源码也能学习核心思想。

---

## 🚀 下一步：实践阶段

**P0 已实施**:
- ✅ dream-memory 清理脚本
- ✅ verification-gate 验证文档

**P1 待实施**:
- [ ] structured-context-compressor（9 部分格式升级 working-buffer）
- [ ] kairos-lite（Heartbeat 过期保护）
- [ ] swarm-coordinator（高管角色边界定义）
- [ ] memory-extractor（过滤规则完善）

**实践目标**:
> 用刚学的技能解决实际问题，不是继续"学习"。

---

*最后更新：2026-04-04 18:45 PM*
