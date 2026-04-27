'''
@coding=UTF-8
@time:2026-04
@ui:Data Manager
'''

import os
import pandas as pd
import numpy as np
from datetime import datetime

STUDENTS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'lib', 'Students.xlsx')
USERS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'lib', 'Users.xlsx')

class DataManager:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self.current_user = None
        self.current_role = None
        self._ensure_files_exist()
    
    def _ensure_files_exist(self):
        if not os.path.exists(STUDENTS_FILE):
            self._create_empty_students_file()
        if not os.path.exists(USERS_FILE):
            self._create_default_users_file()
    
    def _create_empty_students_file(self):
        df = pd.DataFrame(columns=[
            'ID', 'Name', 'Sex', 'Age', 'Class', 
            'Math', 'C', 'Java'
        ])
        df.to_excel(STUDENTS_FILE, index=False)
    
    def _create_default_users_file(self):
        users_data = [
            {'Username': 'admin', 'Password': 'admin123', 'Role': '管理员', 'Name': '系统管理员', 'ManagedClasses': ''},
            {'Username': 'root', 'Password': 'root', 'Role': '管理员', 'Name': 'Root用户', 'ManagedClasses': ''},
            {'Username': 'teacher1', 'Password': '123456', 'Role': '老师', 'Name': '张老师', 'ManagedClasses': '计算机1班,计算机2班'},
            {'Username': 'teacher2', 'Password': '123456', 'Role': '老师', 'Name': '李老师', 'ManagedClasses': '计算机3班,计算机4班'},
        ]
        df = pd.DataFrame(users_data)
        df.to_excel(USERS_FILE, index=False)
    
    def verify_user(self, username, password):
        if not os.path.exists(USERS_FILE):
            return None
        
        df = pd.read_excel(USERS_FILE)
        user = df[(df['Username'] == username) & (df['Password'] == password)]
        
        if len(user) > 0:
            user_data = user.iloc[0].to_dict()
            self.current_user = user_data
            self.current_role = user_data['Role']
            return user_data
        return None
    
    def get_managed_classes(self):
        if self.current_role == '管理员':
            return self.get_all_classes()
        elif self.current_role == '老师':
            classes_str = self.current_user.get('ManagedClasses', '')
            if pd.isna(classes_str) or classes_str == '':
                return []
            return [c.strip() for c in str(classes_str).split(',')]
        return []
    
    def get_all_students(self, class_filter=None):
        if not os.path.exists(STUDENTS_FILE):
            return pd.DataFrame()
        
        df = pd.read_excel(STUDENTS_FILE)
        
        if df.empty:
            return df
        
        if class_filter and class_filter != '全部':
            df = df[df['Class'] == class_filter]
        
        df = self._calculate_derived_columns(df)
        return df
    
    def _calculate_derived_columns(self, df):
        if df.empty:
            return df
        
        score_cols = ['Math', 'C', 'Java']
        for col in score_cols:
            if col not in df.columns:
                df[col] = 0
        
        df['总分'] = df[score_cols].sum(axis=1).round(1)
        df['平均分'] = df[score_cols].mean(axis=1).round(1)
        
        if not df.empty:
            df['年级排名'] = df['总分'].rank(ascending=False, method='min').astype(int)
        
        return df
    
    def get_student_by_id(self, student_id):
        df = self.get_all_students()
        if df.empty:
            return None
        
        student = df[df['ID'] == int(student_id)]
        if len(student) > 0:
            return student.iloc[0].to_dict()
        return None
    
    def add_student(self, student_data):
        df = self.get_all_students()
        new_row = pd.DataFrame([student_data])
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_excel(STUDENTS_FILE, index=False)
        return True
    
    def update_student(self, student_id, update_data):
        df = pd.read_excel(STUDENTS_FILE)
        if df.empty:
            return False
        
        idx = df[df['ID'] == int(student_id)].index
        if len(idx) == 0:
            return False
        
        for key, value in update_data.items():
            if key in df.columns:
                df.loc[idx[0], key] = value
        
        df.to_excel(STUDENTS_FILE, index=False)
        return True
    
    def delete_student(self, student_id):
        df = pd.read_excel(STUDENTS_FILE)
        if df.empty:
            return False
        
        df = df[df['ID'] != int(student_id)]
        df.to_excel(STUDENTS_FILE, index=False)
        return True
    
    def get_all_classes(self):
        df = self.get_all_students()
        if df.empty or 'Class' not in df.columns:
            return []
        return sorted(df['Class'].dropna().unique().tolist())
    
    def get_class_statistics(self, class_name=None):
        df = self.get_all_students(class_name)
        if df.empty:
            return None
        
        score_cols = ['Math', 'C', 'Java', '总分', '平均分']
        stats = {}
        
        for col in score_cols:
            if col in df.columns:
                stats[col] = {
                    '平均分': round(df[col].mean(), 1),
                    '最高分': round(df[col].max(), 1),
                    '最低分': round(df[col].min(), 1),
                    '标准差': round(df[col].std(), 1),
                    '及格率': round((df[col] >= 60).sum() / len(df) * 100, 1),
                    '优秀率': round((df[col] >= 90).sum() / len(df) * 100, 1),
                }
        
        stats['学生人数'] = len(df)
        return stats
    
    def get_all_classes_statistics(self):
        all_classes = self.get_all_classes()
        result = {}
        
        for cls in all_classes:
            stats = self.get_class_statistics(cls)
            if stats:
                result[cls] = stats
        
        return result
    
    def add_user(self, username, password, role, name='', managed_classes=''):
        if not os.path.exists(USERS_FILE):
            self._create_default_users_file()
        
        df = pd.read_excel(USERS_FILE)
        
        if len(df[df['Username'] == username]) > 0:
            return False
        
        new_user = {
            'Username': username,
            'Password': password,
            'Role': role,
            'Name': name,
            'ManagedClasses': managed_classes
        }
        
        df = pd.concat([df, pd.DataFrame([new_user])], ignore_index=True)
        df.to_excel(USERS_FILE, index=False)
        
        if role == '学生':
            self._create_student_from_user(username, name)
        
        return True
    
    def _create_student_from_user(self, username, name):
        student_data = {
            'ID': int(username),
            'Name': name if name else '未知',
            'Sex': '男',
            'Age': 20,
            'Class': '未分配',
            'Math': 0,
            'C': 0,
            'Java': 0
        }
        self.add_student(student_data)
    
    def get_all_users(self):
        if not os.path.exists(USERS_FILE):
            return pd.DataFrame()
        return pd.read_excel(USERS_FILE)
    
    def update_user(self, username, update_data):
        if not os.path.exists(USERS_FILE):
            return False
        
        df = pd.read_excel(USERS_FILE)
        idx = df[df['Username'] == username].index
        
        if len(idx) == 0:
            return False
        
        for key, value in update_data.items():
            if key in df.columns:
                df.loc[idx[0], key] = value
        
        df.to_excel(USERS_FILE, index=False)
        return True
    
    def delete_user(self, username):
        if not os.path.exists(USERS_FILE):
            return False
        
        df = pd.read_excel(USERS_FILE)
        df = df[df['Username'] != username]
        df.to_excel(USERS_FILE, index=False)
        return True
    
    def generate_mock_data(self, count=1000):
        first_names_male = ['伟', '强', '磊', '洋', '勇', '军', '杰', '涛', '超', '明',
                            '刚', '平', '辉', '鹏', '华', '飞', '鑫', '波', '斌', '宇']
        first_names_female = ['芳', '敏', '静', '丽', '艳', '娟', '霞', '秀', '桂', '英',
                              '玲', '芬', '娜', '翠', '雅', '珠', '莉', '倩', '婷', '雪']
        last_names = ['王', '李', '张', '刘', '陈', '杨', '赵', '黄', '周', '吴',
                     '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗']
        
        classes = ['计算机1班', '计算机2班', '计算机3班', '计算机4班',
                  '软件工程1班', '软件工程2班',
                  '人工智能1班', '人工智能2班']
        
        students = []
        base_id = 2024001
        
        for i in range(count):
            sex = '男' if np.random.random() > 0.45 else '女'
            
            if sex == '男':
                first_name = np.random.choice(first_names_male)
            else:
                first_name = np.random.choice(first_names_female)
            
            last_name = np.random.choice(last_names)
            name = last_name + first_name
            
            student_class = np.random.choice(classes)
            age = np.random.randint(18, 23)
            
            math_score = int(np.clip(np.random.normal(72, 12), 0, 100))
            c_score = int(np.clip(np.random.normal(68, 14), 0, 100))
            java_score = int(np.clip(np.random.normal(70, 13), 0, 100))
            
            student = {
                'ID': base_id + i,
                'Name': name,
                'Sex': sex,
                'Age': age,
                'Class': student_class,
                'Math': math_score,
                'C': c_score,
                'Java': java_score
            }
            students.append(student)
            
            if i < 100:
                username = str(base_id + i)
                self.add_user(username, username, '学生', name, '')
        
        df = pd.DataFrame(students)
        df.to_excel(STUDENTS_FILE, index=False)
        
        return len(students)

data_manager = DataManager()
