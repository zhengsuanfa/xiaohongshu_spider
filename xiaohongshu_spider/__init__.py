"""
小红书爬虫 (Xiaohongshu Spider)

一个功能强大的小红书搜索页面爬虫，支持命令行和Web界面两种使用方式，
内置反爬虫机制和智能数据提取。

主要特性:
- 智能搜索：支持关键词搜索，自动构建搜索URL
- 灵活配置：可自定义爬取笔记数量（1-50条）
- 双界面支持：命令行工具 + 现代化Web界面
- 反爬虫机制：User-Agent轮换、随机延时、自动化检测绕过
- 实时监控：Web界面实时显示爬取进度和状态
- 数据持久化：自动保存结果到JSON文件，支持下载
- 容器化部署：支持Docker一键部署
- 易于扩展：模块化设计，便于功能扩展
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your-email@example.com"
__license__ = "MIT"
__url__ = "https://github.com/your-username/xiaohongshu_spider"

from .core.spider import XiaohongshuSpider
from .web.app import create_app

__all__ = [
    "XiaohongshuSpider",
    "create_app",
    "__version__",
    "__author__",
    "__email__",
    "__license__",
    "__url__",
]
