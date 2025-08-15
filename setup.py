#!/usr/bin/env python3
"""
小红书爬虫安装脚本
"""

from setuptools import setup, find_packages
import os

# 读取README文件
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# 读取requirements文件
def read_requirements(filename):
    with open(filename, "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

# 项目信息
setup(
    name="xiaohongshu-spider",
    version="1.0.0",
    author="Your Name",
    author_email="your-email@example.com",
    description="A powerful web scraper for Xiaohongshu search pages with both command-line and web interface support",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/xiaohongshu_spider",
    project_urls={
        "Bug Tracker": "https://github.com/your-username/xiaohongshu_spider/issues",
        "Documentation": "https://github.com/your-username/xiaohongshu_spider#readme",
        "Source Code": "https://github.com/your-username/xiaohongshu_spider",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Internet :: WWW/HTTP",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Text Processing :: Markup :: HTML",
        "Topic :: Utilities",
    ],
    keywords="web-scraping, selenium, xiaohongshu, flask, automation",
    packages=find_packages(include=["xiaohongshu_spider", "xiaohongshu_spider.*"]),
    python_requires=">=3.9",
    install_requires=read_requirements("requirements.txt"),
    extras_require={
        "dev": read_requirements("requirements-dev.txt"),
        "deploy": read_requirements("requirements-deploy.txt"),
    },
    entry_points={
        "console_scripts": [
            "xiaohongshu-spider=xiaohongshu_spider.cli.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "xiaohongshu_spider": [
            "templates/*",
            "static/*",
            "web/templates/*",
            "web/static/*",
        ],
    },
    zip_safe=False,
)
