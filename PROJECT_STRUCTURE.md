# 🏗️ 项目结构

## 📁 目录结构

```
xiaohongshu_spider/
├── 📁 .github/                    # GitHub配置
│   ├── 📁 workflows/              # CI/CD工作流
│   ├── 📁 ISSUE_TEMPLATE/         # Issue模板
│   ├── CODEOWNERS                 # 代码所有者
│   ├── FUNDING.yml                # 赞助配置
│   └── project-description.md     # 项目描述
├── 📁 xiaohongshu_spider/         # 主包目录
│   ├── 📁 core/                   # 核心爬虫模块
│   ├── 📁 web/                    # Web界面模块
│   ├── 📁 cli/                    # 命令行模块
│   ├── 📁 utils/                  # 工具模块
│   └── __init__.py                # 包初始化
├── 📁 templates/                  # HTML模板
├── 📁 static/                     # 静态资源
├── 📁 docs/                       # 文档目录
├── 📁 tests/                      # 测试文件
├── 📁 scripts/                    # 脚本文件
├── 📁 docker/                     # Docker配置
├── 📄 README.md                   # 项目说明
├── 📄 LICENSE                     # 开源协议
├── 📄 CONTRIBUTING.md             # 贡献指南
├── 📄 CODE_OF_CONDUCT.md          # 行为准则
├── 📄 SECURITY.md                 # 安全策略
├── 📄 DEPLOYMENT.md               # 部署指南
├── 📄 PROJECT_STRUCTURE.md        # 项目结构
├── 📄 requirements.txt            # 生产依赖
├── 📄 requirements-dev.txt        # 开发依赖
├── 📄 requirements-deploy.txt     # 部署依赖
├── 📄 pyproject.toml             # 项目配置
├── 📄 setup.py                   # 安装脚本
├── 📄 Makefile                   # 构建脚本
├── 📄 Dockerfile                 # Docker镜像
├── 📄 docker-compose.yml         # Docker编排
├── 📄 nginx.conf                 # Nginx配置
├── 📄 deploy.sh                  # 部署脚本
├── 📄 app.py                     # Flask应用
├── 📄 run_web.py                 # Web服务启动
├── 📄 xiaohongshu_spider.py      # 主爬虫脚本
└── 📄 config.py                  # 配置文件
```

## 🔧 核心模块

### 📁 core/ - 核心爬虫模块
- **spider.py**: 主爬虫类，包含所有爬取逻辑
- **config.py**: 配置文件，包含CSS选择器和各种设置

### 📁 web/ - Web界面模块
- **app.py**: Flask应用主文件
- **templates/**: HTML模板文件
- **static/**: CSS、JavaScript、图片等静态资源

### 📁 cli/ - 命令行模块
- **main.py**: 命令行入口点
- **commands.py**: 各种命令实现

### 📁 utils/ - 工具模块
- **logger.py**: 日志配置
- **helpers.py**: 辅助函数

## 🚀 快速开始

### 开发环境
```bash
# 安装开发依赖
make install-dev

# 运行测试
make test

# 代码检查
make lint

# 格式化代码
make format
```

### 生产部署
```bash
# 安装生产依赖
make install

# 构建包
make build

# Docker部署
make docker-run
```

## 📚 文档说明

- **README.md**: 项目主要说明文档
- **DEPLOYMENT.md**: 详细的部署指南
- **CONTRIBUTING.md**: 贡献指南
- **CODE_OF_CONDUCT.md**: 社区行为准则
- **SECURITY.md**: 安全策略和漏洞报告

## 🐳 部署配置

- **Dockerfile**: 容器镜像构建
- **docker-compose.yml**: 服务编排
- **nginx.conf**: 反向代理配置
- **deploy.sh**: VPS部署脚本

## 🔍 开发工具

- **Makefile**: 自动化构建和测试
- **pyproject.toml**: 现代Python项目配置
- **setup.py**: 传统Python包安装
- **.github/workflows/**: CI/CD自动化
