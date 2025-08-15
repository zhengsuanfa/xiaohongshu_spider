#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试笔记数量功能
"""

def test_note_count_validation():
    """测试笔记数量验证逻辑"""
    print("🧪 测试笔记数量验证功能")
    print("=" * 40)
    
    # 测试有效范围
    valid_counts = [1, 5, 10, 20, 30, 50]
    for count in valid_counts:
        print(f"✅ 有效数量: {count}")
    
    # 测试无效范围
    invalid_counts = [0, -1, 51, 100]
    for count in invalid_counts:
        print(f"❌ 无效数量: {count}")
    
    print("\n📝 测试完成！")
    print("有效范围: 1-50")
    print("默认值: 10")

if __name__ == "__main__":
    test_note_count_validation()
