#!/usr/bin/env python3
"""
Agent Browser Wrapper - 浏览器自动化包装器

基于 Playwright 的浏览器自动化工具，提供简洁的 API 用于子代理集成。

用法:
    from agent_browser_wrapper import AgentBrowser
    
    with AgentBrowser() as browser:
        browser.open("https://example.com")
        elements = browser.snapshot()
        browser.fill("input[name='q']", "search")
        browser.click("button[type='submit']")
"""

import os
import sys
import time
import json
from typing import List, Dict, Optional, Any
from pathlib import Path

# 代理配置
os.environ['HTTP_PROXY'] = 'http://127.0.0.1:7890'
os.environ['HTTPS_PROXY'] = 'http://127.0.0.1:7890'

try:
    from playwright.sync_api import sync_playwright, TimeoutError, Page, Browser, Playwright
except ImportError:
    print("❌ 请安装 Playwright: pip install playwright")
    print("   然后运行：playwright install chromium")
    sys.exit(1)


class AgentBrowser:
    """
    浏览器自动化包装器（基于 Playwright）
    
    提供类似 agent-browser CLI 的简洁 API，但更稳定可靠。
    """
    
    def __init__(self, headless: bool = True, timeout: int = 30000):
        """
        初始化浏览器包装器
        
        Args:
            headless: 是否无头模式（默认 True）
            timeout: 默认超时时间（毫秒，默认 30000）
        """
        self.headless = headless
        self.default_timeout = timeout
        self._playwright: Optional[Playwright] = None
        self.browser: Optional[Browser] = None
        self.page: Optional[Page] = None
        self._elements_cache: List[Dict] = []
    
    def __enter__(self):
        """上下文管理器入口"""
        self._playwright = sync_playwright().start()
        self.browser = self._playwright.chromium.launch(
            headless=self.headless,
            args=[
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-gpu',
            ]
        )
        self.page = self.browser.new_page(
            viewport={'width': 1280, 'height': 720}
        )
        self.page.set_default_timeout(self.default_timeout)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        try:
            if self.browser:
                self.browser.close()
            if self._playwright:
                self._playwright.stop()
        except:
            pass
    
    # ========== 导航方法 ==========
    
    def open(self, url: str, timeout: Optional[int] = None, wait_until: str = "networkidle") -> 'AgentBrowser':
        """
        打开页面
        
        Args:
            url: 目标 URL
            timeout: 超时时间（毫秒）
            wait_until: 等待状态 ("load", "domcontentloaded", "networkidle", "commit")
        
        Returns:
            self
        """
        if not self.page:
            raise RuntimeError("Browser not initialized. Use 'with AgentBrowser() as browser:'")
        
        timeout = timeout or self.default_timeout
        self.page.goto(url, timeout=timeout, wait_until=wait_until)
        self._elements_cache = []  # 清除缓存
        return self
    
    def reload(self) -> 'AgentBrowser':
        """刷新页面"""
        if self.page:
            self.page.reload()
            self._elements_cache = []
        return self
    
    def back(self) -> 'AgentBrowser':
        """后退"""
        if self.page:
            self.page.go_back()
            self._elements_cache = []
        return self
    
    def forward(self) -> 'AgentBrowser':
        """前进"""
        if self.page:
            self.page.go_forward()
            self._elements_cache = []
        return self
    
    # ========== 快照方法 ==========
    
    def snapshot(self, interactive_only: bool = True, max_elements: int = 100) -> List[Dict]:
        """
        获取页面快照（元素列表）
        
        Args:
            interactive_only: 仅返回可交互元素
            max_elements: 最大返回数量
        
        Returns:
            元素列表，每个元素包含 ref, tag, text, role 等
        """
        if not self.page:
            return []
        
        # 获取所有元素
        elements = self.page.query_selector_all("*")
        result = []
        
        interactive_tags = {'a', 'button', 'input', 'select', 'textarea'}
        interactive_roles = {'button', 'link', 'textbox', 'combobox', 'listbox', 'menuitem'}
        
        for i, elem in enumerate(elements):
            if len(result) >= max_elements:
                break
            
            try:
                tag = elem.evaluate("e => e.tagName.toLowerCase()")
                role = elem.get_attribute("role") or ""
                
                # 过滤非交互元素
                if interactive_only:
                    if tag not in interactive_tags and role not in interactive_roles:
                        # 检查是否有 onclick 或其他交互属性
                        has_onclick = bool(elem.get_attribute("onclick"))
                        has_clickable = bool(elem.get_attribute("data-clickable"))
                        if not has_onclick and not has_clickable:
                            continue
                
                # 获取元素信息
                text = elem.inner_text().strip()[:200] if elem.inner_text() else ""
                name = elem.get_attribute("name") or ""
                placeholder = elem.get_attribute("placeholder") or ""
                href = elem.get_attribute("href") or ""
                
                result.append({
                    "ref": f"@e{len(result)}",
                    "index": len(result),
                    "tag": tag,
                    "role": role,
                    "text": text,
                    "name": name,
                    "placeholder": placeholder,
                    "href": href,
                    "visible": elem.is_visible(),
                })
            except Exception as e:
                continue
        
        self._elements_cache = result
        return result
    
    def get_element_by_ref(self, ref: str) -> Optional[Any]:
        """通过 ref 获取元素"""
        if not ref.startswith("@e"):
            return None
        
        try:
            index = int(ref[2:])
            if 0 <= index < len(self._elements_cache):
                # 重新查询元素（因为缓存可能过期）
                elements = self.page.query_selector_all("*")
                if index < len(elements):
                    return elements[index]
        except:
            pass
        return None
    
    # ========== 交互方法 ==========
    
    def click(self, ref_or_selector: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """
        点击元素
        
        Args:
            ref_or_selector: 元素引用 (@e1) 或 CSS 选择器
            timeout: 超时时间
        
        Returns:
            self
        """
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        
        # 如果是 ref，转换为选择器
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            if elem:
                elem.click(timeout=timeout)
            else:
                raise ValueError(f"Element not found: {ref_or_selector}")
        else:
            self.page.click(ref_or_selector, timeout=timeout)
        
        return self
    
    def dblclick(self, ref_or_selector: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """双击元素"""
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            if elem:
                elem.dblclick(timeout=timeout)
        else:
            self.page.dblclick(ref_or_selector, timeout=timeout)
        
        return self
    
    def fill(self, ref_or_selector: str, text: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """
        填充输入框
        
        Args:
            ref_or_selector: 元素引用或选择器
            text: 要填充的文本
            timeout: 超时时间
        
        Returns:
            self
        """
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            if elem:
                elem.fill(text, timeout=timeout)
        else:
            self.page.fill(ref_or_selector, text, timeout=timeout)
        
        return self
    
    def type(self, ref_or_selector: str, text: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """
        打字（不清空现有内容）
        
        Args:
            ref_or_selector: 元素引用或选择器
            text: 要输入的文本
            timeout: 超时时间
        
        Returns:
            self
        """
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            if elem:
                elem.press("End", timeout=1000)  # 移动到末尾
                elem.type(text, timeout=timeout)
        else:
            self.page.press(ref_or_selector, "End", timeout=1000)
            self.page.type(ref_or_selector, text, timeout=timeout)
        
        return self
    
    def press(self, key: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """
        按键
        
        Args:
            key: 键名 (Enter, Tab, Escape, etc.)
            timeout: 超时时间
        
        Returns:
            self
        """
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        self.page.keyboard.press(key, timeout=timeout)
        return self
    
    def hover(self, ref_or_selector: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """悬停元素"""
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            if elem:
                elem.hover(timeout=timeout)
        else:
            self.page.hover(ref_or_selector, timeout=timeout)
        
        return self
    
    def select(self, ref_or_selector: str, value: str, timeout: Optional[int] = None) -> 'AgentBrowser':
        """选择下拉选项"""
        if not self.page:
            return self
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            if elem:
                elem.select_option(value, timeout=timeout)
        else:
            self.page.select_option(ref_or_selector, value, timeout=timeout)
        
        return self
    
    # ========== 获取信息方法 ==========
    
    def get_text(self, ref_or_selector: str, timeout: Optional[int] = None) -> str:
        """获取元素文本"""
        if not self.page:
            return ""
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            return elem.inner_text(timeout=timeout) if elem else ""
        else:
            return self.page.inner_text(ref_or_selector, timeout=timeout)
    
    def get_html(self, ref_or_selector: str, timeout: Optional[int] = None) -> str:
        """获取元素 HTML"""
        if not self.page:
            return ""
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            return elem.inner_html(timeout=timeout) if elem else ""
        else:
            return self.page.inner_html(ref_or_selector, timeout=timeout)
    
    def get_value(self, ref_or_selector: str, timeout: Optional[int] = None) -> str:
        """获取输入框值"""
        if not self.page:
            return ""
        
        timeout = timeout or self.default_timeout
        
        if ref_or_selector.startswith("@e"):
            elem = self.get_element_by_ref(ref_or_selector)
            return elem.input_value(timeout=timeout) if elem else ""
        else:
            return self.page.input_value(ref_or_selector, timeout=timeout)
    
    def get_url(self) -> str:
        """获取当前 URL"""
        return self.page.url if self.page else ""
    
    def get_title(self) -> str:
        """获取页面标题"""
        return self.page.title() if self.page else ""
    
    # ========== 等待方法 ==========
    
    def wait(self, ref_or_selector: Optional[str] = None, timeout: int = 5000) -> 'AgentBrowser':
        """
        等待
        
        Args:
            ref_or_selector: 元素引用或选择器（可选）
            timeout: 超时时间（毫秒）
        
        Returns:
            self
        """
        if not self.page:
            return self
        
        if ref_or_selector:
            if ref_or_selector.startswith("@e"):
                elem = self.get_element_by_ref(ref_or_selector)
                if elem:
                    elem.wait_for_element_state("visible", timeout=timeout)
            else:
                self.page.wait_for_selector(ref_or_selector, timeout=timeout)
        else:
            self.page.wait_for_timeout(timeout)
        
        return self
    
    def wait_for_text(self, text: str, timeout: int = 5000) -> 'AgentBrowser':
        """等待文本出现"""
        if self.page:
            self.page.wait_for_function(
                f"document.body.innerText.includes('{text}')",
                timeout=timeout
            )
        return self
    
    def wait_for_url(self, pattern: str, timeout: int = 5000) -> 'AgentBrowser':
        """等待 URL 匹配"""
        if self.page:
            self.page.wait_for_url(pattern, timeout=timeout)
        return self
    
    def wait_for_load(self, state: str = "networkidle", timeout: int = 30000) -> 'AgentBrowser':
        """等待页面加载状态"""
        if self.page:
            self.page.wait_for_load_state(state, timeout=timeout)
        return self
    
    # ========== 截图和 PDF ==========
    
    def screenshot(self, path: Optional[str] = None, full_page: bool = False) -> Optional[bytes]:
        """
        截图
        
        Args:
            path: 保存路径（可选）
            full_page: 是否完整页面
        
        Returns:
            图片数据（bytes）或 None
        """
        if not self.page:
            return None
        
        options = {'full_page': full_page}
        if path:
            options['path'] = path
        
        return self.page.screenshot(**options)
    
    def pdf(self, path: str) -> bool:
        """
        保存为 PDF
        
        Args:
            path: 保存路径
        
        Returns:
            是否成功
        """
        if not self.page:
            return False
        
        self.page.pdf(path=path)
        return True
    
    # ========== Cookies 和状态 ==========
    
    def get_cookies(self) -> List[Dict]:
        """获取所有 Cookies"""
        return self.page.context.cookies() if self.page else []
    
    def set_cookie(self, name: str, value: str, **kwargs) -> 'AgentBrowser':
        """设置 Cookie"""
        if self.page:
            self.page.context.add_cookies([{'name': name, 'value': value, **kwargs}])
        return self
    
    def clear_cookies(self) -> 'AgentBrowser':
        """清除所有 Cookies"""
        if self.page:
            self.page.context.clear_cookies()
        return self
    
    def save_state(self, path: str) -> bool:
        """保存浏览器状态"""
        try:
            state = {
                'cookies': self.get_cookies(),
                'url': self.get_url(),
            }
            with open(path, 'w') as f:
                json.dump(state, f, indent=2)
            return True
        except:
            return False
    
    def load_state(self, path: str) -> bool:
        """加载浏览器状态"""
        try:
            with open(path, 'r') as f:
                state = json.load(f)
            
            if 'cookies' in state:
                self.page.context.add_cookies(state['cookies'])
            if 'url' in state:
                self.open(state['url'])
            return True
        except:
            return False
    
    # ========== JavaScript ==========
    
    def eval(self, js_code: str) -> Any:
        """执行 JavaScript"""
        if self.page:
            return self.page.evaluate(js_code)
        return None
    
    def inject_js(self, js_code: str) -> 'AgentBrowser':
        """注入 JavaScript"""
        if self.page:
            self.page.add_script_tag(content=js_code)
        return self
    
    # ========== 工具方法 ==========
    
    def scroll(self, direction: str = "down", pixels: int = 500) -> 'AgentBrowser':
        """滚动页面"""
        if self.page:
            if direction == "down":
                self.page.evaluate(f"window.scrollBy(0, {pixels})")
            elif direction == "up":
                self.page.evaluate(f"window.scrollBy(0, -{pixels})")
            elif direction == "left":
                self.page.evaluate(f"window.scrollBy(-{pixels}, 0)")
            elif direction == "right":
                self.page.evaluate(f"window.scrollBy({pixels}, 0)")
        return self
    
    def scroll_into_view(self, ref_or_selector: str) -> 'AgentBrowser':
        """滚动元素到可视区域"""
        if self.page:
            if ref_or_selector.startswith("@e"):
                elem = self.get_element_by_ref(ref_or_selector)
                if elem:
                    elem.scroll_into_view_if_needed()
            else:
                self.page.locator(ref_or_selector).scroll_into_view_if_needed()
        return self
    
    def close(self):
        """关闭浏览器"""
        self.__exit__(None, None, None)


# ========== 便捷函数 ==========

def quick_snapshot(url: str, headless: bool = True) -> List[Dict]:
    """快速快照：打开页面并返回元素列表"""
    with AgentBrowser(headless=headless) as browser:
        browser.open(url)
        return browser.snapshot()


def quick_text(url: str, selector: str, headless: bool = True) -> str:
    """快速获取元素文本"""
    with AgentBrowser(headless=headless) as browser:
        browser.open(url)
        return browser.get_text(selector)


def quick_fill_and_click(url: str, fill_selector: str, fill_text: str, click_selector: str, headless: bool = True):
    """快速填充并点击"""
    with AgentBrowser(headless=headless) as browser:
        browser.open(url)
        browser.fill(fill_selector, fill_text)
        browser.click(click_selector)
        browser.wait(timeout=3000)
        return browser.snapshot()


# ========== CLI 入口 ==========

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Agent Browser Wrapper CLI")
    parser.add_argument("command", choices=["open", "snapshot", "text", "fill", "click"], help="命令")
    parser.add_argument("target", help="URL 或选择器")
    parser.add_argument("--text", "-t", help="填充文本")
    parser.add_argument("--headless", action="store_true", default=True, help="无头模式")
    parser.add_argument("--output", "-o", help="输出文件")
    
    args = parser.parse_args()
    
    if args.command == "open":
        with AgentBrowser(headless=args.headless) as browser:
            browser.open(args.target)
            print(f"✅ 已打开：{browser.get_url()}")
            print(f"📄 标题：{browser.get_title()}")
    
    elif args.command == "snapshot":
        elements = quick_snapshot(args.target, headless=args.headless)
        print(f"📊 找到 {len(elements)} 个元素:")
        for elem in elements[:20]:
            print(f"  {elem['ref']}: {elem['tag']} - {elem['text'][:50]}")
    
    elif args.command == "text":
        text = quick_text(args.target, "body", headless=args.headless)
        print(text[:1000])
    
    elif args.command == "fill":
        if not args.text:
            print("❌ 需要 --text 参数")
            sys.exit(1)
        # 示例：填充并搜索
        print(f"填充 {args.target} = {args.text}")
    
    elif args.command == "click":
        print(f"点击 {args.target}")
