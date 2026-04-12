# 学习笔记：Effective Context Engineering for AI Agents

**来源**: Anthropic Engineering Blog  
**时间**: 2026-02-21  
**链接**: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents

---

## 核心概念

### Context Engineering vs Prompt Engineering
- **Prompt Engineering**: 关注如何写有效的指令（早期重点）
- **Context Engineering**: 关注如何策划和维护最优的 token 集合（Agent 时代重点）
- **本质**: 从"写什么"进化到"配置什么上下文"

### 为什么重要？
1. **Context Rot（上下文腐烂）**: 随着 token 增加，模型准确回忆信息的能力下降
2. **Attention Budget（注意力预算）**: LLM 像人类一样有有限的工作记忆
3. **Transformer 架构限制**: n 个 token 产生 n² 的配对关系，注意力会被稀释

---

## 有效上下文的组成

### 1. System Prompt 最佳实践
- **清晰直接**: 使用简单、直接的语言
- **合适的高度**: 
  - ❌ 极端：硬编码复杂的 if-else 逻辑
  - ❌ 极端：过于笼统或假设共享上下文
  - ✅ 平衡：足够具体以指导行为，足够灵活提供启发式规则
- **结构化组织**: 使用 XML 标签或 Markdown 标题分节
- **最小但充分**: 最小化的信息集合，但足以完整描述期望行为

### 2. Tools（工具）设计原则
- **Token 高效**: 返回信息要 token 高效
- **自包含**: 类似设计良好的代码函数
- **健壮错误处理**
- **清晰用途**: 输入参数要描述性、无歧义
- **避免臃肿**: 不要覆盖太多功能，避免决策歧义

### 3. Examples（示例）
- **少而精**: 不要罗列所有边界情况
- **多样性**: 精选多样化、典型的示例
- **对 LLM 来说，示例是"值千言的图片"**

---

## 上下文检索策略

### Just-in-Time 策略（及时获取）
- 不预加载所有数据
- 维护轻量级标识符（文件路径、查询、链接等）
- 运行时动态加载
- **类比**: 像人类使用文件系统、收件箱、书签

### 渐进式披露（Progressive Disclosure）
- 允许 Agent 通过探索逐步发现相关上下文
- 每次交互产生上下文，指导下一次决策
- 自我管理的上下文窗口，保持专注

### 混合策略
- 预加载部分数据（速度）
- Agent 自主探索（灵活性）
- 示例：Claude Code 的 CLAUDE.md + glob/grep

---

## 长时任务（Long-Horizon Tasks）处理

### 1. Compaction（压缩）
- 接近上下文限制时，总结内容并新开窗口
- 保留关键细节，丢弃冗余信息
- **Claude Code 实践**: 总结关键决策、未解决 bug、实现细节 + 最近5个访问文件

### 2. Structured Note-Taking（结构化笔记）
- Agent 定期写笔记，持久化到内存外
- 后续读取回上下文
- **示例**: Claude Code 的 to-do list, NOTES.md
- **Claude 玩 Pokémon**: 跟踪训练进度、地图、战略笔记
- **Anthropic 新功能**: 文件系统的 memory tool

### 3. Sub-Agent Architectures（子代理架构）
- 主 Agent 协调高层计划
- 子 Agent 处理专注任务，返回浓缩摘要
- **效果**: 上下文分离，主 Agent 专注综合分析

---

## 对我的启发

### 我的记忆系统优化
1. **NOW.md**: 压缩/总结当前状态（类似 Compaction）
2. **MEMORY.md**: 长期知识库（类似 Structured Note-Taking）
3. **日记**: 每日详细记录，定期归档精华到 MEMORY.md

### 技能设计优化
- **渐进式披露**: 已实践（SKILL.md frontmatter → body → references）
- **工具精简**: 避免功能重叠，保持自包含
- **示例质量**: 精选多样化示例，而非罗列边界情况

### 未来改进方向
1. 实施 Cloudflare Markdown 优化（节省 80% token）
2. 探索子 Agent 架构用于复杂任务
3. 定期"压缩"长对话，保持上下文高效

---

## 金句摘录

> "Context engineering is the art and science of curating what will go into the limited context window from that constantly evolving universe of possible information."

> "For an LLM, examples are the 'pictures' worth a thousand words."

> "Treating context as a precious, finite resource will remain central to building reliable, effective agents."

---

*学习完成，已应用到记忆系统设计中*
