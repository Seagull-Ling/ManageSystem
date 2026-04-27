'''
@coding=UTF-8
@time:2026-04
@ui:Home of Admin
'''

import tkinter as tk
from tkinter import ttk, messagebox
import time
import os
import sys
from PIL import Image, ImageTk

lib_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'lib')
sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

ROOT_IMG_PATH = os.path.join(lib_path, 'root.png')

class AdminHomeWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('学生信息管理系统 - 管理员')
        self.root.geometry('900x700+300+150')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self._create_widgets()
        self._start_clock()
        
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#3498db', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text='学生信息管理系统',
            font=('微软雅黑', 20, 'bold'),
            bg='#3498db',
            fg='white'
        )
        title_label.pack(side='left', padx=30)
        
        self.time_label = tk.Label(
            header_frame,
            text='',
            font=('微软雅黑', 12),
            bg='#3498db',
            fg='white'
        )
        self.time_label.pack(side='right', padx=30)
        
        welcome_frame = tk.Frame(self.root, bg='#ecf0f1', height=60)
        welcome_frame.pack(fill='x')
        welcome_frame.pack_propagate(False)
        
        user_info = data_manager.current_user
        welcome_text = f'欢迎您，{user_info.get("Name", "管理员")}  ({user_info.get("Role", "管理员")})'
        
        welcome_label = tk.Label(
            welcome_frame,
            text=welcome_text,
            font=('微软雅黑', 12),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        welcome_label.pack(side='left', padx=30, pady=15)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=40, pady=30)
        
        btn_style = {
            'font': ('微软雅黑', 14, 'bold'),
            'bg': '#3498db',
            'fg': 'white',
            'activebackground': '#2980b9',
            'activeforeground': 'white',
            'relief': 'flat',
            'width': 20,
            'height': 2,
            'cursor': 'hand2'
        }
        
        row1_frame = tk.Frame(main_frame, bg='#f0f5ff')
        row1_frame.pack(pady=15)
        
        tk.Button(
            row1_frame,
            text='📋 查看学生信息',
            command=self._view_students,
            **btn_style
        ).pack(side='left', padx=20)
        
        tk.Button(
            row1_frame,
            text='✏️ 成绩录入管理',
            command=self._manage_scores,
            **btn_style
        ).pack(side='left', padx=20)
        
        row2_frame = tk.Frame(main_frame, bg='#f0f5ff')
        row2_frame.pack(pady=15)
        
        tk.Button(
            row2_frame,
            text='📊 成绩统计分析',
            command=self._statistics_analysis,
            **btn_style
        ).pack(side='left', padx=20)
        
        tk.Button(
            row2_frame,
            text='📈 班级成绩分析',
            command=self._class_analysis,
            **btn_style
        ).pack(side='left', padx=20)
        
        row3_frame = tk.Frame(main_frame, bg='#f0f5ff')
        row3_frame.pack(pady=15)
        
        tk.Button(
            row3_frame,
            text='👤 用户账号管理',
            command=self._manage_users,
            **btn_style
        ).pack(side='left', padx=20)
        
        tk.Button(
            row3_frame,
            text='🎲 生成虚拟数据',
            command=self._generate_mock_data,
            **btn_style
        ).pack(side='left', padx=20)
        
        bottom_frame = tk.Frame(main_frame, bg='#f0f5ff')
        bottom_frame.pack(pady=30)
        
        logout_btn = tk.Button(
            bottom_frame,
            text='🚪 退出登录',
            font=('微软雅黑', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            activebackground='#c0392b',
            activeforeground='white',
            relief='flat',
            width=15,
            height=1,
            cursor='hand2',
            command=self._logout
        )
        logout_btn.pack()
    
    def _start_clock(self):
        def update():
            time_str = time.strftime('%Y-%m-%d %H:%M:%S')
            self.time_label.configure(text=time_str)
            self.root.after(1000, update)
        update()
    
    def _view_students(self):
        from ViewStudents import ViewStudentsWindow
        ViewStudentsWindow()
    
    def _manage_scores(self):
        from ScoreManager import ScoreManagerWindow
        ScoreManagerWindow()
    
    def _statistics_analysis(self):
        from StatisticsAnalysis import StatisticsAnalysisWindow
        StatisticsAnalysisWindow()
    
    def _class_analysis(self):
        from ClassAnalysis import ClassAnalysisWindow
        ClassAnalysisWindow()
    
    def _manage_users(self):
        from UserManager import UserManagerWindow
        UserManagerWindow()
    
    def _generate_mock_data(self):
        result = messagebox.askyesno(
            '确认',
            '确定要生成1000条虚拟学生数据吗？\n这将覆盖现有的学生数据。'
        )
        if result:
            count = data_manager.generate_mock_data(1000)
            messagebox.showinfo('成功', f'已成功生成 {count} 条虚拟学生数据！')
    
    def _logout(self):
        result = messagebox.askyesno('确认', '确定要退出登录吗？')
        if result:
            self.root.destroy()
            from Login import Login
            Login()

def AdminHome():
    AdminHomeWindow()

if __name__ == '__main__':
    AdminHome()
