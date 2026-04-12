# 经验捕获系统使用指南

> **版本**: 2.0 (简化版)  
> **最后更新**: 2026-03-18  
> **设计理念**: 保留核心思想，简化实现，真正能用起来

---

## 🎯 系统目标

**让 Rich 在日常工作中自动**：
1. 记录错误（避免重复犯错）
2. 记录纠正（Lam 说"不对"时）
3. 记录最佳实践（发现更好做法）
4. 记录功能请求（Lam 的新需求）
5. 任务完成后回顾（有新经验就写）

---

## 📂 文件结构

```
memory/learnings/
├── changelog.jsonl          ← 操作日志（机器可读，JSONL 格式）
├── errors.md                ← 错误日志
├── learnings.md             ← 经验记录（纠正/最佳实践/任务回顾）
├── feature_requests.md      ← 功能请求
└── [详细笔记]/              ← 深度学习和教程（现有 20+ 文件）
```

---

## 🎯 触发场景（7 种）

| # | 场景 | 记录到 | 类别 | 示例 |
|---|---|---|---|---|
| 1 | 命令/操作失败 | `errors.md` | - | 脚本报错、API 失败 |
| 2 | Lam 纠正（"不对"/"应该是…"） | `learnings.md` | `correction` | "你漏了一步" |
| 3 | Lam 需要不存在的能力 | `feature_requests.md` | - | "能不能自动..." |
| 4 | 外部 API/工具出错 | `errors.md` | - | AKShare 限流 |
| 5 | 发现自己知识过时/错误 | `learnings.md` | `knowledge_gap` | "我之前理解错了" |
| 6 | 发现了更好的做法 | `learnings.md` | `best_practice` | "原来可以这样" |
| 7 | 任务完成时回顾 | `learnings.md` | `task_review` | "今天学到了..." |

---

## 🚀 使用方式

### 方式 1：手动记录（推荐，灵活）

**触发时立即写**：

```markdown
### [LRN-YYYYMMDD-XXX] 简短标题

**Priority**: high|medium|low
**Status**: resolved|pending
**Area**: memory|workflow|experts|...

### 内容
[描述学到的内容]

### 正确做法
- ✅ ...
- ✅ ...

### 修复/实施
- [x] ...
- [ ] ...

### 元数据
- Source: correction|task_review|best_practice|...
- See Also: [相关条目]
- Promoted-To: AGENTS.md|TOOLS.md|SOUL.md (可选)
```

### 方式 2：脚本辅助（自动化）

```bash
# 会话结束时执行
python3 /root/.openclaw/workspace/scripts/capture_session_learnings.py "会话摘要..."
```

脚本会引导你检查：
1. 是否有错误
2. 是否有 Lam 的纠正
3. 是否有新经验
4. 是否有新需求

### 方式 3：Heartbeat 检查（定期）

**每次 Heartbeat 必读** (`HEARTBEAT.md`)：

```markdown
### 4. 检查经验捕获
- 今天有错误发生吗？→ 记入 errors.md
- Lam 有纠正我吗？→ 记入 learnings.md
- 任务完成有新经验吗？→ 记入 learnings.md
- Lam 有新需求吗？→ 记入 feature_requests.md
```

---

## 📈 经验进化路径

```
memory/learnings/          （原始记录）
      │
      │  每周回顾（Rich 手动判断）
      ▼
AGENTS.md / TOOLS.md       （晋升为永久规则）
      │
      │  足够通用 + 可独立
      ▼
skills/<new-skill>/        （提取为独立技能）
```

### 晋升标准

| 经验类型 | 晋升到 | 举例 |
|----------|--------|------|
| 工作流改进 | `AGENTS.md` | "决策前必问：哪个专家做？" |
| 工具使用技巧 | `TOOLS.md` | "API 路径需要 trailing slash" |
| 行为模式 | `SOUL.md` | "重要对话立即写入文件" |

### 晋升流程

1. **每周回顾** — Rich 检查 `changelog.jsonl`
2. **识别模式** — 发现重复出现的经验
3. **手动晋升** — 写入 `AGENTS.md`/`TOOLS.md`/`SOUL.md`
4. **更新 changelog** — 记录晋升操作

---

## 🔧 和专家 evolution 的分工

| 系统 | 用途 | 频率 | 位置 |
|------|------|------|------|
| `memory/learnings/` | 通用经验、跨专家教训 | 每次触发 | 统一 |
| `agents/*/evolution.md` | 专家专业领域教训 | 专家任务后 | 分散 |
| `AGENTS.md`/`TOOLS.md` | 永久规则（晋升后） | 每周回顾 | 统一 |

**示例**：

量化专家学到"必须用实时 API"：
1. 写入 `agents/quant-strategy/evolution.md`（专家进化）
2. 同时写入 `memory/learnings/learnings.md`（通用经验）
3. 如果其他专家也学到类似教训 → 晋升到 `TOOLS.md`（永久规则）

---

## 📝 最佳实践

### ✅ 应该做的

1. **立即记录** — 触发时马上写，不要等
2. **结构化** — 使用统一模板（优先级、状态、类别）
3. **简洁** — 摘要 ≤100 字，详细内容另写
4. **去重** — 如果已有条目覆盖，跳过不写
5. **定期回顾** — 每周检查 changelog，识别模式

### ❌ 不应该做的

1. **不要等"完美"** — 先记录，再完善
2. **不要过度分类** — 类别够用就好
3. **不要自动晋升** — 手动判断更可靠
4. **不要忽略小教训** — 小教训可能变成大规则

---

## 🎯 成功指标

**系统真正用起来的标志**：

- ✅ 每天都有 changelog 记录
- ✅ 每周都有晋升操作
- ✅ Rich 主动说"我要记下来"
- ✅ Lam 说"这个值得记"
- ✅ 重复错误减少
- ✅ 新任务效率提升

---

## 📖 历史

- **v1.0** (2026-03-03) — 使用 `proactive-self-improving-agent` skill，`.learnings/` 目录
- **v2.0** (2026-03-18) — 简化版，合并到 `memory/learnings/`，添加 Heartbeat 检查

---

*"每次犯错都是进化的燃料，前提是你把它记下来。"*
