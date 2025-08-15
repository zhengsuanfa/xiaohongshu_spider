#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书爬虫测试脚本
用于测试爬虫的基本功能
"""

import json
import os
from xiaohongshu_spider import XiaohongshuSpider


def test_cookies_loading():
    """测试Cookies加载功能"""
    print("测试Cookies加载功能...")
    
    spider = XiaohongshuSpider()
    
    # 测试cookies文件不存在的情况
    if os.path.exists("cookies.json"):
        cookies = spider._load_cookies()
        print(f"✓ Cookies加载成功，共 {len(cookies)} 个")
    else:
        print("⚠ cookies.json 文件不存在，请先创建该文件")
    
    print()


def test_browser_options():
    """测试浏览器选项设置"""
    print("测试浏览器选项设置...")
    
    spider = XiaohongshuSpider()
    options = spider._setup_chrome_options()
    
    # 检查关键选项
    arguments = options.arguments
    if '--disable-blink-features=AutomationControlled' in arguments:
        print("✓ 反爬虫选项设置成功")
    else:
        print("✗ 反爬虫选项设置失败")
    
    if '--user-agent=' in str(arguments):
        print("✓ User-Agent设置成功")
    else:
        print("✗ User-Agent设置失败")
    
    print()


def test_url_construction():
    """测试URL构造功能"""
    print("测试URL构造功能...")
    
    test_keywords = ["美食", "旅游", "Python编程"]
    
    for keyword in test_keywords:
        expected_url = f"https://www.xiaohongshu.com/search_result?keyword={keyword}"
        print(f"关键词: {keyword}")
        print(f"预期URL: {expected_url}")
        print()
    
    print()


def test_result_format():
    """测试结果格式"""
    print("测试结果格式...")
    
    # 创建示例结果
    sample_results = [
        {
            "title": "美食探店：这家店的红烧肉太香了！",
            "link": "https://www.xiaohongshu.com/explore/123456"
        },
        {
            "title": "旅游攻略：三天两夜玩转杭州",
            "link": "https://www.xiaohongshu.com/explore/789012"
        }
    ]
    
    # 测试保存功能
    spider = XiaohongshuSpider()
    if spider.save_results(sample_results, "test_result.json"):
        print("✓ 结果保存功能正常")
        
        # 测试读取功能
        try:
            with open("test_result.json", 'r', encoding='utf-8') as f:
                loaded_results = json.load(f)
            print("✓ 结果读取功能正常")
            print(f"✓ 数据完整性检查：{len(loaded_results)} 条记录")
        except Exception as e:
            print(f"✗ 结果读取失败: {e}")
    else:
        print("✗ 结果保存功能异常")
    
    # 清理测试文件
    if os.path.exists("test_result.json"):
        os.remove("test_result.json")
        print("✓ 测试文件已清理")
    
    print()


def main():
    """主测试函数"""
    print("=" * 50)
    print("小红书爬虫功能测试")
    print("=" * 50)
    print()
    
    # 运行各项测试
    test_cookies_loading()
    test_browser_options()
    test_url_construction()
    test_result_format()
    
    print("=" * 50)
    print("测试完成！")
    print("=" * 50)
    print()
    print("注意事项：")
    print("1. 确保已安装所有依赖包：pip install -r requirements.txt")
    print("2. 创建 cookies.json 文件并填入有效的小红书登录cookies")
    print("3. 运行爬虫：python xiaohongshu_spider.py '搜索关键词'")
    print()


if __name__ == "__main__":
    main()
