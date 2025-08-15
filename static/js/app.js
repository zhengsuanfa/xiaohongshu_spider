// 小红书爬虫 Web 界面 JavaScript

// 全局变量存储爬虫控制器实例
let spiderController = null;

// 全局函数，供HTML中的onclick事件调用
function setNoteCount(count) {
    if (spiderController) {
        spiderController.setNoteCount(count);
    }
}

class SpiderController {
    constructor() {
        this.isRunning = false;
        this.statusInterval = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.startStatusPolling();
    }

    bindEvents() {
        // 开始爬取按钮
        document.getElementById('startBtn').addEventListener('click', () => {
            this.startSpider();
        });

        // 停止爬取按钮
        document.getElementById('stopBtn').addEventListener('click', () => {
            this.stopSpider();
        });

        // 下载结果按钮
        document.getElementById('downloadBtn').addEventListener('click', () => {
            this.downloadResults();
        });

        // 清除结果按钮
        document.getElementById('clearBtn').addEventListener('click', () => {
            this.clearResults();
        });

        // 回车键启动爬虫
        document.getElementById('keywordInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.startSpider();
            }
        });

        // 笔记数量输入验证
        document.getElementById('noteCountInput').addEventListener('input', (e) => {
            this.validateNoteCount();
        });
    }

    // 设置笔记数量的快速选择方法
    setNoteCount(count) {
        const input = document.getElementById('noteCountInput');
        input.value = count;
        
        // 添加视觉反馈
        input.classList.add('border-success');
        setTimeout(() => {
            input.classList.remove('border-success');
        }, 1000);
        
        // 验证输入
        this.validateNoteCount();
        
        // 显示成功提示
        this.showToast(`已设置爬取 ${count} 条笔记`, 'success');
    }

    // 验证笔记数量输入
    validateNoteCount() {
        const input = document.getElementById('noteCountInput');
        const value = parseInt(input.value);
        
        // 移除之前的样式
        input.classList.remove('border-danger', 'border-warning', 'border-success');
        
        if (value < 1) {
            input.value = 1;
            input.classList.add('border-danger');
            this.showToast('笔记数量不能少于1条，已自动调整为1', 'warning');
        } else if (value > 50) {
            input.value = 50;
            input.classList.add('border-danger');
            this.showToast('笔记数量不能超过50条，已自动调整为50', 'warning');
        } else if (value >= 1 && value <= 50) {
            input.classList.add('border-success');
            // 1秒后移除成功样式
            setTimeout(() => {
                input.classList.remove('border-success');
            }, 1000);
        }
    }

    async startSpider() {
        const keyword = document.getElementById('keywordInput').value.trim();
        const noteCount = parseInt(document.getElementById('noteCountInput').value) || 10;
        
        if (!keyword) {
            this.showToast('请输入搜索关键词', 'warning');
            return;
        }

        // 验证笔记数量
        if (noteCount < 1 || noteCount > 50) {
            this.showToast('笔记数量必须在1-50之间', 'warning');
            return;
        }

        try {
            this.showLoading(true);
            this.updateButtonStates(true);
            
            const response = await fetch('/api/start_spider', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ 
                    keyword: keyword,
                    note_count: noteCount
                })
            });

            const data = await response.json();
            
            if (data.success) {
                this.showToast(`爬虫已启动，将爬取 ${noteCount} 条笔记...`, 'success');
                this.isRunning = true;
            } else {
                this.showToast(data.message || '启动失败', 'error');
                this.updateButtonStates(false);
            }
        } catch (error) {
            console.error('启动爬虫失败:', error);
            this.showToast('启动失败，请检查网络连接', 'error');
            this.updateButtonStates(false);
        } finally {
            this.showLoading(false);
        }
    }

    async stopSpider() {
        try {
            const response = await fetch('/api/stop_spider');
            const data = await response.json();
            
            if (data.success) {
                this.showToast('爬虫已停止', 'info');
                this.isRunning = false;
                this.updateButtonStates(false);
            } else {
                this.showToast(data.message || '停止失败', 'warning');
            }
        } catch (error) {
            console.error('停止爬虫失败:', error);
            this.showToast('停止失败，请重试', 'error');
        }
    }

    async downloadResults() {
        try {
            window.location.href = '/api/download';
        } catch (error) {
            console.error('下载失败:', error);
            this.showToast('下载失败，请重试', 'error');
        }
    }

    async clearResults() {
        if (confirm('确定要清除所有爬取结果吗？此操作不可逆。')) {
            try {
                const response = await fetch('/api/clear_results', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                });
                const data = await response.json();
                if (data.success) {
                    this.showToast('结果已清除', 'info');
                    document.getElementById('resultsContainer').innerHTML = `
                        <div class="text-center text-muted py-5">
                            <i class="bi bi-inbox display-1"></i>
                            <p class="mt-3">暂无结果，请先运行爬虫</p>
                        </div>
                    `;
                    document.getElementById('resultCount').textContent = '0';
                    document.getElementById('resultCount').className = 'badge bg-secondary ms-2';
                    document.getElementById('downloadBtn').disabled = true;
                } else {
                    this.showToast(data.message || '清除失败', 'error');
                }
            } catch (error) {
                console.error('清除结果失败:', error);
                this.showToast('清除失败，请重试', 'error');
            }
        }
    }

    updateButtonStates(isRunning) {
        const startBtn = document.getElementById('startBtn');
        const stopBtn = document.getElementById('stopBtn');
        const keywordInput = document.getElementById('keywordInput');

        if (isRunning) {
            startBtn.disabled = true;
            stopBtn.disabled = false;
            keywordInput.disabled = true;
            startBtn.innerHTML = '<i class="bi bi-hourglass-split"></i> 运行中...';
        } else {
            startBtn.disabled = false;
            stopBtn.disabled = true;
            keywordInput.disabled = false;
            startBtn.innerHTML = '<i class="bi bi-play-fill"></i> 开始爬取';
        }
    }

    startStatusPolling() {
        this.statusInterval = setInterval(async () => {
            await this.updateStatus();
        }, 1000);
    }

    async updateStatus() {
        try {
            const response = await fetch('/api/status');
            const status = await response.json();
            
            this.updateStatusDisplay(status);
            
            // 如果爬虫完成，获取结果
            if (!status.is_running && this.isRunning) {
                this.isRunning = false;
                this.updateButtonStates(false);
                await this.updateResults();
            }
        } catch (error) {
            console.error('获取状态失败:', error);
        }
    }

    updateStatusDisplay(status) {
        // 更新状态文本
        document.getElementById('statusText').textContent = status.message;
        
        // 更新状态点
        const statusDot = document.getElementById('statusDot');
        statusDot.className = 'status-dot';
        
        if (status.is_running) {
            statusDot.classList.add('running');
        } else if (status.message.includes('失败') || status.message.includes('出错')) {
            statusDot.classList.add('error');
        }
        
        // 更新进度条
        const progressBar = document.getElementById('progressBar');
        progressBar.style.width = `${status.progress}%`;
        progressBar.textContent = `${status.progress}%`;
        
        // 更新状态提示
        const statusAlert = document.getElementById('statusAlert');
        statusAlert.className = `alert ${this.getAlertClass(status)}`;
        statusAlert.innerHTML = `<i class="bi ${this.getAlertIcon(status)}"></i> ${status.message}`;
        
        // 更新最后更新时间
        if (status.last_update) {
            document.getElementById('statusText').textContent = `${status.message} (${status.last_update})`;
        }
    }

    getAlertClass(status) {
        if (status.message.includes('失败') || status.message.includes('出错')) {
            return 'alert-danger';
        } else if (status.message.includes('成功')) {
            return 'alert-success';
        } else if (status.message.includes('等待') || status.message.includes('请')) {
            return 'alert-warning';
        } else {
            return 'alert-info';
        }
    }

    getAlertIcon(status) {
        if (status.message.includes('失败') || status.message.includes('出错')) {
            return 'bi-exclamation-triangle';
        } else if (status.message.includes('成功')) {
            return 'bi-check-circle';
        } else if (status.message.includes('等待') || status.message.includes('请')) {
            return 'bi-clock';
        } else {
            return 'bi-info-circle';
        }
    }

    async updateResults() {
        try {
            const response = await fetch('/api/results');
            const data = await response.json();
            
            this.displayResults(data.results);
            this.updateResultCount(data.count);
            
            // 启用下载按钮
            if (data.count > 0) {
                document.getElementById('downloadBtn').disabled = false;
            }
        } catch (error) {
            console.error('获取结果失败:', error);
        }
    }

    displayResults(results) {
        const container = document.getElementById('resultsContainer');
        
        if (!results || results.length === 0) {
            container.innerHTML = `
                <div class="text-center text-muted py-5">
                    <i class="bi bi-inbox display-1"></i>
                    <p class="mt-3">暂无结果，请先运行爬虫</p>
                </div>
            `;
            return;
        }

        const resultsHtml = results.map((result, index) => `
            <div class="result-item fade-in">
                <div class="result-title">
                    <span class="badge bg-secondary me-2">#${index + 1}</span>
                    ${this.escapeHtml(result.title)}
                </div>
                <a href="${result.link}" target="_blank" class="result-link">
                    <i class="bi bi-link-45deg"></i>${result.link}
                </a>
            </div>
        `).join('');

        container.innerHTML = resultsHtml;
    }

    updateResultCount(count) {
        const countBadge = document.getElementById('resultCount');
        const downloadBtn = document.getElementById('downloadBtn');
        const clearBtn = document.getElementById('clearBtn');
        
        countBadge.textContent = count;
        
        if (count > 0) {
            countBadge.className = 'badge bg-success ms-2';
            downloadBtn.disabled = false;
            clearBtn.disabled = false;
        } else {
            countBadge.className = 'badge bg-secondary ms-2';
            downloadBtn.disabled = true;
            clearBtn.disabled = true;
        }
    }

    showLoading(show) {
        const overlay = document.getElementById('loadingOverlay');
        overlay.style.display = show ? 'flex' : 'none';
    }

    showToast(message, type = 'info') {
        const toast = document.getElementById('toast');
        const toastBody = document.getElementById('toastBody');
        
        // 设置消息内容
        toastBody.textContent = message;
        
        // 设置Toast样式
        toast.className = `toast ${this.getToastClass(type)}`;
        
        // 显示Toast
        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();
    }

    getToastClass(type) {
        switch (type) {
            case 'success': return 'border-success';
            case 'warning': return 'border-warning';
            case 'error': return 'border-danger';
            default: return 'border-info';
        }
    }

    escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    destroy() {
        if (this.statusInterval) {
            clearInterval(this.statusInterval);
        }
    }

    // 加载已有的爬取结果
    async loadExistingResults() {
        try {
            const response = await fetch('/api/results');
            const data = await response.json();
            
            if (data.count > 0) {
                this.displayResults(data.results);
                this.updateResultCount(data.count);
                this.showToast(`发现已有 ${data.count} 条爬取结果`, 'info');
            }
        } catch (error) {
            console.log('没有找到已有结果或获取失败');
        }
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', () => {
    spiderController = new SpiderController();
    
    // 页面加载完成后自动获取已有结果
    setTimeout(() => {
        spiderController.loadExistingResults();
    }, 1000);
});

// 页面卸载时清理
window.addEventListener('beforeunload', () => {
    if (spiderController) {
        spiderController.destroy();
    }
});
