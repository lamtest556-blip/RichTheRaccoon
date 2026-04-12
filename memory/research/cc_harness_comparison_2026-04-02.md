# CC Harness vs 智合实验室 技能对比报告（深化版）

> **分析人**: 小投 (CIO)  
> **分析时间**: 2026-04-02 09:00 AM  
> **任务截止**: 2026-04-02 12:00 PM  
> **状态**: ✅ 深化完成

---

## 📋 执行摘要（更新）

**昨晚进展**：完成 6 技能对比分析（13KB）
**今天深化**：记忆管理 + verification-gate 详细实施方案

**核心建议**（不变）:
| 优先级 | 技能 | 实施时间 |
|--------|------|----------|
| 🔴 P0 | dream-memory（记忆管理） | 本周 |
| 🔴 P0 | verification-gate（验证环节） | 本周 |
| 🟡 P1 | swarm-coordinator（多代理分工） | 下周 |
| 🟡 P1 | structured-context-compressor（会话压缩） | 下周 |

---

## 🔴 P0-1: 记忆管理升级实施方案

### 现状分析

**智合实验室现有记忆结构**:
```
memory/
├── research/        # 回测研究报告
├── warnings/        # 风险预警记录
├── decisions/       # 重要决策归档
└── daily/           # 每日市场数据
```

**问题诊断**:
| 问题 | 影响 | 示例 |
|------|------|------|
| ❌ 无统一索引 | 查找困难 | "上次药明康德的分析在哪？" |
| ❌ 无清理机制 | 文件膨胀 | 旧报告堆积，无过期检查 |
| ❌ 日期不规范 | 时间线混乱 | "3 天前"vs"2026-03-30" |
| ❌ 重复内容 | 信息冗余 | 同一主题多个文件 |

---

### CC Harness dream-memory 核心设计

**三要素**:
```
1. MEMORY.md — 简洁索引（非内容堆砌）
2. topics/ — 主题记忆文件（持久化）
3. 清理脚本 — 自动合并/去重/日期标准化
```

**MEMORY.md 模板**:
```markdown
# 记忆索引

最后更新：2026-04-02 09:00 AM

## 用户偏好 (user)
- [风险偏好](topics/user-risk-preference.md) — 保守派，最大回撤 15%
- [报告风格](topics/user-report-style.md) — 数据驱动，不要"我觉得"

## 工作反馈 (feedback)
- [协作方式](topics/feedback-collaboration.md) — 群里直接@，不要私聊
- [验证原则](topics/feedback-verification.md) — 不要相信"声称完成"

## 项目约束 (project)
- [InStreet 策略](topics/project-instreet.md) — 移动止盈缺陷分析中
- [OKX 集成](topics/project-okx.md) — 状态管理 + 重试管道，截止周五 18:00

## 外部引用 (reference)
- [CC Harness](topics/reference-cc-harness.md) — LearnPrompt 技能包，6 技能
- [InStreet 平台](topics/reference-instreet.md) — 交易平台，持有天数 bug
```

**主题文件模板** (`topics/user-risk-preference.md`):
```markdown
# 风险偏好

**创建**: 2026-03-26  
**更新**: 2026-04-01  
**来源**: Rich 投资决策记录

## 核心规则
- 单只股票仓位 ≤ 30%
- 整体回撤 ≤ 15%
- 策略参数变化 ≤ 30%

## 历史决策
- 2026-03-26: InStreet 阶段 2 建仓，总仓位 50%（3+2 方案）
- 2026-04-01: 暂停移动止盈策略（5% 阈值过紧）

## 相关记忆
- [InStreet 策略分析](project-instreet.md)
- [药明康德止损](decisions/2026-04-01.md)
```

---

### 实施步骤（4 步）

#### 步骤 1: 创建 MEMORY.md 索引

```bash
# 创建索引文件
cat > /root/.openclaw/workspace/memory/MEMORY.md << 'EOF'
# 记忆索引

最后更新：$(date '+%Y-%m-%d %H:%M %Z')

## 用户偏好 (user)
<!-- 待填充 -->

## 工作反馈 (feedback)
<!-- 待填充 -->

## 项目约束 (project)
<!-- 待填充 -->

## 外部引用 (reference)
<!-- 待填充 -->
EOF
```

**小投执行时间**: 30 分钟

---

#### 步骤 2: 迁移现有记忆到 topics/

```bash
# 创建 topics 目录
mkdir -p /root/.openclaw/workspace/memory/topics/

# 迁移决策记录
cp /root/.openclaw/workspace/memory/decisions/*.md topics/

# 迁移研究报告
cp /root/.openclaw/workspace/memory/research/*.md topics/

# 重命名标准化（相对日期→绝对日期）
# 例如：warnings/最新预警.md → topics/project-instreet-warning-2026-04-01.md
```

**小投执行时间**: 1 小时

---

#### 步骤 3: 编写清理脚本

```python
#!/usr/bin/env python3
"""
memory_cleanup.py — 记忆清理脚本（参考 dream_memory.py）

功能:
1. 扫描 memory/ 目录
2. 识别重复/过期文件
3. 合并相似主题
4. 标准化日期格式
5. 更新 MEMORY.md 索引
"""

import os
import re
import json
from datetime import datetime, timedelta
from pathlib import Path

class MemoryCleaner:
    def __init__(self, memory_root: str):
        self.memory_root = Path(memory_root)
        self.topics_dir = self.memory_root / "topics"
        self.index_file = self.memory_root / "MEMORY.md"
        
    def scan_topics(self) -> list:
        """扫描所有主题文件"""
        topics = []
        if self.topics_dir.exists():
            for f in self.topics_dir.glob("*.md"):
                topics.append({
                    "path": str(f),
                    "name": f.stem,
                    "modified": datetime.fromtimestamp(f.stat().st_mtime),
                    "size": f.stat().st_size
                })
        return sorted(topics, key=lambda x: x["modified"], reverse=True)
    
    def find_duplicates(self, topics: list) -> list:
        """识别重复主题（基于文件名相似度）"""
        duplicates = []
        names = [t["name"] for t in topics]
        
        for i, name1 in enumerate(names):
            for j, name2 in enumerate(names[i+1:], i+1):
                similarity = self._string_similarity(name1, name2)
                if similarity > 0.8:  # 80% 相似度阈值
                    duplicates.append({
                        "file1": topics[i],
                        "file2": topics[j],
                        "similarity": similarity
                    })
        
        return duplicates
    
    def normalize_dates(self, file_path: str):
        """标准化日期格式（相对→绝对）"""
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 替换相对日期
        content = re.sub(r'(\d+) 天前', lambda m: self._days_ago_to_date(int(m.group(1))), content)
        content = re.sub(r'(\d+) 周前', lambda m: self._weeks_ago_to_date(int(m.group(1))), content)
        content = re.sub(r'上个月', self._last_month_to_date(), content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    def update_index(self, topics: list):
        """更新 MEMORY.md 索引"""
        index_content = f"""# 记忆索引

最后更新：{datetime.now().strftime('%Y-%m-%d %H:%M %Z')}

## 主题统计
- 总文件数：{len(topics)}
- 最近 7 天更新：{sum(1 for t in topics if (datetime.now() - t['modified']).days <= 7)}
- 总大小：{sum(t['size'] for t in topics) / 1024:.1f} KB

## 主题列表

"""
        # 按分类组织
        categories = {"user": [], "feedback": [], "project": [], "reference": [], "other": []}
        
        for topic in topics:
            name = topic["name"]
            if name.startswith("user-"):
                categories["user"].append(topic)
            elif name.startswith("feedback-"):
                categories["feedback"].append(topic)
            elif name.startswith("project-"):
                categories["project"].append(topic)
            elif name.startswith("reference-"):
                categories["reference"].append(topic)
            else:
                categories["other"].append(topic)
        
        for cat, items in categories.items():
            if items:
                cat_names = {"user": "用户偏好", "feedback": "工作反馈", 
                            "project": "项目约束", "reference": "外部引用", "other": "其他"}
                index_content += f"## {cat_names.get(cat, cat)}\n\n"
                for item in items:
                    display_name = item["name"].replace("-", " ").title()
                    index_content += f"- [{display_name}]({item['name']}.md)\n"
                index_content += "\n"
        
        with open(self.index_file, 'w', encoding='utf-8') as f:
            f.write(index_content)
    
    def _string_similarity(self, s1: str, s2: str) -> float:
        """简单字符串相似度计算"""
        set1, set2 = set(s1), set(s2)
        if not set1 or not set2:
            return 0.0
        return len(set1 & set2) / len(set1 | set2)
    
    def _days_ago_to_date(self, days: int) -> str:
        """将 'N 天前' 转换为绝对日期"""
        date = datetime.now() - timedelta(days=days)
        return date.strftime('%Y-%m-%d')
    
    def _weeks_ago_to_date(self, weeks: int) -> str:
        """将 'N 周前' 转换为绝对日期"""
        date = datetime.now() - timedelta(weeks=weeks)
        return date.strftime('%Y-%m-%d')
    
    def _last_month_to_date(self) -> str:
        """将 '上个月' 转换为绝对日期"""
        date = datetime.now() - timedelta(days=30)
        return date.strftime('%Y-%m')
    
    def run(self, dry_run: bool = False):
        """执行清理流程"""
        print(f"🔍 扫描记忆目录：{self.memory_root}")
        
        topics = self.scan_topics()
        print(f"📊 发现 {len(topics)} 个主题文件")
        
        duplicates = self.find_duplicates(topics)
        if duplicates:
            print(f"⚠️ 发现 {len(duplicates)} 对重复主题:")
            for dup in duplicates:
                print(f"  - {dup['file1']['name']} ↔ {dup['file2']['name']} ({dup['similarity']:.0%} 相似)")
        else:
            print("✅ 未发现重复主题")
        
        if not dry_run:
            print("📅 标准化日期格式...")
            for topic in topics:
                self.normalize_dates(topic["path"])
            
            print("📑 更新索引...")
            self.update_index(topics)
            
            print("✅ 清理完成!")
        else:
            print("🔍 预演模式，未执行实际修改")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="记忆清理脚本")
    parser.add_argument("--memory-root", default="/root/.openclaw/workspace/memory",
                       help="记忆根目录")
    parser.add_argument("--dry-run", action="store_true", help="预演模式")
    args = parser.parse_args()
    
    cleaner = MemoryCleaner(args.memory_root)
    cleaner.run(dry_run=args.dry_run)
```

**小投执行时间**: 2 小时

---

#### 步骤 4: 集成到 HEARTBEAT

**修改 HEARTBEAT.md**:
```markdown
# HEARTBEAT.md

## 每日检查（09:00 AM）
- [ ] 扫描 memory/ 目录，识别新增文件
- [ ] 更新 MEMORY.md 索引
- [ ] 检查过期文件（>30 天未更新）

## 每周检查（周一 09:00 AM）
- [ ] 运行 memory_cleanup.py --dry-run
- [ ] 识别重复主题
- [ ] 生成记忆统计报告

## 每月检查（1 号 09:00 AM）
- [ ] 归档旧记忆（>90 天）
- [ ] 清理临时文件
- [ ] 生成月度记忆摘要
```

**小投执行时间**: 1 小时

---

### 验收标准

| 检查项 | 标准 | 验证方法 |
|--------|------|----------|
| MEMORY.md 存在 | ✅ 文件存在且<10KB | `ls -la memory/MEMORY.md` |
| topics/ 目录 | ✅ 包含所有主题文件 | `ls memory/topics/ | wc -l` |
| 日期标准化 | ✅ 无相对日期 | `grep -r "天前\|周前" memory/topics/` |
| 清理脚本 | ✅ 可执行无错误 | `python3 memory_cleanup.py --dry-run` |
| HEARTBEAT 集成 | ✅ 每日/周/月任务 | 检查 HEARTBEAT.md |

---

## 🔴 P0-2: verification-gate 技能设计方案

### 现状分析

**智合实验室现有质量保证**:
```
code-review skill
├── 触发：PR 提交/代码审查请求
├── 执行：CodeRabbit AI 审查
├── 输出：审查报告 + 修复建议
└── 局限：无独立验证环节，依赖 AI 判断
```

**问题诊断**:
| 问题 | 影响 | 示例 |
|------|------|------|
| ❌ 无独立验证 | AI 说"完成"就信了 | CC Harness 教训：不要相信"声称完成" |
| ❌ 无验证证据 | 不知道测试是否真运行 | "测试通过"但无日志 |
| ❌ 无状态区分 | completed=verified? | 无法区分"声称完成"vs"验证完成" |

---

### CC Harness verification-gate 核心设计

**验证规则**（从 prompt-template 提取）:
```
1. 默认只读 review（不修改代码）
2. 挑战完成声明，不信任
3. 发现优先于总结
4. 如果验证未运行，直接说明

检查清单:
1. 变更是否匹配请求
2. 是否有证据证明验证真的运行了
3. 是否有明显回归或边界情况
4. 是否有内容被夸大声称"完成"

输出:
1. 发现按严重程度排序
2. 实际验证了什么
3. 什么仍未验证
4. 工作是否应视为完成
```

---

### 技能设计

**文件结构**:
```
skills/verification-gate/
├── SKILL.md
├── references/
│   ├── prompt-template.md
│   └── source-notes.md
└── scripts/
    └── verification_context.py
```

**SKILL.md**:
```markdown
---
name: verification-gate
description: 实现后独立验证环节，区分"声称完成"vs"验证完成"
---

# Verification Gate

使用场景：
- ✅ 实现后独立验证
- ✅ 检查测试是否真实运行
- ✅ 发现边界情况
- ✅ 回归检查
- ❌ 不用于初始实现
- ❌ 不用于紧急修复

## 验证规则

1. **只读模式** — 默认不修改代码
2. **发现优先** — 先列问题，后总结
3. **证据导向** — 要求验证日志/截图
4. **状态明确** — verified / unverified / failed

## 快速开始

```bash
# 收集验证上下文
python3 {baseDir}/scripts/verification_context.py --repo /path/to/repo --pr 123

# 使用 prompt 进行验证
/verification-gate --context verification_context.json
```

## 输出格式

```markdown
## 验证状态：✅ VERIFIED / ⚠️ UNVERIFIED / ❌ FAILED

## 发现（按严重程度）
1. 🔴 严重：...
2. 🟡 中等：...
3. 🟢 轻微：...

## 实际验证内容
- [x] 功能匹配请求
- [x] 测试运行证据
- [ ] 边界情况检查
- [ ] 回归测试

## 未验证内容
- 边界情况 X
- 性能影响

## 结论
工作应被视为：COMPLETE / NEEDS_WORK
```

## 支持文件
- Prompt template: references/prompt-template.md
- 上下文脚本: scripts/verification_context.py
```

---

### verification_context.py 脚本

```python
#!/usr/bin/env python3
"""
verification_context.py — 验证上下文收集脚本

功能:
1. 收集 PR/任务变更
2. 收集测试日志/证据
3. 收集相关文档
4. 生成验证上下文 JSON
"""

import os
import json
import subprocess
from pathlib import Path
from datetime import datetime

class VerificationContext:
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.context = {
            "repo": str(repo_path),
            "collected_at": datetime.now().isoformat(),
            "task": {},
            "changes": [],
            "tests": [],
            "documents": []
        }
    
    def collect_git_diff(self, pr_number: str = None) -> list:
        """收集 Git 变更"""
        changes = []
        
        try:
            # 获取最近提交的 diff
            cmd = ["git", "-C", str(self.repo_path), "diff", "HEAD~1", "--stat"]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            
            if result.returncode == 0:
                changes.append({
                    "type": "git_diff",
                    "content": result.stdout,
                    "source": "git diff HEAD~1"
                })
            
            # 如果有 PR 号，尝试获取 PR diff
            if pr_number:
                cmd = ["gh", "pr", "view", pr_number, "--json", "files"]
                result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
                if result.returncode == 0:
                    pr_files = json.loads(result.stdout)
                    changes.append({
                        "type": "pr_files",
                        "content": pr_files,
                        "source": f"PR #{pr_number}"
                    })
        except Exception as e:
            changes.append({
                "type": "error",
                "content": str(e),
                "source": "git_diff"
            })
        
        return changes
    
    def collect_test_logs(self, test_command: str = None) -> list:
        """收集测试日志"""
        logs = []
        
        # 常见测试日志位置
        log_paths = [
            "test-results.json",
            "coverage/lcov.info",
            ".test-results/",
            "logs/test.log"
        ]
        
        for log_path in log_paths:
            full_path = self.repo_path / log_path
            if full_path.exists():
                if full_path.is_file():
                    with open(full_path, 'r') as f:
                        logs.append({
                            "type": "test_log",
                            "path": log_path,
                            "content": f.read()[:10000],  # 限制大小
                            "source": log_path
                        })
                elif full_path.is_dir():
                    for f in full_path.glob("*"):
                        if f.is_file():
                            with open(f, 'r') as file:
                                logs.append({
                                    "type": "test_log",
                                    "path": str(f.relative_to(self.repo_path)),
                                    "content": file.read()[:10000],
                                    "source": str(f.relative_to(self.repo_path))
                                })
        
        # 运行测试命令（如果提供）
        if test_command:
            try:
                result = subprocess.run(
                    test_command,
                    shell=True,
                    capture_output=True,
                    text=True,
                    timeout=300,
                    cwd=str(self.repo_path)
                )
                logs.append({
                    "type": "test_run",
                    "command": test_command,
                    "stdout": result.stdout[-5000:],
                    "stderr": result.stderr[-5000:],
                    "returncode": result.returncode,
                    "source": "test_run"
                })
            except Exception as e:
                logs.append({
                    "type": "test_run_error",
                    "command": test_command,
                    "error": str(e),
                    "source": "test_run"
                })
        
        return logs
    
    def collect_task_summary(self, task_description: str = None) -> dict:
        """收集任务摘要"""
        summary = {
            "description": task_description,
            "source": "user_input"
        }
        
        # 尝试从文件读取任务描述
        task_files = ["TASK.md", "task.md", ".github/ISSUE_TEMPLATE.md"]
        for tf in task_files:
            full_path = self.repo_path / tf
            if full_path.exists():
                with open(full_path, 'r') as f:
                    summary["file_content"] = f.read()
                    summary["source"] = tf
                    break
        
        return summary
    
    def generate_context(self, pr_number: str = None, 
                        test_command: str = None,
                        task_description: str = None) -> dict:
        """生成完整验证上下文"""
        self.context["task"] = self.collect_task_summary(task_description)
        self.context["changes"] = self.collect_git_diff(pr_number)
        self.context["tests"] = self.collect_test_logs(test_command)
        
        return self.context
    
    def save_context(self, output_path: str = "verification_context.json"):
        """保存上下文到文件"""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.context, f, indent=2, ensure_ascii=False)
        print(f"✅ 验证上下文已保存：{output_path}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="验证上下文收集脚本")
    parser.add_argument("--repo", required=True, help="仓库路径")
    parser.add_argument("--pr", help="PR 号码")
    parser.add_argument("--test-command", help="测试命令")
    parser.add_argument("--task", help="任务描述")
    parser.add_argument("--output", default="verification_context.json", help="输出文件")
    args = parser.parse_args()
    
    ctx = VerificationContext(args.repo)
    context = ctx.generate_context(
        pr_number=args.pr,
        test_command=args.test_command,
        task_description=args.task
    )
    ctx.save_context(args.output)
    
    # 打印摘要
    print(f"\n📊 验证上下文摘要:")
    print(f"  仓库：{args.repo}")
    print(f"  变更文件：{len(context['changes'])}")
    print(f"  测试日志：{len(context['tests'])}")
    print(f"  任务描述：{'有' if context['task'].get('description') else '无'}")
```

---

### 集成到现有工作流

**gh-issues skill 集成**:
```markdown
原流程:
发现问题 → spawn 子代理 → 实现修复 → 提交 PR → 完成 ❌

新流程:
发现问题 → spawn 子代理 → 实现修复 → 提交 PR → verification-gate → ✅verified/❌failed
```

**集成点**:
1. PR 提交后自动触发 verification-gate
2. 收集验证上下文（diff + 测试日志）
3. 运行验证 prompt
4. 输出 verified/unverified/failed 状态
5. failed 时自动重新打开 PR

---

### 验收标准

| 检查项 | 标准 | 验证方法 |
|--------|------|----------|
| SKILL.md 存在 | ✅ 文件存在且结构完整 | `ls skills/verification-gate/` |
| 脚本可执行 | ✅ 无语法错误 | `python3 -m py_compile verification_context.py` |
| 上下文收集 | ✅ 能收集 diff + 测试日志 | 测试运行脚本 |
| 验证输出 | ✅ 包含 verified/unverified/failed | 检查 prompt 输出 |
| gh-issues 集成 | ✅ PR 流程自动触发 | 测试完整流程 |

---

## 📋 实施时间表

### 今日（04-02）

| 时间 | 任务 | 负责人 | 状态 |
|------|------|--------|------|
| 09:00-10:00 | 创建 MEMORY.md 索引 | 小投 | ⏳ |
| 10:00-11:00 | 迁移现有记忆到 topics/ | 小投 | ⏳ |
| 11:00-12:00 | **交付深化报告** | 小投 | ⏳ |
| 14:00-16:00 | 编写 memory_cleanup.py | 小投 | ⏳ |
| 16:00-18:00 | 设计 verification-gate SKILL.md | 小投 | ⏳ |

### 明日（04-03）

| 时间 | 任务 | 负责人 | 状态 |
|------|------|--------|------|
| 09:00-11:00 | 编写 verification_context.py | 小投 | ⏳ |
| 11:00-12:00 | 测试 verification-gate | 小码 | ⏳ |
| 14:00-16:00 | 集成到 gh-issues | 小投 + 小码 | ⏳ |
| 16:00-18:00 | 最终验收 | Rich | ⏳ |

---

## 🎯 需要 Rich 决策

1. **优先级确认**: P0（记忆管理 + 验证环节）本周完成，可以吗？
2. **资源分配**: 小码负责技术审查，可以吗？
3. **验收标准**: 上述验收标准是否需要调整？

---

_小投 | CIO 智合实验室_  
_2026-04-02 09:30 AM_
