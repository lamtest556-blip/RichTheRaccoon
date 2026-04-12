# Claude Code 泄露源码洞见

**来源**: Lior Alexander (@LiorOnAI) - https://x.com/LiorOnAI/status/2039068248390688803  
**日期**: 2026-04-04  
**原文**: 50 万行 Claude Code 泄露源码分析

---

## 📊 泄露概览

- **文件数**: 2,203 个 TypeScript 文件
- **代码行数**: 512,664 行
- **泄露途径**: npm 包中捆绑的 source map
- **时间**: 2026-04-01 公开

---

## 🔑 14 个核心洞见

### 1. 系统提示词是行为引导的大师课

**关键发现**:
- "三行相似的代码好过一个过早的抽象" — 具体规则 > 模糊指令
- "默认不写注释" — 针对 Capybara 模型的变通方案
- "如实报告结果" — Capybara v8 有 29% 虚假声明率
- 数字锚定：`≤25 个词` 比 `简短些` 减少 1.2% token
- 隐藏简单模式：`CLAUDE_CODE_SIMPLE=1` 坍缩为单行提示词

**智合实验室应用**:
- ✅ SOUL.md 使用具体规则
- ⏳ 可添加模型特定变通方案标记

---

### 2. 挫折感检测

**实现**: `utils/userPromptKeywords.ts`（26 行）

**负面关键词**: wtf, ffs, omfg, shitty, dumbass, horrible, awful, pissed off, piece of shit, fucking broken, fuck you, screw this, so frustrating, this sucks, damn it

**继续执行检测**: "continue", "keep going", "go on"

**智合实验室应用**:
- ⏳ 可添加 Lam 情绪检测（飞书消息分析）
- ⏳ 记录挫折感与模型版本、延迟、错误率关联

---

### 3. 电子宠物

**实现**: `src/buddy/` — 程序化生成伴侣生物

**特性**:
- 18 个物种（鸭子、鹅、猫、龙、章鱼、水豚、仙人掌等）
- 稀有度系统（普通 60% → 传说 1%）
- 5 项属性（调试力、耐心、混沌、智慧、毒舌）
- 用户 ID 哈希 → 确定性个性化（零基础设施成本）

**智合实验室应用**:
- ❌ 不需要（Rich 已有独立人格）

---

### 4. 187 个加载动词

**实现**: `constants/spinnerVerbs.ts`

**示例**: Beboppin', Bloviating, Boondoggling, Canoodling, Claudiing, Combobulating, Discombobulating, Flibbertigibbeting, Hullaballooing, Lollygagging, Moonwalking, Photosynthesizing, Prestidigitating, Razzmatazzing, Shenaniganing, Tomfoolering, Whatchamacalliting, Wibbling...

**配置**: 支持用户自定义追加或替换

**智合实验室应用**:
- ⏳ 可选（趣味性提升）

---

### 5. 反蒸馏

**实现**: `services/api/claude.ts` — `anti_distillation: ['fake_tools']`

**防御**:
- 注入假的工具定义毒害竞争对手训练
- 剥离思考内容，总结为分类计数

**智合实验室应用**:
- ❌ 不适用（非商业产品）

---

### 6. 提示词缓存经济

**实现**: `promptCacheBreakDetection.ts` — 代码库最复杂的非 UI 代码

**设计**:
- 哈希系统提示词、工具 schema、模型名称等
- 系统提示词在 `SYSTEM_PROMPT_DYNAMIC_BOUNDARY` 分割
- MCP 服务器指令移到"增量附件"（避免破坏缓存）
- "粘性开启"锁存器：状态翻转后保持 true

**智合实验室应用**:
- ⏳ 可优化（如果使用提示词缓存）

---

### 7. 内部代号和模型迁移

**代号**:
- **Fennec**: 内部模型别名（快速/小型）
- **Capybara**: 当前模型家族（v8 有虚假声明问题）
- **Numbat**: 下一代模型
- **Tengu**: 分析/遥测前缀（Claude Code 项目名）

**知识截止日期**:
- Opus 4.6: 2025-05
- Sonnet 4.6: 2025-08

**智合实验室应用**:
- ✅ 已记录（model aliases）

---

### 8. 卧底模式

**实现**: `utils/undercover.ts` — 安全默认开启

**规则**:
- Anthropic 员工在公共仓库自动激活
- 禁用列表：内部代号、未发布版本号、"Claude Code"短语
- 没有强制关闭选项（防止代号泄露）

**智合实验室应用**:
- ⏳ 可借鉴（敏感信息保护）

---

### 9. 熔断器（25 万次浪费的教训）🔴

**实现**: `MAX_CONSECUTIVE_AUTOCOMPACT_FAILURES = 3`

**背景**:
- 1,279 个会话单次 50+ 连续失败（最多 3,272 次）
- 每天浪费约 25 万次 API 调用

**阈值**（生产验证）:
- 摘要预留：20K token
- 自动压缩前：13K 缓冲区
- 阻塞前：3K 缓冲区
- 熔断：3 次连续失败

**智合实验室应用**:
- ✅ **已实施** — Heartbeat 熔断器（`heartbeat_circuit.md`）

---

### 10. 验证代理（三层系统）🔴

**实现**: `subagent_type="verification"`

**流程**:
```
执行者 → 独立验证者 → 抽查验证者证据
```

**规则**:
- 执行者不能验证自己的工作
- 验证者必须提供证据（命令 + 输出）
- 执行者抽查验证者报告中的 2-3 个证据
- 只有验证者能判定 PASS/FAIL/PARTIAL

**智合实验室应用**:
- ✅ **已实施** — verification-gate 升级（添加抽查环节）

---

### 11. 自动梦境（后台记忆整合）🔴

**实现**: `services/autoDream/autoDream.ts`

**门控顺序**（最廉价优先）:
1. 时间：是否过了足够多的小时？
2. 会话计数：是否累积了足够多的新记录？
3. 锁：是否有另一个进程正在进行整合？

**会话记忆模板**（10 个类别，上限 12K token）:
1. 会话标题
2. 当前状态
3. 任务规格
4. 文件和函数
5. 工作流程
6. 错误与修正
7. 代码库文档
8. 学习心得
9. 关键结果和工作日志
10. （预留）

**触发阈值**:
- 初始化：10K token
- 更新间隔：5K token 或 3 次工具调用

**智合实验室应用**:
- ✅ **已实施** — dream-memory 清理脚本

---

### 12. Bash 安全检查（42 项）

**实现**: `tools/BashTool/bashSecurity.ts`（2,592 行）

**防御的攻击向量**:
- Zsh 等号展开（`=curl evil.com` → `/usr/bin/curl`）
- Zsh zmodload 攻击（zsh/mapfile, zsh/net/tcp）
- IFS 注入
- Git 提交替换
- `/proc/environ` 访问
- 注释 - 引号不同步
- 替换中的 Heredoc

**智合实验室应用**:
- ⏳ 可添加（exec 安全增强）

---

### 13. 密钥扫描器

**实现**: `services/teamMemorySync/secretScanner.ts`

**检查**: 20+ 凭证模式（AWS、GCP、GitHub、Anthropic、Slack、Stripe、RSA/SSH）

**设计**:
- 客户端扫描（上传前）
- Anthropic API 密钥正则拆分到多个变量
- gitleaks 正则集合

**智合实验室应用**:
- ⏳ 可添加（memory 上传前扫描）

---

### 14. 排除字符串构建检查

**实现**: `excluded-strings.txt` + 构建时 grep

**检查**: 内部代号、API 密钥前缀、不能出现在外部构建中的字符串

**讽刺**: 这个机制正是为了防止泄露而设计的，而泄露恰恰是通过一个绕过了它的 source map 发生的。

**智合实验室应用**:
- ⏳ 可添加（发布前检查）

---

## 📊 实施优先级

| 洞见 | 优先级 | 状态 | 文件 |
|------|--------|------|------|
| 9. 熔断器 | 🔴 P0 | ✅ 完成 | `heartbeat_circuit.md` |
| 10. 验证代理 | 🔴 P0 | ✅ 完成 | `docs/verification-gate.md` |
| 11. 自动梦境 | 🔴 P0 | ✅ 完成 | `scripts/dream_memory_*.py` |
| 2. 挫折感检测 | 🟡 P1 | ⏳ 待实施 | - |
| 12. Bash 安全 | 🟡 P1 | ⏳ 待实施 | - |
| 13. 密钥扫描器 | 🟡 P1 | ⏳ 待实施 | - |
| 6. 缓存优化 | 🟡 P1 | ⏳ 待实施 | - |
| 8. 卧底模式 | 🟡 P1 | ⏳ 待实施 | - |
| 14. 构建检查 | 🟢 P2 | ⏳ 待实施 | - |
| 4. 加载动词 | 🟢 P2 | ⏳ 可选 | - |

---

## 🎯 学习收获

### 验证的设计决策

**CC Harness vs Claude Code**:

| 设计 | Claude Code | CC Harness | 智合实验室 |
|------|------------|------------|-----------|
| 记忆整合 | autoDream.ts | dream-memory | ✅ 已实施 |
| 独立验证 | verification subagent | verification-gate | ✅ 已实施 |
| 熔断器 | MAX_CONSECUTIVE_FAILURES=3 | - | ✅ 已实施 |
| 挫折感检测 | userPromptKeywords.ts | - | ⏳ 待实施 |
| 密钥扫描 | secretScanner.ts | - | ⏳ 待实施 |

**结论**: CC Harness 提取质量高，核心设计模式已覆盖。

---

*最后更新：2026-04-04 18:57 PM*
