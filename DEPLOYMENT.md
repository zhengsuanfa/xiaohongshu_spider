# 🚀 小红书爬虫部署指南

## 📋 部署选项概览

由于我们的项目包含Python后端、Selenium浏览器自动化和ChromeDriver，**无法部署到Netlify**（只支持静态文件）。

### 🎯 推荐部署方案

| 方案 | 适用场景 | 成本 | 复杂度 | 推荐指数 |
|------|----------|------|--------|----------|
| **VPS部署** | 个人使用、小团队 | $5-20/月 | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Docker部署** | 生产环境、团队协作 | $10-50/月 | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **云平台部署** | 企业级、高可用 | $50+/月 | ⭐⭐⭐⭐ | ⭐⭐⭐ |

## 🖥️ 方案1：VPS部署（推荐）

### 系统要求
- **操作系统**：Ubuntu 20.04+ / CentOS 8+
- **内存**：最少2GB，推荐4GB+
- **存储**：最少20GB
- **网络**：公网IP，开放80/443端口

### 快速部署步骤

#### 1. 连接VPS
```bash
ssh root@your-server-ip
```

#### 2. 运行部署脚本
```bash
# 下载部署脚本
wget https://raw.githubusercontent.com/your-repo/xiaohongshu_spider/main/deploy.sh

# 添加执行权限
chmod +x deploy.sh

# 运行部署脚本
./deploy.sh
```

#### 3. 上传应用代码
```bash
# 在本地打包代码
tar -czf xiaohongshu-spider.tar.gz ./*

# 上传到VPS
scp xiaohongshu-spider.tar.gz root@your-server-ip:/opt/

# 在VPS上解压
cd /opt
tar -xzf xiaohongshu-spider.tar.gz
chown -R root:root xiaohongshu-spider/
```

#### 4. 启动服务
```bash
# 重启服务
systemctl restart xiaohongshu-spider
systemctl restart nginx

# 检查状态
systemctl status xiaohongshu-spider
systemctl status nginx
```

### 管理命令
```bash
# 查看日志
journalctl -u xiaohongshu-spider -f

# 重启服务
systemctl restart xiaohongshu-spider

# 停止服务
systemctl stop xiaohongshu-spider

# 查看端口占用
netstat -tlnp | grep :8080
```

## 🐳 方案2：Docker部署

### 环境要求
- Docker 20.10+
- Docker Compose 2.0+
- 至少2GB可用内存

### 部署步骤

#### 1. 克隆项目
```bash
git clone https://github.com/your-repo/xiaohongshu_spider.git
cd xiaohongshu_spider
```

#### 2. 构建并启动
```bash
# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d

# 查看状态
docker-compose ps
```

#### 3. 查看日志
```bash
# 查看爬虫服务日志
docker-compose logs -f xiaohongshu-spider

# 查看Nginx日志
docker-compose logs -f nginx
```

### 管理命令
```bash
# 停止服务
docker-compose down

# 重启服务
docker-compose restart

# 更新代码后重新构建
docker-compose build --no-cache
docker-compose up -d
```

## ☁️ 方案3：云平台部署

### Heroku部署
```bash
# 安装Heroku CLI
curl https://cli-assets.heroku.com/install.sh | sh

# 登录Heroku
heroku login

# 创建应用
heroku create your-app-name

# 添加构建包
heroku buildpacks:add heroku/google-chrome
heroku buildpacks:add heroku/chromedriver

# 部署
git push heroku main

# 打开应用
heroku open
```

### Railway部署
1. 连接GitHub仓库
2. 自动检测Python项目
3. 配置环境变量
4. 自动部署

### Render部署
1. 连接GitHub仓库
2. 选择Python环境
3. 配置构建命令
4. 设置环境变量

## 🔧 环境配置

### 环境变量
```bash
# 生产环境配置
export FLASK_ENV=production
export PYTHONUNBUFFERED=1
export CHROME_HEADLESS=true
export WEBDRIVER_TIMEOUT=30
```

### 安全配置
```bash
# 防火墙设置
ufw allow 80/tcp
ufw allow 443/tcp
ufw allow 22/tcp
ufw enable

# SSL证书（可选）
apt install certbot python3-certbot-nginx
certbot --nginx -d your-domain.com
```

## 📊 监控和维护

### 健康检查
```bash
# 检查服务状态
curl http://your-server-ip/api/status

# 检查Nginx状态
curl http://your-server-ip/health
```

### 日志管理
```bash
# 创建日志目录
mkdir -p /var/log/xiaohongshu-spider

# 配置日志轮转
cat > /etc/logrotate.d/xiaohongshu-spider << EOF
/var/log/xiaohongshu-spider/*.log {
    daily
    missingok
    rotate 7
    compress
    delaycompress
    notifempty
    create 644 root root
}
EOF
```

### 备份策略
```bash
# 创建备份脚本
cat > /opt/backup.sh << 'EOF'
#!/bin/bash
BACKUP_DIR="/opt/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/xiaohongshu-spider_$DATE.tar.gz \
    /opt/xiaohongshu-spider/web_results.json \
    /opt/xiaohongshu-spider/logs/

# 保留最近7天的备份
find $BACKUP_DIR -name "*.tar.gz" -mtime +7 -delete
EOF

chmod +x /opt/backup.sh

# 添加到crontab
echo "0 2 * * * /opt/backup.sh" | crontab -
```

## 🚨 故障排除

### 常见问题

#### 1. Chrome启动失败
```bash
# 检查Chrome安装
google-chrome --version

# 检查ChromeDriver
chromedriver --version

# 检查权限
ls -la /usr/local/bin/chromedriver
```

#### 2. 端口被占用
```bash
# 查看端口占用
netstat -tlnp | grep :8080

# 杀死进程
kill -9 <PID>
```

#### 3. 内存不足
```bash
# 查看内存使用
free -h

# 增加swap空间
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile
```

## 📞 技术支持

### 获取帮助
- **GitHub Issues**：报告bug和功能请求
- **文档**：查看详细配置说明
- **社区**：加入用户讨论群

### 联系信息
- **邮箱**：support@example.com
- **微信**：xiaohongshu-spider-support

---

**🎉 恭喜！您的爬虫系统已经成功部署到生产环境！**

现在可以通过 `http://your-server-ip` 访问您的爬虫Web界面了！
