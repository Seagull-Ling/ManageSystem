'''
@coding=UTF-8
@auther:Student Management System
@time:2026-04
@ui:Data Manager
'''

import pandas as pd
import openpyxl
from pathlib import Path
import streamlit as st

DATA_DIR = Path(__file__).parent.parent.parent / 'src' / 'lib'
EXCEL_FILE = DATA_DIR / 'Students.xlsx'

COLUMNS = ['学号', '姓名', '性别', '年龄', '高数', 'C', 'Python']

ROOT_USER = {'username': 'root', 'password': 'root'}

STUDENT_USERS = {}

def load_data():
    if EXCEL_FILE.exists():
        df = pd.read_excel(EXCEL_FILE)
        return df
    else:
        df = pd.DataFrame(columns=COLUMNS)
        save_data(df)
        return df

def save_data(df):
    df.to_excel(EXCEL_FILE, index=False)

def init_student_users():
    global STUDENT_USERS
    df = load_data()
    for _, row in df.iterrows():
        student_id = str(row['学号'])
        STUDENT_USERS[student_id] = {
            'password': student_id,
            'name': row['姓名'],
            'index': _
        }

def authenticate(username, password):
    if username == ROOT_USER['username'] and password == ROOT_USER['password']:
        return {'role': 'root', 'username': username, 'name': '管理员'}
    
    init_student_users()
    if username in STUDENT_USERS:
        if password == STUDENT_USERS[username]['password']:
            return {
                'role': 'student',
                'username': username,
                'name': STUDENT_USERS[username]['name'],
                'index': STUDENT_USERS[username]['index']
            }
    
    return None

def get_all_students():
    return load_data()

def get_student_by_index(index):
    df = load_data()
    if 0 <= index < len(df):
        return df.iloc[index]
    return None

def get_student_by_id(student_id):
    df = load_data()
    result = df[df['学号'] == student_id]
    if not result.empty:
        return result.iloc[0]
    return None

def search_students(keyword, by='id'):
    df = load_data()
    if by == 'id':
        try:
            student_id = int(keyword)
            result = df[df['学号'] == student_id]
        except:
            result = pd.DataFrame()
    elif by == 'name':
        result = df[df['姓名'].str.contains(keyword, case=False, na=False)]
    else:
        result = pd.DataFrame()
    return result

def update_student_score(student_id, subject, score):
    df = load_data()
    mask = df['学号'] == student_id
    if mask.any():
        df.loc[mask, subject] = int(score)
        save_data(df)
        return True
    return False

def add_student(student_data):
    df = load_data()
    new_row = pd.DataFrame([student_data], columns=COLUMNS)
    df = pd.concat([df, new_row], ignore_index=True)
    save_data(df)
    return True

def export_to_excel(output_path):
    df = load_data()
    df.to_excel(output_path, index=False)
    return True

def get_student_ids():
    df = load_data()
    return df['学号'].tolist()

def get_student_names():
    df = load_data()
    return df['姓名'].tolist()
