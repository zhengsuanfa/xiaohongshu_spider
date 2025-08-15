#!/bin/bash

# 小红书爬虫 VPS 部署脚本

echo "🚀 开始部署小红书爬虫到VPS..."

# 检查是否为root用户
if [ "$EUID" -ne 0 ]; then
    echo "❌ 请使用root权限运行此脚本"
    exit 1
fi

# 更新系统
echo "📦 更新系统包..."
apt update && apt upgrade -y

# 安装必要的系统包
echo "🔧 安装系统依赖..."
apt install -y python3 python3-pip python3-venv nginx curl wget unzip

# 安装Chrome浏览器
echo "🌐 安装Chrome浏览器..."
wget -q -O - https://dl.google.com/linux/linux_signing_key.pub | apt-key add -
echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list
apt update
apt install -y google-chrome-stable

# 安装ChromeDriver
echo "🚗 安装ChromeDriver..."
CHROME_VERSION=$(google-chrome --version | awk '{print $3}' | awk -F'.' '{print $1}')
wget -O /tmp/chromedriver.zip "https://chromedriver.storage.googleapis.com/LATEST_RELEASE/chromedriver_linux64"
unzip /tmp/chromedriver.zip -d /usr/local/bin/
chmod +x /usr/local/bin/chromedriver
rm /tmp/chromedriver.zip

# 创建应用目录
echo "📁 创建应用目录..."
mkdir -p /opt/xiaohongshu-spider
cd /opt/xiaohongshu-spider

# 创建虚拟环境
echo "🐍 创建Python虚拟环境..."
python3 -m venv .venv
source .venv/bin/activate

# 安装Python依赖
echo "📚 安装Python依赖..."
pip install flask gunicorn selenium webdriver-manager

# 创建systemd服务
echo "⚙️ 创建系统服务..."
cat > /etc/systemd/system/xiaohongshu-spider.service << EOF
[Unit]
Description=Xiaohongshu Spider Web App
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/xiaohongshu-spider
Environment=PATH=/opt/xiaohongshu-spider/.venv/bin
ExecStart=/opt/xiaohongshu-spider/.venv/bin/gunicorn --bind 0.0.0.0:8080 --workers 1 app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# 创建Nginx配置
echo "🌐 配置Nginx..."
cat > /etc/nginx/sites-available/xiaohongshu-spider << EOF
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# 启用Nginx配置
ln -sf /etc/nginx/sites-available/xiaohongshu-spider /etc/nginx/sites-enabled/
rm -f /etc/nginx/sites-enabled/default

# 测试Nginx配置
nginx -t

# 启动服务
echo "🚀 启动服务..."
systemctl daemon-reload
systemctl enable xiaohongshu-spider
systemctl start xiaohongshu-spider
systemctl restart nginx

# 检查服务状态
echo "📊 检查服务状态..."
systemctl status xiaohongshu-spider --no-pager -l
systemctl status nginx --no-pager -l

echo "✅ 部署完成！"
echo "🌐 访问地址: http://你的服务器IP"
echo "📝 查看日志: journalctl -u xiaohongshu-spider -f"
echo "🔄 重启服务: systemctl restart xiaohongshu-spider"
echo "⏹️ 停止服务: systemctl stop xiaohongshu-spider"
