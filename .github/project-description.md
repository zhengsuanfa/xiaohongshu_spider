# 🕷️ 小红书爬虫 (Xiaohongshu Spider)

一个功能强大的小红书搜索页面爬虫，支持命令行和Web界面两种使用方式，内置反爬虫机制和智能数据提取。

## ✨ 主要特性

- 🔍 **智能搜索**：支持关键词搜索，自动构建搜索URL
- 🎯 **灵活配置**：可自定义爬取笔记数量（1-50条）
- 🌐 **双界面支持**：命令行工具 + 现代化Web界面
- 🛡️ **反爬虫机制**：User-Agent轮换、随机延时、自动化检测绕过
- 📱 **实时监控**：Web界面实时显示爬取进度和状态
- 💾 **数据持久化**：自动保存结果到JSON文件，支持下载
- 🐳 **容器化部署**：支持Docker一键部署
- 🔧 **易于扩展**：模块化设计，便于功能扩展

## 🚀 快速开始

```bash
# 克隆项目
git clone https://github.com/your-username/xiaohongshu_spider.git
cd xiaohongshu_spider

# 安装依赖
pip install -r requirements.txt

# 命令行使用
python xiaohongshu_spider.py "心理学"

# Web界面使用
python run_web.py
```

## 📚 文档

- [部署指南](DEPLOYMENT.md)
- [贡献指南](CONTRIBUTING.md)
- [API文档](docs/API.md)

## 🤝 贡献

我们欢迎所有形式的贡献！请查看 [贡献指南](CONTRIBUTING.md) 了解如何参与。

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

## 🌟 支持项目

如果这个项目对您有帮助，请给个 ⭐ Star 支持一下！

---

**让数据收集变得简单高效！** 🚀
