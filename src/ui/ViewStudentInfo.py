'''
@coding=UTF-8
@time:2026-04
@ui:View Student Info
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class ViewStudentInfoWindow:
    def __init__(self, student_id):
        self.student_id = student_id
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 个人信息')
        self.root.geometry('500x450+400+200')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(False, False)
        
        self._create_widgets()
        self._load_info()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#9b59b6', height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        tk.Label(
            header_frame,
            text='👤 个人信息',
            font=('微软雅黑', 16, 'bold'),
            bg='#9b59b6',
            fg='white'
        ).pack(side='left', padx=30, pady=15)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff', padx=40, pady=30)
        main_frame.pack(expand=True, fill='both')
        
        info_frame = tk.LabelFrame(
            main_frame,
            text='基本信息',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=20,
            pady=20
        )
        info_frame.pack(fill='both', expand=True)
        
        info_items = [
            ('学号', 'ID'),
            ('姓名', 'Name'),
            ('性别', 'Sex'),
            ('年龄', 'Age'),
            ('班级', 'Class')
        ]
        
        self.info_labels = {}
        
        for i, (label_text, key) in enumerate(info_items):
            row_frame = tk.Frame(info_frame, bg='#f0f5ff')
            row_frame.pack(fill='x', pady=10)
            
            tk.Label(
                row_frame,
                text=f'{label_text}:',
                font=('微软雅黑', 12),
                bg='#f0f5ff',
                width=8,
                anchor='e'
            ).pack(side='left', padx=(0, 15))
            
            self.info_labels[key] = tk.Label(
                row_frame,
                text='--',
                font=('微软雅黑', 12, 'bold'),
                bg='#ffffff',
                width=18,
                relief='solid',
                borderwidth=1,
                anchor='w'
            )
            self.info_labels[key].pack(side='left', padx=(0, 10), ipady=5)
        
        btn_frame = tk.Frame(self.root, bg='#f0f5ff')
        btn_frame.pack(fill='x', padx=40, pady=(0, 30))
        
        tk.Button(
            btn_frame,
            text='返回',
            font=('微软雅黑', 11, 'bold'),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._return
        ).pack(side='right')
    
    def _load_info(self):
        student = data_manager.get_student_by_id(self.student_id)
        
        if not student:
            messagebox.showwarning('警告', '未找到学生信息！', parent=self.root)
            return
        
        self.info_labels['ID'].configure(text=str(student.get('ID', '--')))
        self.info_labels['Name'].configure(text=str(student.get('Name', '--')))
        self.info_labels['Sex'].configure(text=str(student.get('Sex', '--')))
        self.info_labels['Age'].configure(text=str(student.get('Age', '--')))
        self.info_labels['Class'].configure(text=str(student.get('Class', '--')))
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def ViewStudentInfoWindowFunc(student_id):
    ViewStudentInfoWindow(student_id)

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    ViewStudentInfoWindow('2024001')
