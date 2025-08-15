#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书爬虫配置文件
"""

# 浏览器设置
BROWSER_CONFIG = {
    "window_size": "1920,1080",
    "headless": False,  # 是否无头模式，调试时建议设为False
    "disable_images": True,  # 是否禁用图片加载以提高速度
    "disable_javascript": False,  # 是否禁用JavaScript
}

# 反爬虫设置
ANTI_CRAWLING_CONFIG = {
    "min_delay": 2.0,  # 最小延时（秒）
    "max_delay": 5.0,  # 最大延时（秒）
    "page_load_timeout": 15,  # 页面加载超时时间（秒）
    "element_wait_timeout": 10,  # 元素等待超时时间（秒）
}

# 搜索设置
SEARCH_CONFIG = {
    "max_notes": 10,  # 最大抓取笔记数量
    "base_url": "https://www.xiaohongshu.com",
    "search_path": "/search_result",
}

# 文件路径
FILE_PATHS = {
    "cookies": "cookies.json",
    "output": "result.json",
    "log": "spider.log",
}

# User-Agent列表
USER_AGENTS = [
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36',
]

# CSS选择器配置（根据实际页面结构调整）
CSS_SELECTORS = {
    # 笔记容器选择器
    "note_container": [
        "[data-id]",  # 笔记的唯一标识
        ".note-item",  # 笔记项
        ".search-item",  # 搜索项
        ".content-item",  # 内容项
        ".note-card",  # 笔记卡片
        ".search-card",  # 搜索卡片
        ".content-card",  # 内容卡片
        "[class*='note']",  # 包含note的类名
        "[class*='search']",  # 包含search的类名
        "[class*='content']",  # 包含content的类名
        "[class*='card']",  # 包含card的类名
        "article",  # 文章标签
        ".item",  # 通用项
    ],
    
    # 标题选择器
    "title": [
        ".title",  # 标题类
        ".note-title",  # 笔记标题
        ".search-title",  # 搜索标题
        ".content-title",  # 内容标题
        ".card-title",  # 卡片标题
        ".item-title",  # 项标题
        "h1", "h2", "h3", "h4", "h5", "h6",  # 标题标签
        "[class*='title']",  # 包含title的类名
        "[class*='name']",  # 包含name的类名
        "[class*='text']",  # 包含text的类名
        ".note-content .title",  # 笔记内容中的标题
        ".search-content .title",  # 搜索内容中的标题
        ".content-text .title",  # 内容文本中的标题
        "[data-title]",  # data-title属性
        "[title]",  # title属性
        ".content",  # 内容
        ".note-content",  # 笔记内容
        ".search-content",  # 搜索内容
        ".text",  # 文本
        ".description",  # 描述
    ],
    
    # 链接选择器
    "link": [
        "a",  # 链接标签
        "[href]",  # 有href属性的元素
        ".link",  # 链接类
        ".note-link",  # 笔记链接
        ".search-link",  # 搜索链接
        ".content-link",  # 内容链接
        ".card-link",  # 卡片链接
        ".item-link",  # 项链接
    ],
    
    # 内容选择器
    "content": [
        ".content",  # 内容
        ".note-content",  # 笔记内容
        ".search-content",  # 搜索内容
        ".text",  # 文本
        ".description",  # 描述
        "[class*='content']",  # 包含content的类名
        "[class*='text']",  # 包含text的类名
    ],
}
