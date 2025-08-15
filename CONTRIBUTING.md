# 🤝 贡献指南

感谢您对小红书爬虫项目的关注！我们欢迎所有形式的贡献，无论是代码、文档、测试还是反馈。

## 🚀 快速开始

### 1. Fork 项目
1. 访问 [项目主页](https://github.com/your-username/xiaohongshu_spider)
2. 点击右上角的 "Fork" 按钮
3. 选择您的 GitHub 账户

### 2. 克隆您的 Fork
```bash
git clone https://github.com/your-username/xiaohongshu_spider.git
cd xiaohongshu_spider
```

### 3. 添加上游仓库
```bash
git remote add upstream https://github.com/your-username/xiaohongshu_spider.git
```

### 4. 创建功能分支
```bash
git checkout -b feature/your-feature-name
# 或者修复bug
git checkout -b fix/your-bug-description
```

## 📝 贡献类型

### 🐛 Bug 报告
如果您发现了bug，请在 [Issues](https://github.com/your-username/xiaohongshu_spider/issues) 中报告：

**Bug报告模板：**
```markdown
## Bug 描述
简要描述bug是什么

## 重现步骤
1. 第一步
2. 第二步
3. 第三步

## 期望行为
描述您期望看到的行为

## 实际行为
描述实际发生的行为

## 环境信息
- 操作系统：Windows 10 / macOS 12 / Ubuntu 20.04
- Python版本：3.9.7
- 浏览器版本：Chrome 96.0.4664.110

## 附加信息
任何其他相关信息，如错误日志、截图等
```

### 💡 功能建议
如果您有新功能想法，也请在Issues中提出：

**功能建议模板：**
```markdown
## 功能描述
详细描述您希望添加的功能

## 使用场景
描述这个功能在什么情况下有用

## 实现建议
如果您有实现思路，请在这里描述

## 优先级
高/中/低
```

### 🔧 代码贡献
如果您想贡献代码，请遵循以下步骤：

#### 开发环境设置
```bash
# 创建虚拟环境
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或 .venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 安装开发依赖
pip install pytest pytest-cov black flake8 mypy
```

#### 代码规范
- **Python代码**：遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/) 规范
- **类型注解**：使用类型提示（Type Hints）
- **文档字符串**：为所有函数和类添加文档字符串
- **注释**：为复杂逻辑添加注释

#### 测试要求
- 为新功能编写测试用例
- 确保所有测试通过
- 保持测试覆盖率不低于80%

```bash
# 运行测试
python -m pytest tests/

# 运行测试并生成覆盖率报告
python -m pytest tests/ --cov=. --cov-report=html

# 代码格式化
black .

# 代码检查
flake8 .
mypy .
```

#### 提交规范
使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

```bash
# 功能新增
git commit -m "feat: add support for custom note count"

# Bug修复
git commit -m "fix: resolve quick select button issue"

# 文档更新
git commit -m "docs: update deployment guide"

# 代码重构
git commit -m "refactor: optimize note extraction logic"

# 测试相关
git commit -m "test: add tests for note count validation"
```

### 📚 文档贡献
文档同样重要！您可以：

- 完善README.md
- 添加代码注释
- 编写使用教程
- 翻译文档
- 修复文档错误

### 🌟 其他贡献
- 给项目点Star
- 分享项目到社交媒体
- 帮助其他用户解决问题
- 参与项目讨论

## 🔄 提交流程

### 1. 更新您的分支
```bash
git fetch upstream
git checkout main
git merge upstream/main
git checkout feature/your-feature-name
git merge main
```

### 2. 提交您的更改
```bash
git add .
git commit -m "feat: add new feature"
git push origin feature/your-feature-name
```

### 3. 创建Pull Request
1. 访问您的GitHub仓库
2. 点击 "Compare & pull request"
3. 填写PR描述
4. 等待代码审查

**PR描述模板：**
```markdown
## 更改描述
简要描述这次更改的内容

## 更改类型
- [ ] Bug修复
- [ ] 新功能
- [ ] 文档更新
- [ ] 代码重构
- [ ] 性能优化
- [ ] 测试相关

## 测试
- [ ] 本地测试通过
- [ ] 添加了新的测试用例
- [ ] 所有测试通过

## 检查清单
- [ ] 代码遵循项目规范
- [ ] 添加了必要的文档
- [ ] 更新了相关文档
- [ ] 没有引入新的警告
- [ ] 测试覆盖率没有下降

## 相关Issue
Closes #123
```

## 📋 代码审查

### 审查标准
- 代码质量和可读性
- 功能完整性和正确性
- 测试覆盖率
- 文档完整性
- 性能影响
- 安全性考虑

### 审查流程
1. 自动化检查（CI/CD）
2. 代码审查者审查
3. 维护者最终审查
4. 合并到主分支

## 🏷️ 标签说明

我们使用以下标签来分类Issues和PRs：

- `bug` - Bug报告
- `enhancement` - 功能增强
- `documentation` - 文档相关
- `good first issue` - 适合新手的简单问题
- `help wanted` - 需要帮助的问题
- `priority: high` - 高优先级
- `priority: medium` - 中优先级
- `priority: low` - 低优先级

## 🎯 新手友好

如果您是第一次贡献开源项目，我们推荐从以下开始：

1. **查看 `good first issue` 标签的问题**
2. **阅读现有代码和文档**
3. **在Issues中提问**
4. **从小改动开始**

## 📞 获取帮助

如果您在贡献过程中遇到问题：

- 在 [Issues](https://github.com/your-username/xiaohongshu_spider/issues) 中提问
- 在 [Discussions](https://github.com/your-username/xiaohongshu_spider/discussions) 中讨论
- 查看现有文档和代码示例

## 🙏 致谢

感谢所有为这个项目做出贡献的开发者！您的贡献让这个项目变得更好。

---

**记住：每一个贡献，无论大小，都是宝贵的！** 🎉
