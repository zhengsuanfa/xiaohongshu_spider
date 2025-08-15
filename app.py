#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书爬虫Web界面
"""

from flask import Flask, render_template, request, jsonify, send_file
import os
import json
import threading
import time
from datetime import datetime
import logging
from xiaohongshu_spider import XiaohongshuSpider

app = Flask(__name__)

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局变量存储爬虫状态和结果
spider_status = {
    "is_running": False,
    "current_task": None,
    "progress": 0,
    "message": "就绪",
    "last_update": None
}

spider_results = []
spider_thread = None

# 结果文件路径
RESULTS_FILE = "web_results.json"

def load_existing_results():
    """加载已有的爬取结果"""
    global spider_results
    try:
        if os.path.exists(RESULTS_FILE):
            with open(RESULTS_FILE, 'r', encoding='utf-8') as f:
                spider_results = json.load(f)
                logger.info(f"加载已有结果: {len(spider_results)} 条笔记")
        else:
            spider_results = []
            logger.info("没有找到已有结果文件")
    except Exception as e:
        logger.error(f"加载已有结果失败: {e}")
        spider_results = []

def save_results_to_file(results):
    """保存结果到文件"""
    try:
        with open(RESULTS_FILE, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        logger.info(f"结果已保存到文件: {RESULTS_FILE}")
    except Exception as e:
        logger.error(f"保存结果到文件失败: {e}")

# 应用启动时加载已有结果
load_existing_results()

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/api/start_spider', methods=['POST'])
def start_spider():
    """启动爬虫"""
    global spider_status, spider_thread, spider_results
    
    if spider_status["is_running"]:
        return jsonify({"success": False, "message": "爬虫正在运行中"})
    
    data = request.get_json()
    keyword = data.get('keyword', '').strip()
    note_count = data.get('note_count', 10)  # 默认10条
    
    if not keyword:
        return jsonify({"success": False, "message": "请输入搜索关键词"})
    
    # 验证笔记数量
    try:
        note_count = int(note_count)
        if note_count < 1 or note_count > 50:
            return jsonify({"success": False, "message": "笔记数量必须在1-50之间"})
    except (ValueError, TypeError):
        note_count = 10
    
    # 重置状态
    spider_status.update({
        "is_running": True,
        "current_task": f"搜索关键词: {keyword} (爬取 {note_count} 条笔记)",
        "progress": 0,
        "message": "正在启动浏览器...",
        "last_update": datetime.now().strftime("%H:%M:%S")
    })
    spider_results = []
    
    # 在新线程中运行爬虫
    spider_thread = threading.Thread(target=run_spider, args=(keyword, note_count))
    spider_thread.daemon = True
    spider_thread.start()
    
    return jsonify({"success": True, "message": f"爬虫已启动，将爬取 {note_count} 条笔记"})

@app.route('/api/status')
def get_status():
    """获取爬虫状态"""
    return jsonify(spider_status)

@app.route('/api/results')
def get_results():
    """获取爬虫结果"""
    return jsonify({
        "results": spider_results,
        "count": len(spider_results)
    })

@app.route('/api/download')
def download_results():
    """下载结果文件"""
    global spider_results
    
    # 如果内存中没有结果，尝试从文件加载
    if not spider_results:
        load_existing_results()
    
    if not spider_results:
        return jsonify({"success": False, "message": "没有可下载的结果"})
    
    try:
        # 保存结果到文件（确保最新）
        save_results_to_file(spider_results)
        
        return send_file(RESULTS_FILE, 
                        as_attachment=True, 
                        download_name=f'xiaohongshu_results_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json')
    except Exception as e:
        return jsonify({"success": False, "message": f"下载失败: {str(e)}"})

@app.route('/api/clear_results')
def clear_results():
    """清除爬取结果"""
    global spider_results, spider_status
    
    try:
        # 清除内存中的结果
        spider_results = []
        
        # 删除结果文件
        if os.path.exists(RESULTS_FILE):
            os.remove(RESULTS_FILE)
            logger.info("结果文件已删除")
        
        # 重置状态
        spider_status.update({
            "is_running": False,
            "current_task": None,
            "progress": 0,
            "message": "结果已清除",
            "last_update": datetime.now().strftime("%H:%M:%S")
        })
        
        return jsonify({"success": True, "message": "结果已清除"})
    except Exception as e:
        return jsonify({"success": False, "message": f"清除失败: {str(e)}"})

def run_spider(keyword, note_count):
    """在新线程中运行爬虫"""
    global spider_status, spider_results
    
    try:
        # 创建爬虫实例
        spider = XiaohongshuSpider()
        
        # 更新状态
        spider_status.update({
            "progress": 10,
            "message": "浏览器启动中...",
            "last_update": datetime.now().strftime("%H:%M:%S")
        })
        
        # 启动浏览器
        if not spider.start_browser():
            spider_status.update({
                "is_running": False,
                "message": "浏览器启动失败",
                "last_update": datetime.now().strftime("%H:%M:%S")
            })
            return
        
        spider_status.update({
            "progress": 20,
            "message": "请在浏览器中手动登录，然后点击继续...",
            "last_update": datetime.now().strftime("%H:%M:%S")
        })
        
        # 等待用户登录
        # 注意：这里我们需要修改爬虫来支持Web界面的交互
        # 暂时跳过登录步骤，直接进行搜索
        
        spider_status.update({
            "progress": 40,
            "message": f"正在搜索笔记 (目标: {note_count} 条)...",
            "last_update": datetime.now().strftime("%H:%M:%S")
        })
        
        # 搜索笔记
        notes = spider.search_notes(keyword, note_count)
        
        if notes:
            spider_results = notes
            # 保存结果到文件
            save_results_to_file(notes)
            spider_status.update({
                "progress": 100,
                "message": f"成功抓取 {len(notes)} 条笔记",
                "last_update": datetime.now().strftime("%H:%M:%S")
            })
        else:
            spider_status.update({
                "progress": 100,
                "message": "未找到搜索结果",
                "last_update": datetime.now().strftime("%H:%M:%S")
            })
        
        # 关闭浏览器
        spider.close_browser()
        
    except Exception as e:
        logger.error(f"爬虫运行出错: {e}")
        spider_status.update({
            "is_running": False,
            "message": f"爬虫运行出错: {str(e)}",
            "last_update": datetime.now().strftime("%H:%M:%S")
        })
    finally:
        spider_status["is_running"] = False

@app.route('/api/stop_spider')
def stop_spider():
    """停止爬虫"""
    global spider_status
    
    if spider_status["is_running"]:
        spider_status.update({
            "is_running": False,
            "message": "爬虫已停止",
            "last_update": datetime.now().strftime("%H:%M:%S")
        })
        return jsonify({"success": True, "message": "爬虫已停止"})
    
    return jsonify({"success": False, "message": "爬虫未在运行"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
