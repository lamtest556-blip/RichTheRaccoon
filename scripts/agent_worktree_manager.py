#!/usr/bin/env python3
"""
Agent Worktree Manager - Git Worktree 集成管理器

用于管理子代理的 Git Worktree 隔离工作区，支持多子代理并行开发。

功能:
- 创建/删除子代理 worktree
- 列出所有活跃 worktree
- 清理过期 worktree
- 集成 sessions_spawn 流程

用法:
    # 创建子代理 worktree
    python agent_worktree_manager.py create subagent-001
    
    # 列出所有 worktree
    python agent_worktree_manager.py list
    
    # 删除 worktree
    python agent_worktree_manager.py remove subagent-001
    
    # 清理过期 worktree（>24 小时）
    python agent_worktree_manager.py cleanup
"""

import os
import sys
import json
import subprocess
import shutil
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import argparse


# 配置
WORKSPACE_ROOT = Path("/root/.openclaw/workspace")
WORKTREES_DIR = WORKSPACE_ROOT / "worktrees"
STATE_FILE = WORKSPACE_ROOT / ".worktree_state.json"
MAX_AGE_HOURS = 24  # worktree 最大存活时间


class WorktreeManager:
    """Git Worktree 管理器"""
    
    def __init__(self, workspace_root: Path = WORKSPACE_ROOT):
        self.workspace_root = workspace_root
        self.worktrees_dir = workspace_root / "worktrees"
        self.state_file = workspace_root / ".worktree_state.json"
        self.git_dir = workspace_root / ".git"
        
        # 确保 worktrees 目录存在
        self.worktrees_dir.mkdir(exist_ok=True)
    
    def _run_git(self, args: List[str], check: bool = True) -> subprocess.CompletedProcess:
        """运行 Git 命令"""
        cmd = ["git", "-C", str(self.workspace_root)] + args
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=check,
                timeout=30
            )
            return result
        except subprocess.TimeoutExpired:
            raise RuntimeError(f"Git command timeout: {' '.join(cmd)}")
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"Git command failed: {e.stderr}")
    
    def _load_state(self) -> Dict:
        """加载状态文件"""
        if self.state_file.exists():
            try:
                with open(self.state_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def _save_state(self, state: Dict):
        """保存状态文件"""
        with open(self.state_file, 'w') as f:
            json.dump(state, f, indent=2, default=str)
    
    def create(self, worktree_id: str, branch: Optional[str] = None, detach: bool = False) -> Dict:
        """
        创建子代理 worktree
        
        Args:
            worktree_id: 子代理 ID（如 subagent-001）
            branch: 分支名（可选，默认当前分支）
            detach: 是否 detached HEAD
        
        Returns:
            worktree 信息
        """
        worktree_path = self.worktrees_dir / worktree_id
        
        # 检查是否已存在
        if worktree_path.exists():
            raise RuntimeError(f"Worktree already exists: {worktree_id}")
        
        # 构建 Git 命令
        args = ["worktree", "add"]
        
        if detach:
            args.append("--detach")
        elif branch:
            args.extend(["-b", branch])
        
        args.append(str(worktree_path))
        
        # 执行创建
        self._run_git(args)
        
        # 记录状态
        state = self._load_state()
        state[worktree_id] = {
            "path": str(worktree_path),
            "created_at": datetime.now().isoformat(),
            "branch": branch or "current",
            "pid": os.getpid(),
        }
        self._save_state(state)
        
        # 返回信息
        return {
            "id": worktree_id,
            "path": str(worktree_path),
            "branch": branch or self._get_current_branch(),
            "created_at": state[worktree_id]["created_at"],
            "status": "active",
        }
    
    def remove(self, worktree_id: str, force: bool = False) -> bool:
        """
        删除 worktree
        
        Args:
            worktree_id: 子代理 ID
            force: 强制删除（即使有未提交更改）
        
        Returns:
            是否成功
        """
        worktree_path = self.worktrees_dir / worktree_id
        
        if not worktree_path.exists():
            print(f"⚠️ Worktree not found: {worktree_id}")
            return False
        
        # 强制删除工作区文件
        if force:
            try:
                shutil.rmtree(worktree_path)
            except Exception as e:
                raise RuntimeError(f"Failed to remove worktree directory: {e}")
        else:
            # 正常删除（Git 管理）
            args = ["worktree", "remove"]
            if force:
                args.append("--force")
            args.append(str(worktree_path))
            self._run_git(args)
        
        # 更新状态
        state = self._load_state()
        if worktree_id in state:
            del state[worktree_id]
            self._save_state(state)
        
        return True
    
    def list(self) -> List[Dict]:
        """
        列出所有 worktree
        
        Returns:
            worktree 列表
        """
        # 从 Git 获取
        result = self._run_git(["worktree", "list", "--porcelain"])
        
        worktrees = []
        current = {}
        
        for line in result.stdout.split('\n'):
            if line.startswith('worktree '):
                if current:
                    worktrees.append(current)
                current = {'path': line.split(' ', 1)[1]}
            elif line.startswith('HEAD '):
                current['head'] = line.split(' ', 1)[1]
            elif line.startswith('branch '):
                current['branch'] = line.split(' ', 1)[1]
            elif line.startswith('detached'):
                current['detached'] = True
        
        if current:
            worktrees.append(current)
        
        # 合并状态信息
        state = self._load_state()
        for wt in worktrees:
            wt_id = Path(wt['path']).name
            if wt_id in state:
                wt['id'] = wt_id
                wt['created_at'] = state[wt_id]['created_at']
                wt['is_subagent'] = True
            else:
                wt['id'] = wt_id
                wt['is_subagent'] = False
        
        return worktrees
    
    def get(self, worktree_id: str) -> Optional[Dict]:
        """获取单个 worktree 信息"""
        worktrees = self.list()
        for wt in worktrees:
            if wt.get('id') == worktree_id:
                return wt
        return None
    
    def cleanup(self, max_age_hours: int = MAX_AGE_HOURS) -> List[str]:
        """
        清理过期 worktree
        
        Args:
            max_age_hours: 最大存活时间（小时）
        
        Returns:
            已删除的 worktree ID 列表
        """
        state = self._load_state()
        removed = []
        cutoff = datetime.now() - timedelta(hours=max_age_hours)
        
        for worktree_id, info in list(state.items()):
            try:
                created_at = datetime.fromisoformat(info['created_at'])
                if created_at < cutoff:
                    print(f"🗑️ 清理过期 worktree: {worktree_id} (创建时间：{created_at})")
                    self.remove(worktree_id, force=True)
                    removed.append(worktree_id)
            except Exception as e:
                print(f"⚠️ 清理失败 {worktree_id}: {e}")
        
        return removed
    
    def _get_current_branch(self) -> str:
        """获取当前分支"""
        result = self._run_git(["branch", "--show-current"])
        return result.stdout.strip() or "HEAD (detached)"
    
    def spawn_context(self, worktree_id: str) -> Dict:
        """
        为子代理生成 spawn 上下文
        
        Args:
            worktree_id: 子代理 ID
        
        Returns:
            spawn 上下文字典
        """
        worktree_path = self.worktrees_dir / worktree_id
        
        # 创建 worktree（如果不存在）
        if not worktree_path.exists():
            self.create(worktree_id)
        
        return {
            "worktree_id": worktree_id,
            "worktree_path": str(worktree_path),
            "workspace_root": str(self.workspace_root),
            "git_branch": self._get_current_branch(),
            "created_at": datetime.now().isoformat(),
        }


def main():
    """CLI 入口"""
    parser = argparse.ArgumentParser(description="Agent Worktree Manager")
    parser.add_argument("command", choices=["create", "remove", "list", "cleanup", "info", "spawn"])
    parser.add_argument("worktree_id", nargs="?", help="Worktree ID (subagent-xxx)")
    parser.add_argument("--branch", "-b", help="Branch name")
    parser.add_argument("--detach", action="store_true", help="Detached HEAD")
    parser.add_argument("--force", "-f", action="store_true", help="Force remove")
    parser.add_argument("--max-age", type=int, default=MAX_AGE_HOURS, help="Max age in hours for cleanup")
    parser.add_argument("--json", action="store_true", help="JSON output")
    
    args = parser.parse_args()
    manager = WorktreeManager()
    
    try:
        if args.command == "create":
            if not args.worktree_id:
                print("❌ 需要 worktree_id")
                sys.exit(1)
            result = manager.create(args.worktree_id, args.branch, args.detach)
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                print(f"✅ 创建 worktree: {args.worktree_id}")
                print(f"   路径：{result['path']}")
                print(f"   分支：{result['branch']}")
        
        elif args.command == "remove":
            if not args.worktree_id:
                print("❌ 需要 worktree_id")
                sys.exit(1)
            result = manager.remove(args.worktree_id, args.force)
            if args.json:
                print(json.dumps({"success": result, "id": args.worktree_id}))
            else:
                if result:
                    print(f"✅ 已删除 worktree: {args.worktree_id}")
                else:
                    print(f"❌ 删除失败：{args.worktree_id}")
        
        elif args.command == "list":
            worktrees = manager.list()
            if args.json:
                print(json.dumps(worktrees, indent=2))
            else:
                print(f"📊 Worktrees ({len(worktrees)}):")
                for wt in worktrees:
                    marker = "🤖" if wt.get('is_subagent') else "📁"
                    print(f"  {marker} {wt.get('id', 'unknown')} - {wt.get('branch', 'unknown')} @ {wt.get('path', 'unknown')}")
        
        elif args.command == "cleanup":
            removed = manager.cleanup(args.max_age)
            if args.json:
                print(json.dumps({"removed": removed}))
            else:
                print(f"🗑️ 清理完成，删除 {len(removed)} 个过期 worktree")
                for wt_id in removed:
                    print(f"   - {wt_id}")
        
        elif args.command == "info":
            if not args.worktree_id:
                print("❌ 需要 worktree_id")
                sys.exit(1)
            result = manager.get(args.worktree_id)
            if result:
                if args.json:
                    print(json.dumps(result, indent=2))
                else:
                    print(f"📋 Worktree 信息:")
                    for key, value in result.items():
                        print(f"   {key}: {value}")
            else:
                print(f"❌ Worktree 不存在：{args.worktree_id}")
        
        elif args.command == "spawn":
            if not args.worktree_id:
                print("❌ 需要 worktree_id")
                sys.exit(1)
            context = manager.spawn_context(args.worktree_id)
            if args.json:
                print(json.dumps(context, indent=2))
            else:
                print(f"✅ Spawn 上下文:")
                print(f"   Worktree: {context['worktree_id']}")
                print(f"   路径：{context['worktree_path']}")
                print(f"   分支：{context['git_branch']}")
    
    except Exception as e:
        print(f"❌ 错误：{e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
