'''
@coding=UTF-8
@auther:Student Management System
@time:2026-04
@ui:Mock Data Generator
'''

import random
import pandas as pd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))

from utils.data_manager import load_data, save_data, COLUMNS

FAMILY_NAMES = ['张', '王', '李', '赵', '刘', '陈', '杨', '黄', '周', '吴',
               '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗',
               '梁', '宋', '郑', '谢', '韩', '唐', '冯', '于', '董', '萧',
               '程', '曹', '袁', '邓', '许', '傅', '沈', '曾', '彭', '吕',
               '苏', '卢', '蒋', '蔡', '贾', '丁', '魏', '薛', '叶', '阎',
               '余', '潘', '杜', '戴', '夏', '钟', '汪', '田', '任', '姜',
               '范', '方', '石', '姚', '谭', '廖', '邹', '熊', '金', '陆',
               '郝', '孔', '白', '崔', '康', '毛', '邱', '秦', '江', '史']

GIVEN_NAMES = ['伟', '芳', '娜', '秀英', '敏', '静', '丽', '强', '磊', '军',
              '洋', '勇', '艳', '杰', '娟', '涛', '明', '超', '秀兰', '霞',
              '平', '刚', '桂英', '文', '华', '玲', '辉', '鑫', '斌', '波',
              '宇', '浩', '凯', '健', '俊', '帅', '晨', '博', '婷', '雪',
              '倩', '琳', '欣', '颖', '佳', '悦', '璐', '瑶', '怡', '睿',
              '航', '致远', '浩然', '梓轩', '子涵', '雨萱', '欣怡', '梓涵',
              '思琪', '雨桐', '佳怡', '梦瑶', '诗涵', '语桐', '欣妍', '雨萱',
              '晨曦', '雨晨', '子轩', '浩宇', '浩然', '子豪', '梓轩', '宇轩']

def generate_chinese_name():
    family_name = random.choice(FAMILY_NAMES)
    given_name = random.choice(GIVEN_NAMES)
    if random.random() > 0.5:
        given_name += random.choice(GIVEN_NAMES)
    return family_name + given_name

def generate_score(avg_score=None):
    if avg_score is None:
        avg_score = random.randint(50, 95)
    score = avg_score + random.randint(-15, 15)
    return max(0, min(100, score))

def generate_mock_data(total_count=1000):
    df = load_data()
    current_count = len(df)
    
    print(f"当前数据量: {current_count} 条")
    print(f"目标数据量: {total_count} 条")
    
    if current_count >= total_count:
        print(f"已有 {current_count} 条数据，无需补充。")
        return df
    
    need_to_add = total_count - current_count
    print(f"需要补充 {need_to_add} 条虚拟数据...")
    
    start_id = 20011
    if current_count > 0:
        start_id = int(df['学号'].max()) + 1
    
    new_data = []
    
    for i in range(need_to_add):
        student_id = start_id + i
        name = generate_chinese_name()
        sex = random.choice(['男', '女'])
        age = random.randint(17, 22)
        
        avg_score = random.randint(45, 95)
        math_score = generate_score(avg_score)
        c_score = generate_score(avg_score)
        python_score = generate_score(avg_score)
        
        student_data = {
            '学号': student_id,
            '姓名': name,
            '性别': sex,
            '年龄': age,
            '高数': math_score,
            'C': c_score,
            'Python': python_score
        }
        
        new_data.append(student_data)
        
        if (i + 1) % 100 == 0:
            print(f"已生成 {i + 1}/{need_to_add} 条数据...")
    
    new_df = pd.DataFrame(new_data, columns=COLUMNS)
    combined_df = pd.concat([df, new_df], ignore_index=True)
    save_data(combined_df)
    
    print(f"\n成功添加 {need_to_add} 条虚拟数据！")
    print(f"总数据量: {len(combined_df)} 条")
    
    return combined_df

if __name__ == "__main__":
    random.seed(42)
    generate_mock_data(1000)
