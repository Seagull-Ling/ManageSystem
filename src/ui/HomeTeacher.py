'''
@coding=UTF-8
@time:2026-04
@ui:Home of Teacher
'''

import tkinter as tk
from tkinter import ttk, messagebox
import time
import os
import sys

lib_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'lib')
sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class TeacherHomeWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('学生信息管理系统 - 教师')
        self.root.geometry('850x650+300+150')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self._create_widgets()
        self._start_clock()
        
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#27ae60', height=80)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text='学生信息管理系统',
            font=('微软雅黑', 20, 'bold'),
            bg='#27ae60',
            fg='white'
        )
        title_label.pack(side='left', padx=30)
        
        self.time_label = tk.Label(
            header_frame,
            text='',
            font=('微软雅黑', 12),
            bg='#27ae60',
            fg='white'
        )
        self.time_label.pack(side='right', padx=30)
        
        welcome_frame = tk.Frame(self.root, bg='#ecf0f1', height=60)
        welcome_frame.pack(fill='x')
        welcome_frame.pack_propagate(False)
        
        user_info = data_manager.current_user
        managed_classes = data_manager.get_managed_classes()
        classes_str = ', '.join(managed_classes) if managed_classes else '暂无'
        
        welcome_text = f'欢迎您，{user_info.get("Name", "老师")}  ({user_info.get("Role", "老师")})'
        classes_text = f'负责班级: {classes_str}'
        
        welcome_label = tk.Label(
            welcome_frame,
            text=welcome_text,
            font=('微软雅黑', 12),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        welcome_label.pack(side='left', padx=30, pady=10)
        
        classes_label = tk.Label(
            welcome_frame,
            text=classes_text,
            font=('微软雅黑', 10),
            bg='#ecf0f1',
            fg='#7f8c8d'
        )
        classes_label.pack(side='right', padx=30, pady=10)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=40, pady=30)
        
        btn_style = {
            'font': ('微软雅黑', 13, 'bold'),
            'bg': '#27ae60',
            'fg': 'white',
            'activebackground': '#229954',
            'activeforeground': 'white',
            'relief': 'flat',
            'width': 18,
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
        
        bottom_frame = tk.Frame(main_frame, bg='#f0f5ff')
        bottom_frame.pack(pady=40)
        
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
        ViewStudentsWindow(is_teacher=True)
    
    def _manage_scores(self):
        from ScoreManager import ScoreManagerWindow
        ScoreManagerWindow(is_teacher=True)
    
    def _statistics_analysis(self):
        from StatisticsAnalysis import StatisticsAnalysisWindow
        StatisticsAnalysisWindow(is_teacher=True)
    
    def _class_analysis(self):
        from ClassAnalysis import ClassAnalysisWindow
        ClassAnalysisWindow(is_teacher=True)
    
    def _logout(self):
        result = messagebox.askyesno('确认', '确定要退出登录吗？')
        if result:
            self.root.destroy()
            from Login import Login
            Login()

def TeacherHome():
    TeacherHomeWindow()

if __name__ == '__main__':
    TeacherHome()
