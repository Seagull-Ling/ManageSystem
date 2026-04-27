'''
@coding=UTF-8
@time:2026-04
@ui:Test Imports
'''

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

print("=" * 60)
print("测试模块导入...")
print("=" * 60)

try:
    from data_manager import data_manager
    print("[OK] data_manager 导入成功")
    
    classes = data_manager.get_all_classes()
    print(f"   - 班级数量: {len(classes)}")
    print(f"   - 班级列表: {classes}")
    
    df = data_manager.get_all_students()
    print(f"   - 学生总数: {len(df)}")
    
    if not df.empty:
        print(f"   - 示例学生: {df.iloc[0]['ID']} - {df.iloc[0]['Name']}")
        print(f"   - 总分: {df.iloc[0]['总分']:.1f}, 平均分: {df.iloc[0]['平均分']:.1f}")
        print(f"   - 年级排名: {df.iloc[0]['年级排名']}")
    
    stats = data_manager.get_class_statistics()
    if stats:
        print(f"   - 总体统计: 学生人数 = {stats.get('学生人数', 0)}")
        
except Exception as e:
    print(f"[ERROR] data_manager: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("测试完成！")
print("=" * 60)
