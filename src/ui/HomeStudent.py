'''
@coding=UTF-8
@time:2026-04
@ui:Home of Student
'''

import tkinter as tk
from tkinter import ttk, messagebox
import time
import os
import sys

lib_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'lib')
sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class StudentHomeWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('学生信息管理系统 - 学生')
        self.root.geometry('750x550+300+200')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(False, False)
        
        self.student_id = data_manager.current_user.get('Username', '')
        self.student_info = data_manager.get_student_by_id(self.student_id)
        
        self._create_widgets()
        self._start_clock()
        
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#9b59b6', height=70)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text='学生信息管理系统',
            font=('微软雅黑', 18, 'bold'),
            bg='#9b59b6',
            fg='white'
        )
        title_label.pack(side='left', padx=30)
        
        self.time_label = tk.Label(
            header_frame,
            text='',
            font=('微软雅黑', 11),
            bg='#9b59b6',
            fg='white'
        )
        self.time_label.pack(side='right', padx=30)
        
        welcome_frame = tk.Frame(self.root, bg='#ecf0f1', height=50)
        welcome_frame.pack(fill='x')
        welcome_frame.pack_propagate(False)
        
        student_name = self.student_info.get('Name', '同学') if self.student_info else '同学'
        student_class = self.student_info.get('Class', '未知') if self.student_info else '未知'
        
        welcome_text = f'欢迎您，{student_name} 同学'
        class_text = f'班级: {student_class}'
        
        welcome_label = tk.Label(
            welcome_frame,
            text=welcome_text,
            font=('微软雅黑', 12),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        welcome_label.pack(side='left', padx=30, pady=10)
        
        class_label = tk.Label(
            welcome_frame,
            text=class_text,
            font=('微软雅黑', 10),
            bg='#ecf0f1',
            fg='#7f8c8d'
        )
        class_label.pack(side='right', padx=30, pady=10)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=40, pady=30)
        
        btn_style = {
            'font': ('微软雅黑', 13, 'bold'),
            'bg': '#9b59b6',
            'fg': 'white',
            'activebackground': '#8e44ad',
            'activeforeground': 'white',
            'relief': 'flat',
            'width': 18,
            'height': 2,
            'cursor': 'hand2'
        }
        
        row1_frame = tk.Frame(main_frame, bg='#f0f5ff')
        row1_frame.pack(pady=20)
        
        tk.Button(
            row1_frame,
            text='👤 查看个人信息',
            command=self._view_info,
            **btn_style
        ).pack(side='left', padx=30)
        
        tk.Button(
            row1_frame,
            text='📝 查看我的成绩',
            command=self._view_scores,
            **btn_style
        ).pack(side='left', padx=30)
        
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
    
    def _view_info(self):
        from ViewStudentInfo import ViewStudentInfoWindow
        ViewStudentInfoWindow(self.student_id)
    
    def _view_scores(self):
        from ViewStudentScores import ViewStudentScoresWindow
        ViewStudentScoresWindow(self.student_id)
    
    def _logout(self):
        result = messagebox.askyesno('确认', '确定要退出登录吗？')
        if result:
            self.root.destroy()
            from Login import Login
            Login()

def StudentHome():
    StudentHomeWindow()

if __name__ == '__main__':
    StudentHome()
