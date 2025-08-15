#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
小红书网页版搜索页爬虫
使用 Selenium + ChromeDriver 自动化访问网页，抓取搜索结果
"""

import json
import time
import random
import logging
from typing import List, Dict, Optional
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager


class XiaohongshuSpider:
    """小红书搜索页爬虫类"""
    
    def __init__(self, cookies_file: str = "cookies.json"):
        """
        初始化爬虫
        
        Args:
            cookies_file: cookies文件路径
        """
        self.cookies_file = cookies_file
        self.driver = None
        self.logger = self._setup_logging()
        
    def _setup_logging(self) -> logging.Logger:
        """设置日志"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('spider.log', encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)
    
    def _setup_chrome_options(self) -> Options:
        """设置Chrome浏览器选项"""
        options = Options()
        
        # 反爬虫设置
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--disable-extensions')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        
        # 设置User-Agent
        user_agents = [
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36'
        ]
        options.add_argument(f'--user-agent={random.choice(user_agents)}')
        
        # 隐藏自动化特征
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        return options
    
    def _load_cookies(self) -> List[Dict]:
        """从本地文件加载cookies"""
        try:
            with open(self.cookies_file, 'r', encoding='utf-8') as f:
                cookies = json.load(f)
            self.logger.info(f"成功加载 {len(cookies)} 个cookies")
            return cookies
        except FileNotFoundError:
            self.logger.error(f"cookies文件 {self.cookies_file} 不存在")
            return []
        except json.JSONDecodeError:
            self.logger.error("cookies文件格式错误")
            return []
    
    def _add_cookies_to_driver(self, cookies: List[Dict]):
        """将cookies添加到浏览器驱动"""
        try:
            for cookie in cookies:
                # 确保cookie格式正确
                if 'name' in cookie and 'value' in cookie:
                    self.driver.add_cookie(cookie)
            self.logger.info("cookies添加成功")
        except Exception as e:
            self.logger.error(f"添加cookies失败: {e}")
    
    def _random_delay(self, min_seconds: float = 2.0, max_seconds: float = 5.0):
        """随机延时等待"""
        delay = random.uniform(min_seconds, max_seconds)
        self.logger.info(f"等待 {delay:.2f} 秒...")
        time.sleep(delay)
    
    def start_browser(self):
        """启动浏览器"""
        try:
            options = self._setup_chrome_options()
            
            # 尝试多种方式启动ChromeDriver
            driver = None
            
            # 方法1: 尝试使用系统ChromeDriver
            try:
                self.logger.info("尝试使用系统ChromeDriver...")
                driver = webdriver.Chrome(options=options)
                self.logger.info("使用系统ChromeDriver成功")
            except Exception as e1:
                self.logger.info(f"系统ChromeDriver失败: {e1}")
                
                # 方法2: 使用ChromeDriverManager
                try:
                    self.logger.info("尝试使用ChromeDriverManager...")
                    service = Service(ChromeDriverManager().install())
                    driver = webdriver.Chrome(service=service, options=options)
                    self.logger.info("使用ChromeDriverManager成功")
                except Exception as e2:
                    self.logger.error(f"ChromeDriverManager也失败: {e2}")
                    raise e2
            
            if driver:
                self.driver = driver
                # 隐藏自动化特征
                self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
                self.logger.info("浏览器启动成功")
                return True
            else:
                raise Exception("无法启动Chrome浏览器")
                
        except Exception as e:
            self.logger.error(f"浏览器启动失败: {e}")
            return False
    
    def manual_login(self) -> bool:
        """手动登录"""
        try:
            # 访问小红书主页
            self.driver.get("https://www.xiaohongshu.com")
            self.logger.info("已打开小红书主页，请在浏览器中手动登录...")
            
            # 等待用户手动登录
            input("请在浏览器中完成登录，然后按回车键继续...")
            
            # 检查是否登录成功
            try:
                # 等待页面加载完成
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                self.logger.info("登录检查完成，继续执行...")
                return True
            except TimeoutException:
                self.logger.warning("页面加载超时，但继续执行...")
                return True
                
        except Exception as e:
            self.logger.error(f"手动登录过程出错: {e}")
            return False
    
    def search_notes(self, keyword: str, note_count: int = 10) -> List[Dict]:
        """
        搜索笔记
        
        Args:
            keyword: 搜索关键词
            note_count: 要爬取的笔记数量，默认10条
            
        Returns:
            笔记列表
        """
        try:
            # 构建搜索URL
            search_url = f"https://www.xiaohongshu.com/search_result?keyword={keyword}"
            self.logger.info(f"开始搜索: {search_url}")
            
            # 访问搜索页面
            self.driver.get(search_url)
            self._random_delay(3, 6)
            
            # 等待搜索结果加载 - 尝试多种选择器
            self.logger.info("等待搜索结果加载...")
            # 尝试多种可能的选择器
            selectors_to_try = [
                "[data-id]",
                ".note-item",
                ".search-item", 
                ".content-item",
                ".note-card",
                ".search-card",
                ".content-card",
                # 通用选择器
                "[class*='note']",
                "[class*='search']",
                "[class*='content']",
                "[class*='card']",
                "article",
                ".item",
                # 更具体的选择器
                ".note-list .note-item",
                ".search-list .search-item",
                ".content-list .content-item",
                # 基于data属性的选择器
                "[data-type='note']",
                "[data-type='search']",
                "[data-type='content']",
            ]
            
            element_found = False
            for selector in selectors_to_try:
                try:
                    self.logger.info(f"尝试选择器: {selector}")
                    WebDriverWait(self.driver, 10).until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                    self.logger.info(f"找到元素，使用选择器: {selector}")
                    element_found = True
                    break
                except TimeoutException:
                    self.logger.info(f"选择器 {selector} 超时，尝试下一个")
                    continue
            
            if not element_found:
                # 如果所有选择器都失败，尝试等待页面基本加载
                self.logger.info("所有选择器都失败，等待页面基本加载...")
                WebDriverWait(self.driver, 20).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                self.logger.info("页面基本加载完成")
            
            # 再等待一下确保内容完全加载
            self._random_delay(3, 6)
            
            # 抓取搜索结果
            notes = self._extract_notes(note_count)
            self.logger.info(f"成功抓取 {len(notes)} 条笔记")
            
            # 如果没有抓取到笔记，保存页面截图以便调试
            if not notes:
                self.logger.info("未抓取到笔记，保存页面截图...")
                try:
                    self.driver.save_screenshot("debug_page.png")
                    self.logger.info("页面截图已保存为 debug_page.png")
                except Exception as e:
                    self.logger.error(f"保存截图失败: {e}")
            
            return notes
            
        except TimeoutException:
            self.logger.error("搜索结果加载超时")
            return []
        except Exception as e:
            self.logger.error(f"搜索失败: {e}")
            return []
    
    def _extract_notes(self, note_count: int) -> List[Dict]:
        """提取笔记信息"""
        notes = []
        
        try:
            # 尝试多种选择器来查找笔记元素 - 基于小红书页面结构优化
            selectors_to_try = [
                # 小红书特有的选择器
                "[data-id]",  # 笔记的唯一标识
                ".note-item",  # 笔记项
                ".search-item",  # 搜索项
                ".content-item",  # 内容项
                ".note-card",  # 笔记卡片
                ".search-card",  # 搜索卡片
                ".content-card",  # 内容卡片
                # 通用选择器
                "[class*='note']",  # 包含note的类名
                "[class*='search']",  # 包含search的类名
                "[class*='content']",  # 包含content的类名
                "[class*='card']",  # 包含card的类名
                "article",  # 文章标签
                ".item",  # 通用项
                # 更具体的选择器
                ".note-list .note-item",  # 笔记列表中的笔记项
                ".search-list .search-item",  # 搜索列表中的搜索项
                ".content-list .content-item",  # 内容列表中的内容项
                # 基于data属性的选择器
                "[data-type='note']",  # 笔记类型
                "[data-type='search']",  # 搜索类型
                "[data-type='content']",  # 内容类型
            ]
            
            note_elements = []
            used_selector = ""
            
            for selector in selectors_to_try:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    if elements:
                        note_elements = elements
                        used_selector = selector
                        self.logger.info(f"使用选择器 '{selector}' 找到 {len(elements)} 个元素")
                        break
                except Exception as e:
                    self.logger.info(f"选择器 '{selector}' 失败: {e}")
                    continue
            
            if not note_elements:
                self.logger.warning("未找到任何笔记元素")
                return notes
            
            # 限制为指定数量的笔记
            note_elements = note_elements[:note_count]
            self.logger.info(f"准备提取前 {len(note_elements)} 条笔记")
            
            for i, element in enumerate(note_elements, 1):
                try:
                    # 记录元素的基本信息
                    element_text = element.text[:100] if element.text else "无文本"
                    element_tag = element.tag_name
                    element_class = element.get_attribute("class") or "无class"
                    
                    self.logger.info(f"第{i}条元素: tag={element_tag}, class={element_class}, text={element_text}")
                    
                    # 提取标题
                    title = self._extract_title(element)
                    
                    # 提取链接
                    link = self._extract_link(element)
                    
                    if title and link and title != "无标题" and link != "无链接":
                        note = {
                            "title": title.strip(),
                            "link": link.strip()
                        }
                        notes.append(note)
                        self.logger.info(f"✓ 第{i}条: {title[:50]}...")
                    else:
                        self.logger.info(f"✗ 第{i}条: 标题='{title}', 链接='{link}'")
                    
                except Exception as e:
                    self.logger.warning(f"提取第{i}条笔记失败: {e}")
                    continue
            
        except Exception as e:
            self.logger.error(f"提取笔记信息失败: {e}")
        
        return notes
    
    def _extract_title(self, element) -> str:
        """提取笔记标题"""
        try:
            # 尝试多种可能的选择器 - 基于小红书页面结构优化
            selectors = [
                # 小红书特有的标题选择器
                ".title",  # 标题类
                ".note-title",  # 笔记标题
                ".search-title",  # 搜索标题
                ".content-title",  # 内容标题
                ".card-title",  # 卡片标题
                ".item-title",  # 项标题
                # 通用标题选择器
                "h1", "h2", "h3", "h4", "h5", "h6",  # 标题标签
                "[class*='title']",  # 包含title的类名
                "[class*='name']",  # 包含name的类名
                "[class*='text']",  # 包含text的类名
                # 更具体的选择器
                ".note-content .title",  # 笔记内容中的标题
                ".search-content .title",  # 搜索内容中的标题
                ".content-text .title",  # 内容文本中的标题
                # 基于属性的选择器
                "[data-title]",  # data-title属性
                "[title]",  # title属性
                # 文本内容选择器
                ".content",  # 内容
                ".note-content",  # 笔记内容
                ".search-content",  # 搜索内容
                ".text",  # 文本
                ".description",  # 描述
            ]
            
            for selector in selectors:
                try:
                    title_elem = element.find_element(By.CSS_SELECTOR, selector)
                    if title_elem.text.strip():
                        return title_elem.text
                except NoSuchElementException:
                    continue
            
            # 如果都找不到，尝试获取元素的文本内容
            return element.text[:100] if element.text else "无标题"
            
        except Exception:
            return "无标题"
    
    def _extract_link(self, element) -> str:
        """提取笔记链接"""
        try:
            # 尝试多种方式获取链接
            # 方法1: 直接查找a标签
            try:
                link_elem = element.find_element(By.CSS_SELECTOR, "a")
                href = link_elem.get_attribute("href")
                if href and href.startswith("http"):
                    return href
            except NoSuchElementException:
                pass
            
            # 方法2: 查找包含链接的元素
            link_selectors = [
                "a",  # 链接标签
                "[href]",  # 有href属性的元素
                ".link",  # 链接类
                ".note-link",  # 笔记链接
                ".search-link",  # 搜索链接
                ".content-link",  # 内容链接
                ".card-link",  # 卡片链接
                ".item-link",  # 项链接
            ]
            
            for selector in link_selectors:
                try:
                    link_elem = element.find_element(By.CSS_SELECTOR, selector)
                    href = link_elem.get_attribute("href")
                    if href and href.startswith("http"):
                        return href
                except NoSuchElementException:
                    continue
            
            # 方法3: 基于data-id构造链接
            data_id = element.get_attribute("data-id")
            if data_id:
                # 尝试多种可能的链接格式
                possible_urls = [
                    f"https://www.xiaohongshu.com/explore/{data_id}",
                    f"https://www.xiaohongshu.com/discovery/item/{data_id}",
                    f"https://www.xiaohongshu.com/note/{data_id}",
                    f"https://www.xiaohongshu.com/search_result?keyword={data_id}",
                ]
                return possible_urls[0]  # 返回第一个可能的链接
            
            # 方法4: 查找父级链接
            try:
                parent = element.find_element(By.XPATH, "./..")
                if parent:
                    link_elem = parent.find_element(By.CSS_SELECTOR, "a")
                    href = link_elem.get_attribute("href")
                    if href and href.startswith("http"):
                        return href
            except:
                pass
            
            return "无链接"
            
        except Exception:
            return "无链接"
    
    def save_results(self, notes: List[Dict], output_file: str = "result.json"):
        """保存结果到文件"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(notes, f, ensure_ascii=False, indent=2)
            self.logger.info(f"结果已保存到 {output_file}")
            return True
        except Exception as e:
            self.logger.error(f"保存结果失败: {e}")
            return False
    
    def close_browser(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()
            self.logger.info("浏览器已关闭")
    
    def run(self, keyword: str, note_count: int = 10) -> bool:
        """
        运行爬虫
        
        Args:
            keyword: 搜索关键词
            note_count: 要爬取的笔记数量，默认10条
            
        Returns:
            是否成功
        """
        try:
            # 启动浏览器
            if not self.start_browser():
                return False
            
            # 手动登录
            if not self.manual_login():
                self.logger.warning("手动登录过程有问题，继续尝试搜索...")
            
            # 搜索笔记
            notes = self.search_notes(keyword, note_count)
            
            if notes:
                # 保存结果
                self.save_results(notes)
                return True
            else:
                self.logger.warning("未找到搜索结果")
                return False
                
        except Exception as e:
            self.logger.error(f"爬虫运行失败: {e}")
            return False
        finally:
            # 关闭浏览器
            self.close_browser()


def main():
    """主函数"""
    import sys
    
    if len(sys.argv) < 2:
        print("使用方法: python xiaohongshu_spider.py '搜索关键词' [笔记数量]")
        print("示例: python xiaohongshu_spider.py '美食' 20")
        print("注意: 笔记数量可选，默认为10条，范围1-50")
        sys.exit(1)
    
    keyword = sys.argv[1]
    note_count = 10  # 默认10条
    
    # 如果提供了笔记数量参数
    if len(sys.argv) >= 3:
        try:
            note_count = int(sys.argv[2])
            if note_count < 1 or note_count > 50:
                print("错误: 笔记数量必须在1-50之间")
                sys.exit(1)
        except ValueError:
            print("错误: 笔记数量必须是数字")
            sys.exit(1)
    
    # 创建爬虫实例
    spider = XiaohongshuSpider()
    
    try:
        # 运行爬虫
        success = spider.run(keyword, note_count)
        
        if success:
            print(f"搜索 '{keyword}' 完成，成功爬取 {note_count} 条笔记，结果已保存到 result.json")
        else:
            print(f"搜索 '{keyword}' 失败，请查看日志文件")
            sys.exit(1)
            
    except KeyboardInterrupt:
        print("\n用户中断操作")
        spider.close_browser()
        sys.exit(0)
    except Exception as e:
        print(f"程序异常: {e}")
        spider.close_browser()
        sys.exit(1)


if __name__ == "__main__":
    main()
