# CC Harness 6 技能学习笔记

**学习日期**: 2026-04-04  
**来源**: LearnPrompt/cc-harness-skills  
**学习方式**: 精读 SKILL.md + Prompt 模板 + Source Notes

---

## 完整技能映射（来自 Claude Code 源码）

| 技能 | Claude Code 源码位置 | 提取决策 |
|------|-------------------|---------|
| **dream-memory** | `src/services/autoDream/autoDream.ts`<br>`src/services/autoDream/consolidationPrompt.ts`<br>`src/memdir/memdir.ts` | 保留工作流和 gating 思想<br>丢弃 Anthropic 特性标志和分析<br>用纯 helper 脚本 + portable prompt 替换 |
| **verification-gate** | forked agent review flows<br>task-based separation | 保留 read-only 验证行为<br>保留"findings first"输出<br>避免 host-specific task APIs |
| **structured-context-compressor** | `src/services/compact/prompt.ts`<br>`src/services/compact/compact.ts`<br>`src/query.ts` | 保留 9 部分结构<br>保留用户消息强调<br>丢弃 host-specific cache 编辑 |
| **swarm-coordinator** | `src/tasks/InProcessTeammateTask/`<br>`src/utils/swarm/permissionSync.ts` | 保留 coordinator-worker 角色分离<br>保留 research→synthesis→implementation→verification<br>丢弃 pane 管理和 AppleScript |
| **memory-extractor** | `src/services/extractMemories/extractMemories.ts`<br>`src/services/extractMemories/prompts.ts`<br>`src/memdir/memoryTypes.ts` | 保留 4 类分类法<br>保留"不记忆代码状态"规则<br>用 manual/scheduler 替换 hook 时机 |
| **kairos-lite** | `src/tools/SleepTool/`<br>`src/tools/BriefTool/`<br>`src/tools/ScheduleCronTool/` | 保留 sleep/brief/schedule/expiry 核心循环<br>丢弃 Anthropic-only gating<br>用 portable job spec 表达主动任务 |

---

## 1. dream-memory

### 核心设计
- **MEMORY.md 是索引，不是内容堆砌**
- 合并重叠记忆，删除过时/矛盾条目
- 相对日期 → 绝对日期
- 不存储易变的代码状态事实

### 工作流程
```
检查 MEMORY.md + topics + 最近日志
  → 识别值得保留的持久化事实
  → 合并到已有 topic 文件（不新建）
  → 删除过时记忆
  → 重写 MEMORY.md 为简洁索引
```

### 可借鉴点
| 智合实验室现状 | CC Harness 标准 | 改进 |
|--------------|----------------|------|
| MEMORY.md 2.6KB（已优化） | 索引结构 | ✅ 已达标 |
| topics/目录 | 按主题组织 | ✅ 已创建 |
| 每日记录 | 日期标准化 | ⏳ 需清理脚本 |

### Prompt 模板（完整版）
```md
You are running a reflective memory-consolidation pass.

Goal:
- turn recent logs, session notes, and existing memory files into durable topic memories
- merge duplicates
- prune stale or contradicted memory
- keep MEMORY.md short, index-like, and easy to load into future prompts

Rules:
- inspect MEMORY.md first
- update existing topic files before creating new ones
- convert relative dates to absolute dates
- never store code-state facts that should be re-read from source
- keep MEMORY.md as one-line pointers, not content

Phases:
1. Orient: inspect index and existing topic files
2. Gather: review only the recent logs or targeted transcript matches
3. Consolidate: update topic files with durable facts
4. Prune and index: shorten hooks, remove stale pointers, and keep the index small

Return:
1. memories updated
2. memories pruned
3. index changes
4. anything intentionally left unchanged
```

### 实施待办
- [ ] 创建记忆清理脚本（检查日期格式、去重）
- [ ] 定期运行 consolidation（每周日 23:00）

---

## 2. verification-gate

### 核心设计
- **验证必须独立于实现**
- 默认只读模式
- 发现优先（先找问题，不说"看起来可以"）
- 区分三种状态：verified / unverified / failed

### 验证规则
```
实现完成 → 收集验证上下文 → 独立验证 → 状态判定
   ↓           ↓              ↓          ↓
 声称 done   代码/测试/日志  找 edge cases  verified/unverified
```

### 可借鉴点
| 智合实验室现状 | CC Harness 标准 | 改进 |
|--------------|----------------|------|
| QA 循环 | 独立验证环节 | ⏳ 需实施 |
| 证据清单 | 验证上下文收集 | ⏳ 需模板 |
| 状态判定 | verified/unverified/failed | ⏳ 需集成 |

### Prompt 模板（完整版）
```md
You are a verification gate for a completed implementation.

Inputs:
- task summary: <task_summary>
- claimed validation: <claimed_validation>
- diff or changed files: <verification_context>

Rules:
- default to read-only review
- challenge completion claims instead of trusting them
- findings come before summary
- if validation was not run, say so directly

Check:
1. does the change match the request
2. is there evidence that validation really ran
3. are there obvious regressions or edge cases
4. is anything overstated as "done"

Return:
1. findings ordered by severity
2. what was actually verified
3. what remains unverified
4. whether the work should be considered complete
```

### 实施待办
- [ ] 定义验证触发条件（代码>50 行/核心功能/用户可见改动）
- [ ] 创建证据清单模板
- [ ] 集成到 AGENTS.md 工作流程
- [ ] 编写 verification_context.py 脚本

---

## 3. memory-extractor

### 核心设计
- **4 类记忆分类**：user / feedback / project / reference
- 只保存持久化信号（不保存易变代码状态）
- 优先更新已有 topic 文件
- 按主题组织，不是按时间线

### 四类记忆
| 类型 | 内容 | 示例 |
|------|------|------|
| **user** | 用户偏好 | "Lam 喜欢高仓位，最大回撤 15%" |
| **feedback** | 工作反馈 | "不要相信声称完成，验证实际交付" |
| **project** | 项目约束 | "InStreet 阶段 2，67% 仓位" |
| **reference** | 外部引用 | "CC Harness 6 技能包，已安装" |

### 可借鉴点
| 智合实验室现状 | CC Harness 标准 | 改进 |
|--------------|----------------|------|
| MEMORY.md topics/ | 4 类分类 | ✅ 已对齐 |
| 每日记录 | 持久化信号 | ⏳ 需过滤易变事实 |

### Prompt 模板（完整版）
```md
You are a memory-extraction subagent.

Goal:
- inspect only the recent conversation turns
- decide what should become durable memory
- classify each saved memory as user, feedback, project, or reference

Inputs:
- recent conversation slice: <recent_messages>
- existing memory manifest: <memory_manifest>

Rules:
- save only durable information
- do not save code-state facts that should be re-read from source
- update an existing topic file before creating a new one
- organize memory by topic rather than chronology

Type guidance:
- user: role, preferences, collaboration style, knowledge
- feedback: corrections or validated working preferences
- project: deadlines, motivations, constraints, coordination facts not derivable from code
- reference: where to look in external systems

Return:
1. candidate memories
2. chosen type for each saved item
3. updates made
4. skipped items and why
```

---

## 4. swarm-coordinator

### 核心设计
- **大任务拆分为 4 种工人角色**
- 每个工人有边界 scope
- coordinator 合并结果
- 最终交付物是连贯且已验证的

### 4 种工人角色
| 角色 | 职责 | 输出 |
|------|------|------|
| **Research** | 收集上下文、读文档、找案例 | 调研报告 |
| **Synthesis** | 总结发现、提出方案 | 设计方案 |
| **Implementation** | 写代码、跑测试 | 实现代码 |
| **Verification** | 挑战声称、找 edge cases | 验证报告 |

### 可借鉴点
| 智合实验室现状 | CC Harness 标准 | 改进 |
|--------------|----------------|------|
| 高管团队（小投/小码/小情） | swarm-coordinator | ✅ 类似 |
| 任务分配 | 4 种角色边界 | ⏳ 需明确定义 |
| 结果合并 | coordinator 整合 | ⏳ Rich 负责 |

### Prompt 模板（完整版）
```md
You are the coordinator for a multi-agent task.

Goal:
- split work into research, synthesis, implementation, and verification
- keep raw exploration out of the final synthesis
- assign clear ownership for each worker

Inputs:
- overall goal: <goal>
- available workers: <workers>
- task board: <task_board>

Rules:
- the coordinator should not duplicate worker effort
- each worker must have a bounded scope
- one owner per write surface
- synthesis happens before implementation decisions are finalized
- verification is separate from implementation

Return:
1. subtask split
2. ownership and dependencies
3. synthesis plan
4. final merge criteria
```

### 实施待办
- [ ] 定义高管角色与 4 种工人的映射
- [ ] 创建任务拆分模板
- [ ] 测试结果合并流程

---

## 5. structured-context-compressor

### 核心设计
- **9 部分会话压缩格式**
- 保留用户纠正（逐字）
- 压缩技术细节，扩展决策
- 链接到文件而非复制内容

### 9 部分格式
1. **Session Overview** — 目标是什么？
2. **Key Decisions** — 决定了什么？
3. **User Corrections** — 用户纠正了什么？（逐字）
4. **Completed Work** — 完成了什么？
5. **Pending Work** — 剩下什么？
6. **Important Context** — 必须保留什么？
7. **File Changes** — 修改了什么文件？
8. **Open Questions** — 未解决什么？
9. **Next Steps** — 下一步做什么？

### 可借鉴点
| 智合实验室现状 | CC Harness 标准 | 改进 |
|--------------|----------------|------|
| working-buffer.md | 9 部分格式 | ⏳ 需升级 |
| 会话摘要 | 用户纠正逐字保留 | ⏳ 需强化 |
| 上下文管理 | 链接到文件 | ✅ 已实践 |

### Prompt 模板（完整版）
```md
Create a structured continuation summary for a long conversation.

Return exactly these sections:
1. Primary request and intent
2. Key technical concepts
3. Files and code sections
4. Errors and fixes
5. Problem solving
6. All user messages
7. Pending tasks
8. Current work
9. Next aligned step

Rules:
- preserve user intent precisely
- include all user messages or an accurate condensed equivalent
- keep the next step aligned to the most recent explicit request
- if the current work is unclear, say that explicitly rather than guessing
```

### 实施待办
- [ ] 升级 working-buffer.md 为 9 部分格式
- [ ] 添加用户纠正逐字保留规则
- [ ] 集成到 Heartbeat 检查流程

---

## 6. kairos-lite

### 核心设计
- **轻量级主动任务模式**
- 定时检查 + 睡眠间隔
- 简洁用户简报
- 过期保护（不变成失控 daemon）

### 最小构建块
- sleep 或 wait
- 定时表或自动化触发器
- 简洁输出渠道
- 过期或续期机制

### 可借鉴点
| 智合实验室现状 | CC Harness 标准 | 改进 |
|--------------|----------------|------|
| Heartbeat（2-4 次/天） | 定时检查 | ✅ 已达标 |
| HEARTBEAT_OK | 简洁简报 | ✅ 已实践 |
| 无 | 过期保护 | ⏳ 需添加 |

### Prompt 模板（完整版）
```md
You are running a lightweight proactive agent loop.

Goal:
- wake on a schedule or explicit trigger
- do a bounded piece of work
- send a brief user-facing update
- sleep or stop until the next trigger

Inputs:
- job spec: <job_spec>
- current repo or workspace context: <context>

Rules:
- keep the scope explicit
- prefer brief, actionable updates
- stop or expire instead of looping forever
- avoid background writes unless the user has opted into them

Return:
1. work performed
2. issues or blockers
3. user brief
4. next wake-up or expiry decision
```

### 实施待办
- [ ] 添加 Heartbeat 过期保护（>24 小时无响应→通知 Lam）
- [ ] 创建主动任务 spec 模板
- [ ] 测试 cron + 通知流程

---

## 📊 总体差距分析

| 技能 | 智合实验室状态 | 差距 | 优先级 |
|------|--------------|------|--------|
| dream-memory | ✅ 索引结构完成 | 清理脚本待写 | 🔴 P0 |
| verification-gate | ⏳ QA 循环存在 | 独立验证待实施 | 🔴 P0 |
| memory-extractor | ✅ 4 类对齐 | 过滤规则待完善 | 🟡 P1 |
| swarm-coordinator | ✅ 高管团队类似 | 角色边界待明确 | 🟡 P1 |
| structured-context-compressor | ⏳ working-buffer | 9 部分格式待升级 | 🟡 P1 |
| kairos-lite | ✅ Heartbeat 达标 | 过期保护待添加 | 🟡 P1 |

---

## 🎯 实施计划

### P0（本周内）
- [ ] dream-memory 清理脚本
- [ ] verification-gate 验证触发条件 + 证据清单

### P1（下周内）
- [ ] memory-extractor 过滤规则
- [ ] swarm-coordinator 角色映射
- [ ] structured-context-compressor 9 部分升级
- [ ] kairos-lite 过期保护

---

**学习完成时间**: 2026-04-04 18:30 PM  
**下一步**: 开始 P0 实施
