'''
@coding=UTF-8
@time:2026-04
@ui:Generate Mock Data
'''

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

def generate_mock_data():
    print("=" * 60)
    print("正在生成虚拟学生数据...")
    print("=" * 60)
    
    count = data_manager.generate_mock_data(1000)
    
    print(f"\n[OK] 成功生成 {count} 条学生数据！")
    print("\n数据包含以下字段：")
    print("  - 学号 (ID)")
    print("  - 姓名 (Name)")
    print("  - 性别 (Sex)")
    print("  - 年龄 (Age)")
    print("  - 班级 (Class)")
    print("  - 数学成绩 (Math)")
    print("  - C语言成绩 (C)")
    print("  - Java成绩 (Java)")
    
    print("\n生成的班级包括：")
    classes = data_manager.get_all_classes()
    for cls in classes:
        print(f"  - {cls}")
    
    print("\n=" * 60)
    print("同时已创建默认用户账号：")
    print("=" * 60)
    
    users = data_manager.get_all_users()
    for _, user in users.iterrows():
        print(f"\n  用户名: {user['Username']}")
        print(f"  密码: {user['Password']}")
        print(f"  角色: {user['Role']}")
        print(f"  姓名: {user['Name']}")
        if user.get('ManagedClasses'):
            print(f"  管理班级: {user['ManagedClasses']}")
    
    print("\n" + "=" * 60)
    print("数据生成完成！")
    print("=" * 60)

if __name__ == '__main__':
    generate_mock_data()
