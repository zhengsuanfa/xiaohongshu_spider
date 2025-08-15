# 🕷️ 小红书爬虫 (Xiaohongshu Spider)

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)
[![Selenium](https://img.shields.io/badge/Selenium-4.0+-orange.svg)](https://selenium-python.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/your-username/xiaohongshu_spider)](https://github.com/your-username/xiaohongshu_spider)
[![Forks](https://img.shields.io/github/forks/your-username/xiaohongshu_spider)](https://github.com/your-username/xiaohongshu_spider)

> 🚀 一个功能强大的小红书搜索页面爬虫，支持命令行和Web界面两种使用方式，内置反爬虫机制和智能数据提取。

## ✨ 功能特性

- 🔍 **智能搜索**：支持关键词搜索，自动构建搜索URL
- 🎯 **灵活配置**：可自定义爬取笔记数量（1-50条）
- 🌐 **双界面支持**：命令行工具 + 现代化Web界面
- 🛡️ **反爬虫机制**：User-Agent轮换、随机延时、自动化检测绕过
- 📱 **实时监控**：Web界面实时显示爬取进度和状态
- 💾 **数据持久化**：自动保存结果到JSON文件，支持下载
- 🐳 **容器化部署**：支持Docker一键部署
- 🔧 **易于扩展**：模块化设计，便于功能扩展

## 🚀 快速开始

### 环境要求

- Python 3.9+
- Chrome浏览器
- ChromeDriver（自动管理）

### 安装依赖

```bash
# 克隆项目
git clone https://github.com/your-username/xiaohongshu_spider.git
cd xiaohongshu_spider

# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt
```

### 命令行使用

```bash
# 基本使用（默认爬取10条笔记）
python xiaohongshu_spider.py "心理学"

# 自定义爬取数量
python xiaohongshu_spider.py "美食" 20

# 查看帮助
python xiaohongshu_spider.py
```

### Web界面使用

```bash
# 启动Web服务
python run_web.py

# 访问 http://localhost:8080
```

## 🎯 使用场景

- 📊 **数据分析**：收集小红书内容数据进行分析
- 🔍 **市场调研**：了解特定话题的热度和趋势
- 📝 **内容创作**：获取创作灵感和素材
- 🎓 **学术研究**：社交媒体内容研究
- 💼 **商业应用**：竞品分析和市场监控

## 🏗️ 项目结构

```
xiaohongshu_spider/
├── 📁 core/                    # 核心爬虫模块
│   ├── xiaohongshu_spider.py  # 主爬虫类
│   └── config.py              # 配置文件
├── 🌐 web/                     # Web界面
│   ├── app.py                 # Flask应用
│   ├── templates/             # HTML模板
│   └── static/                # 静态资源
├── 🐳 docker/                  # 容器化部署
│   ├── Dockerfile             # Docker镜像
│   ├── docker-compose.yml     # 服务编排
│   └── nginx.conf             # Nginx配置
├── 📚 docs/                    # 文档
│   ├── README.md              # 项目说明
│   ├── DEPLOYMENT.md          # 部署指南
│   └── API.md                 # API文档
├── 🧪 tests/                   # 测试文件
├── 📋 requirements.txt         # Python依赖
└── 🚀 run_web.py              # Web服务启动脚本
```

## 🔧 配置说明

### 环境变量

```bash
# 生产环境配置
export FLASK_ENV=production
export CHROME_HEADLESS=true
export WEBDRIVER_TIMEOUT=30
```

### 自定义配置

编辑 `config.py` 文件来自定义：

```python
# 搜索配置
SEARCH_CONFIG = {
    "base_url": "https://www.xiaohongshu.com/search_result",
    "timeout": 30,
    "max_notes": 50
}

# 反爬虫配置
ANTI_SPIDER_CONFIG = {
    "user_agents": [...],
    "delay_range": (2, 5),
    "retry_times": 3
}
```

## 🚀 部署方案

### 1. VPS部署（推荐）

```bash
# 运行部署脚本
chmod +x deploy.sh
./deploy.sh
```

### 2. Docker部署

```bash
# 构建并启动
docker-compose up -d

# 查看状态
docker-compose ps
```

### 3. 云平台部署

支持Heroku、Railway、Render等平台，详细说明请参考 [DEPLOYMENT.md](DEPLOYMENT.md)。

## 📊 API接口

### 爬虫控制

- `POST /api/start_spider` - 启动爬虫
- `POST /api/stop_spider` - 停止爬虫
- `GET /api/status` - 获取爬虫状态

### 数据管理

- `GET /api/results` - 获取爬取结果
- `GET /api/download` - 下载结果文件
- `POST /api/clear_results` - 清除结果

### 请求示例

```bash
# 启动爬虫
curl -X POST http://localhost:8080/api/start_spider \
  -H "Content-Type: application/json" \
  -d '{"keyword": "心理学", "note_count": 15}'

# 获取状态
curl http://localhost:8080/api/status
```

## 🛡️ 反爬虫机制

- **User-Agent轮换**：随机选择不同的浏览器标识
- **延时策略**：随机等待2-5秒，模拟人工操作
- **自动化检测绕过**：使用 `--disable-blink-features=AutomationControlled`
- **Cookie管理**：支持手动登录和Cookie导入
- **请求频率控制**：智能控制爬取速度

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 贡献方式

1. 🐛 **报告Bug**：在Issues中报告问题
2. 💡 **功能建议**：提出新功能想法
3. 📝 **代码贡献**：提交Pull Request
4. 📚 **文档改进**：完善项目文档
5. 🌟 **Star支持**：给项目点个Star

### 开发环境设置

```bash
# 克隆项目
git clone https://github.com/your-username/xiaohongshu_spider.git
cd xiaohongshu_spider

# 创建开发分支
git checkout -b feature/your-feature-name

# 安装开发依赖
pip install -r requirements-dev.txt

# 运行测试
python -m pytest tests/

# 提交代码
git add .
git commit -m "feat: add new feature"
git push origin feature/your-feature-name
```

### 代码规范

- 遵循PEP 8 Python代码规范
- 使用类型注解（Type Hints）
- 编写清晰的文档字符串
- 添加必要的注释说明

## 📄 开源协议

本项目采用 [MIT License](LICENSE) 开源协议。

```
MIT License

Copyright (c) 2024 Xiaohongshu Spider Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 🚨 免责声明

- 本项目仅供学习和研究使用
- 请遵守相关网站的使用条款和robots.txt
- 请合理控制爬取频率，避免对目标网站造成压力
- 使用者需自行承担使用风险，开发者不承担任何责任

## 📞 联系我们

- 🌐 **项目主页**：https://github.com/your-username/xiaohongshu_spider
- 📧 **邮箱**：your-email@example.com
- 💬 **讨论区**：https://github.com/your-username/xiaohongshu_spider/discussions
- 🐛 **问题反馈**：https://github.com/your-username/xiaohongshu_spider/issues

## 🙏 致谢

感谢以下开源项目的支持：

- [Selenium](https://selenium-python.readthedocs.io/) - 浏览器自动化
- [Flask](https://flask.palletsprojects.com/) - Web框架
- [ChromeDriver](https://chromedriver.chromium.org/) - Chrome驱动
- [Bootstrap](https://getbootstrap.com/) - UI框架

---

<div align="center">

**如果这个项目对您有帮助，请给个 ⭐ Star 支持一下！**

[![GitHub stars](https://img.shields.io/github/stars/your-username/xiaohongshu_spider?style=social)](https://github.com/your-username/xiaohongshu_spider)
[![GitHub forks](https://github.com/your-username/xiaohongshu_spider/network/members)](https://github.com/your-username/xiaohongshu_spider/network/members)
[![GitHub issues](https://img.shields.io/github/issues/your-username/xiaohongshu_spider)](https://github.com/your-username/xiaohongshu_spider/issues)

</div>
