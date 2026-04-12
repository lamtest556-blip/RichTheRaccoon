# Errors - 错误日志

> 记录命令/操作失败、API/工具出错

> **最后更新**: 2026-03-18

---

## 2026-03-18

### [ERR-20260318-001] 记忆压缩导致失忆

**Priority**: high
**Status**: resolved
**Area**: memory

### 摘要
上下文压缩后，Rich 忘记中午的对话内容（身份重新定义讨论）

### 错误信息
```
会话重启后，之前对话内容被压缩成 summary，丢失细节
```

### 上下文
- 触发时间：2026-03-18 15:15 PM
- 问题：中午 12:00 的身份讨论，下午 15:15 忘记了
- 原因：对话内容只存在于上下文中，没有写入文件

### 解决方案
1. ✅ 重要对话立即写入 `memory/YYYY-MM-DD.md`
2. ✅ 会话开始自动读取今日记忆
3. ✅ QMD 检索系统（中期）

### 元数据
- Reproducible: yes
- See Also: LRN-20260318-001

---

### [ERR-20260303-002] git clone 超时

**Priority**: low
**Status**: resolved
**Area**: infra

### 摘要
克隆 GitHub 仓库时连接超时

### 错误信息
```
Process exited with signal SIGTERM
```

### 上下文
- 执行的命令：`git clone https://github.com/yanhongxi-openclaw/proactive-self-improving-agent.git`
- 失败次数：2 次
- 网络环境：VPS（可能有 DPI）

### 解决方案
改用 web_fetch 直接获取 raw 文件内容

### 元数据
- Reproducible: no
- See Also: 无

---

*旧日志：`.learnings/ERRORS.md` (已迁移)*
