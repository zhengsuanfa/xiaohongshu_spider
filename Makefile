.PHONY: help install install-dev install-deploy clean test test-cov lint format type-check security-check build dist docker-build docker-run docker-stop docs serve clean-all

# 默认目标
help:
	@echo "🚀 小红书爬虫 - 开发命令"
	@echo ""
	@echo "📦 安装相关:"
	@echo "  install         安装生产依赖"
	@echo "  install-dev     安装开发依赖"
	@echo "  install-deploy  安装部署依赖"
	@echo ""
	@echo "🧪 测试相关:"
	@echo "  test            运行测试"
	@echo "  test-cov        运行测试并生成覆盖率报告"
	@echo ""
	@echo "🔍 代码质量:"
	@echo "  lint            代码检查"
	@echo "  format          代码格式化"
	@echo "  type-check      类型检查"
	@echo "  security-check  安全检查"
	@echo ""
	@echo "🏗️  构建相关:"
	@echo "  build           构建包"
	@echo "  dist            创建分发包"
	@echo ""
	@echo "🐳 Docker相关:"
	@echo "  docker-build    构建Docker镜像"
	@echo "  docker-run      运行Docker容器"
	@echo "  docker-stop     停止Docker容器"
	@echo ""
	@echo "📚 文档相关:"
	@echo "  docs            生成文档"
	@echo "  serve           启动开发服务器"
	@echo ""
	@echo "🧹 清理相关:"
	@echo "  clean           清理构建文件"
	@echo "  clean-all       清理所有生成的文件"

# 安装依赖
install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements-dev.txt

install-deploy:
	pip install -r requirements-deploy.txt

# 测试
test:
	python -m pytest tests/ -v

test-cov:
	python -m pytest tests/ --cov=xiaohongshu_spider --cov-report=html --cov-report=term

# 代码质量
lint:
	flake8 xiaohongshu_spider/ tests/
	black --check xiaohongshu_spider/ tests/

format:
	black xiaohongshu_spider/ tests/
	isort xiaohongshu_spider/ tests/

type-check:
	mypy xiaohongshu_spider/

security-check:
	bandit -r xiaohongshu_spider/
	safety check

# 构建
build:
	python setup.py build

dist:
	python setup.py sdist bdist_wheel

# Docker
docker-build:
	docker build -t xiaohongshu-spider .

docker-run:
	docker-compose up -d

docker-stop:
	docker-compose down

# 文档
docs:
	cd docs && make html

# 开发服务器
serve:
	python run_web.py

# 清理
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .mypy_cache/

clean-all: clean
	rm -rf .venv/
	rm -rf __pycache__/
	rm -rf xiaohongshu_spider/__pycache__/
	rm -rf xiaohongshu_spider/*/__pycache__/
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete
	find . -name "*.pyd" -delete
	find . -name "__pycache__" -type d -exec rm -rf {} +
	find . -name "*.log" -delete

# 快速检查
check: lint type-check security-check test

# 预提交检查
pre-commit: format lint type-check security-check test

# 发布前检查
pre-release: clean-all install-dev check build dist
