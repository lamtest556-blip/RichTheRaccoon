#!/usr/bin/env python3
"""
ConcertWatch 单元测试
"""

import unittest
import os
import json
import tempfile
from concert_watch import ConcertWatch


class TestConcertWatch(unittest.TestCase):
    """ConcertWatch 测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.temp_dir = tempfile.mkdtemp()
        self.config_path = os.path.join(self.temp_dir, "test_config.json")
        self.watcher = ConcertWatch(config_path=self.config_path)
    
    def tearDown(self):
        """测试后清理"""
        if os.path.exists(self.config_path):
            os.remove(self.config_path)
        os.rmdir(self.temp_dir)
    
    def test_add_artist(self):
        """测试添加艺人"""
        self.watcher.add_artist("周杰伦", priority=3)
        self.assertEqual(len(self.watcher.config["artists"]), 1)
        self.assertEqual(self.watcher.config["artists"][0]["name"], "周杰伦")
        self.assertEqual(self.watcher.config["artists"][0]["priority"], 3)
    
    def test_remove_artist(self):
        """测试移除艺人"""
        self.watcher.add_artist("周杰伦")
        self.watcher.add_artist("陈奕迅")
        
        result = self.watcher.remove_artist("周杰伦")
        self.assertTrue(result)
        self.assertEqual(len(self.watcher.config["artists"]), 1)
        self.assertEqual(self.watcher.config["artists"][0]["name"], "陈奕迅")
    
    def test_remove_nonexistent_artist(self):
        """测试移除不存在的艺人"""
        result = self.watcher.remove_artist("不存在的艺人")
        self.assertFalse(result)
    
    def test_config_persistence(self):
        """测试配置持久化"""
        self.watcher.add_artist("林俊杰", priority=2)
        
        # 重新加载配置
        new_watcher = ConcertWatch(config_path=self.config_path)
        self.assertEqual(len(new_watcher.config["artists"]), 1)
        self.assertEqual(new_watcher.config["artists"][0]["name"], "林俊杰")
    
    def test_default_config(self):
        """测试默认配置"""
        self.assertIn("cities", self.watcher.config)
        self.assertIn("上海", self.watcher.config["cities"])
        self.assertTrue(self.watcher.config["notify"])
        self.assertEqual(self.watcher.config["check_interval"], 300)


if __name__ == "__main__":
    unittest.main()
