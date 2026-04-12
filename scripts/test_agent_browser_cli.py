#!/usr/bin/env python3
"""
Agent Browser CLI 测试脚本
测试核心工作流：open → snapshot → interact → close
"""

import subprocess
import json
import time
from pathlib import Path

def run_cmd(cmd, timeout=30, capture=True):
    """运行命令并返回结果"""
    print(f"🔧 执行：{' '.join(cmd)}")
    try:
        result = subprocess.run(
            cmd,
            timeout=timeout,
            capture_output=capture,
            text=True
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired as e:
        return -1, "", f"Timeout after {timeout}s: {e}"
    except Exception as e:
        return -1, "", str(e)

def test_browser_cli():
    """测试 agent-browser CLI 完整工作流"""
    
    print("=" * 60)
    print("🧪 Agent Browser CLI 测试")
    print("=" * 60)
    
    # Test 1: 打开页面
    print("\n📍 Test 1: 打开页面")
    returncode, stdout, stderr = run_cmd(
        ["agent-browser", "open", "https://example.com"],
        timeout=30
    )
    if returncode == 0:
        print("✅ 页面打开成功")
    else:
        print(f"❌ 页面打开失败：{stderr}")
        return False
    
    # 等待页面加载
    time.sleep(2)
    
    # Test 2: 获取快照
    print("\n📍 Test 2: 获取页面快照")
    returncode, stdout, stderr = run_cmd(
        ["agent-browser", "snapshot", "-i", "--json"],
        timeout=30
    )
    if returncode == 0:
        print("✅ 快照获取成功")
        try:
            data = json.loads(stdout)
            elements = data.get("elements", [])
            print(f"   找到 {len(elements)} 个交互元素")
            for elem in elements[:5]:  # 显示前 5 个
                ref = elem.get("ref", "?")
                role = elem.get("role", "?")
                name = elem.get("name", "")[:50]
                print(f"   - @{ref}: {role} - {name}")
        except:
            print(f"   快照内容：{stdout[:200]}")
    else:
        print(f"❌ 快照获取失败：{stderr}")
        run_cmd(["agent-browser", "close"])
        return False
    
    # Test 3: 获取页面标题
    print("\n📍 Test 3: 获取页面标题")
    returncode, stdout, stderr = run_cmd(
        ["agent-browser", "get", "title"],
        timeout=10
    )
    if returncode == 0:
        print(f"✅ 页面标题：{stdout.strip()}")
    else:
        print(f"❌ 获取标题失败：{stderr}")
    
    # Test 4: 获取当前 URL
    print("\n📍 Test 4: 获取当前 URL")
    returncode, stdout, stderr = run_cmd(
        ["agent-browser", "get", "url"],
        timeout=10
    )
    if returncode == 0:
        print(f"✅ 当前 URL: {stdout.strip()}")
    else:
        print(f"❌ 获取 URL 失败：{stderr}")
    
    # Test 5: 关闭浏览器
    print("\n📍 Test 5: 关闭浏览器")
    returncode, stdout, stderr = run_cmd(
        ["agent-browser", "close"],
        timeout=10
    )
    if returncode == 0:
        print("✅ 浏览器已关闭")
    else:
        print(f"⚠️ 关闭浏览器失败：{stderr}")
    
    # 清理残留进程
    run_cmd(["pkill", "-f", "agent-browser"], capture=False)
    run_cmd(["pkill", "-f", "chromium"], capture=False)
    
    print("\n" + "=" * 60)
    print("✅ 测试完成")
    print("=" * 60)
    return True

if __name__ == "__main__":
    test_browser_cli()
