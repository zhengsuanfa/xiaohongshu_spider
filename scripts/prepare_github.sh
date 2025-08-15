#!/bin/bash

# 🚀 GitHub开源项目准备脚本
# 这个脚本帮助您准备将项目发布到GitHub

echo "🚀 开始准备GitHub开源项目..."

# 检查是否在git仓库中
if [ ! -d ".git" ]; then
    echo "❌ 错误：当前目录不是git仓库"
    echo "请先运行: git init"
    exit 1
fi

# 检查是否有未提交的更改
if [ -n "$(git status --porcelain)" ]; then
    echo "⚠️  警告：有未提交的更改"
    echo "建议先提交所有更改"
    read -p "是否继续？(y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 更新.gitignore文件
echo "📝 更新.gitignore文件..."
cat >> .gitignore << 'EOF'

# 开发环境
.env
.env.local
.env.*.local

# 测试覆盖率
.coverage
htmlcov/
.pytest_cache/

# 构建文件
build/
dist/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp
*.swo

# 系统文件
.DS_Store
Thumbs.db

# 日志文件
*.log
logs/

# 临时文件
*.tmp
*.temp
temp/

# 敏感信息
cookies.json
web_results.json
result.json
spider.log
EOF

# 创建初始提交
echo "📦 创建初始提交..."
git add .
git commit -m "feat: initial commit - 小红书爬虫项目

- 核心爬虫功能
- Web界面支持
- Docker部署配置
- 完整文档"

# 创建main分支（如果不存在）
if git show-ref --verify --quiet refs/heads/main; then
    echo "✅ main分支已存在"
else
    echo "🌿 创建main分支..."
    git checkout -b main
fi

# 添加远程仓库提示
echo ""
echo "🎯 下一步操作："
echo ""
echo "1. 在GitHub上创建新仓库："
echo "   - 访问 https://github.com/new"
echo "   - 仓库名：xiaohongshu_spider"
echo "   - 描述：小红书搜索页面爬虫，支持命令行和Web界面"
echo "   - 选择公开"
echo "   - 不要初始化README、.gitignore或license"
echo ""
echo "2. 添加远程仓库："
echo "   git remote add origin https://github.com/YOUR_USERNAME/xiaohongshu_spider.git"
echo ""
echo "3. 推送到GitHub："
echo "   git push -u origin main"
echo ""
echo "4. 设置仓库："
echo "   - 添加项目描述"
echo "   - 设置主题标签：python, selenium, web-scraping, flask, automation"
echo "   - 启用Issues和Discussions"
echo "   - 设置分支保护规则"
echo ""
echo "5. 创建第一个Release："
echo "   git tag -a v1.0.0 -m 'First release'"
echo "   git push origin v1.0.0"
echo ""

# 检查是否需要更新个人信息
echo "🔧 需要更新的文件："
echo "   - README.md (替换your-username为您的GitHub用户名)"
echo "   - LICENSE (更新版权信息)"
echo "   - pyproject.toml (更新作者信息)"
echo "   - .github/ 目录下的配置文件"
echo ""

echo "✅ GitHub开源项目准备完成！"
echo "🎉 现在您可以按照上述步骤将项目发布到GitHub了！"
