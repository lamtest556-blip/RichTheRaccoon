# Clawith 改进方案笔记

**记录人**: Lam  
**记录时间**: 2026-03-16 17:30 PM（图片笔记）  
**OCR 识别**: RichTheRaccoon 🦝  
**识别时间**: 2026-03-16 17:40 PM

---

## 📋 改进方案（6 点）

### 1. Aware 系统升级
- Clawith Wake (Hall trigger #1 focus #记忆)
- 升级 Heartbeat 系统
- 引入 6 种触发器

### 2. Focus Items 设计
- 将 NOW.md 转换为 Focus Items 系统
- 实现 Focus-Trigger Binding
- 优先级
- 状态（待办/进行中/完成）

### 3. 借鉴 Clawith 设计

### 4. 升级 Agent 触发
- 目前 2-3 种 → 6 种 Agent
- 实现多种触发方式
- 支持 6 种触发器
- 审批流程（L1/L2/L3）

### 5. 集成 Smithery
- 实现 Smithery MCP 集成
- 支持动态工具发现

### 6. Rich Dashboard
- React 界面
- 支持状态 + 日志展示
- 支持 6 种触发器 Feishu 推送

---

## 🎯 对应 Rich 的 5 个改进方案

| Lam 的笔记 | Rich 的方案 | 一致性 |
|-----------|-----------|--------|
| 1. Aware 系统升级 | 方案 1+2：Heartbeat → Aware + 6 种触发器 | 🎯 一致 |
| 2. Focus Items 设计 | 方案 1：Focus-Trigger Binding | 🎯 一致 |
| 3. 借鉴 Clawith | 整体思路：融合架构 | 🎯 一致 |
| 4. Agent 触发升级 | 方案 2+5：6 种触发器 + 审批流程 | 🎯 一致 |
| 5. Smithery 集成 | 方案 4：工具发现 | 🎯 一致 |
| 6. Rich Dashboard | 新增：前端界面 | ✨ 补充 |

---

## 💡 新增：Rich Dashboard

**Lam 的补充**：
- React 界面（状态 + 日志展示）
- 支持 6 种触发器管理
- Feishu 推送集成

**这是 Rich 分析报告里没有的** — Lam 想要一个可视化的管理界面！

---

## 📋 实施顺序建议

1. **阶段 1**：Focus Items 模型设计（核心基础）
2. **阶段 2**：6 种触发器实现（Heartbeat 升级）
3. **阶段 3**：审批流程（L1/L2/L3）
4. **阶段 4**：Smithery 集成
5. **阶段 5**：Rich Dashboard（React 界面）

---

*原始图片：`/root/.openclaw/media/inbound/74ac879f-e1f5-4d0a-be38-3b04d9ecaba9.jpg`*  
*此文件根据 Lam 要求创建于 2026-03-16 17:44 PM*
