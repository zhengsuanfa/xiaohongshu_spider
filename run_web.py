#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
启动小红书爬虫Web界面
"""

import os
import sys
import webbrowser
import time
from app import app

def main():
    """主函数"""
    print("=" * 50)
    print("🚀 小红书爬虫 Web 界面")
    print("=" * 50)
    print()
    
    # 检查依赖
    try:
        import flask
        print("✅ Flask 依赖检查通过")
    except ImportError:
        print("❌ 缺少 Flask 依赖，请运行: pip3 install -r requirements.txt")
        sys.exit(1)
    
    try:
        from xiaohongshu_spider import XiaohongshuSpider
        print("✅ 爬虫模块检查通过")
    except ImportError:
        print("❌ 爬虫模块导入失败，请检查文件完整性")
        sys.exit(1)
    
    print()
    print("🌐 正在启动Web服务器...")
    print("📱 服务器启动后会自动打开浏览器")
    print("🔧 如果浏览器没有自动打开，请手动访问: http://localhost:5000")
    print()
    
    # 延迟启动浏览器
    def open_browser():
        time.sleep(2)
        webbrowser.open('http://localhost:8080')
    
    # 在新线程中启动浏览器
    import threading
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # 启动Flask应用
    try:
        app.run(debug=False, host='0.0.0.0', port=8080)
    except KeyboardInterrupt:
        print("\n👋 服务器已停止")
    except Exception as e:
        print(f"❌ 服务器启动失败: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
