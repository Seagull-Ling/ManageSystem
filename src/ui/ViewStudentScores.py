'''
@coding=UTF-8
@time:2026-04
@ui:View Student Scores
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class ViewStudentScoresWindow:
    def __init__(self, student_id):
        self.student_id = student_id
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 我的成绩')
        self.root.geometry('600x550+350+180')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(False, False)
        
        self._create_widgets()
        self._load_scores()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#9b59b6', height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        tk.Label(
            header_frame,
            text='📝 我的成绩',
            font=('微软雅黑', 16, 'bold'),
            bg='#9b59b6',
            fg='white'
        ).pack(side='left', padx=30, pady=15)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff', padx=30, pady=20)
        main_frame.pack(expand=True, fill='both')
        
        info_frame = tk.Frame(main_frame, bg='#f0f5ff')
        info_frame.pack(fill='x', pady=(0, 15))
        
        self.info_labels = {}
        info_items = [('学号', 'ID'), ('姓名', 'Name'), ('班级', 'Class')]
        
        for i, (label_text, key) in enumerate(info_items):
            tk.Label(
                info_frame,
                text=f'{label_text}:',
                font=('微软雅黑', 11),
                bg='#f0f5ff'
            ).grid(row=0, column=i*3, padx=5, pady=5)
            
            self.info_labels[key] = tk.Label(
                info_frame,
                text='--',
                font=('微软雅黑', 11, 'bold'),
                bg='#ffffff',
                width=12,
                relief='solid',
                borderwidth=1
            )
            self.info_labels[key].grid(row=0, column=i*3+1, padx=5, pady=5)
        
        scores_frame = tk.LabelFrame(
            main_frame,
            text='各科成绩',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=20,
            pady=20
        )
        scores_frame.pack(fill='both', expand=True)
        
        score_items = [
            ('数学', 'Math', '#3498db'),
            ('C语言', 'C', '#27ae60'),
            ('Java', 'Java', '#e67e22')
        ]
        
        self.score_labels = {}
        
        for i, (label_text, key, color) in enumerate(score_items):
            row_frame = tk.Frame(scores_frame, bg='#ffffff', relief='solid', borderwidth=1)
            row_frame.pack(fill='x', pady=8)
            
            tk.Label(
                row_frame,
                text=f'{label_text}:',
                font=('微软雅黑', 13),
                bg='#ffffff',
                width=8,
                anchor='w'
            ).pack(side='left', padx=20, pady=15)
            
            self.score_labels[key] = tk.Label(
                row_frame,
                text='--',
                font=('微软雅黑', 16, 'bold'),
                bg='#ffffff',
                fg=color,
                width=8
            )
            self.score_labels[key].pack(side='left', padx=10, pady=15)
            
            tk.Label(
                row_frame,
                text='分',
                font=('微软雅黑', 12),
                bg='#ffffff'
            ).pack(side='left', padx=(0, 20), pady=15)
        
        summary_frame = tk.LabelFrame(
            main_frame,
            text='成绩统计',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=20,
            pady=15
        )
        summary_frame.pack(fill='x', pady=(15, 0))
        
        summary_items = [
            ('总分', 'Total', '#e74c3c'),
            ('平均分', 'Average', '#9b59b6'),
            ('年级排名', 'Rank', '#1abc9c')
        ]
        
        self.summary_labels = {}
        
        for i, (label_text, key, color) in enumerate(summary_items):
            frame = tk.Frame(summary_frame, bg='#f0f5ff')
            frame.pack(side='left', expand=True, fill='x', padx=5)
            
            inner_frame = tk.Frame(frame, bg='#ffffff', relief='solid', borderwidth=1)
            inner_frame.pack(fill='x', pady=5)
            
            tk.Label(
                inner_frame,
                text=label_text,
                font=('微软雅黑', 10),
                bg='#ffffff',
                fg='#7f8c8d'
            ).pack(pady=(5, 0))
            
            self.summary_labels[key] = tk.Label(
                inner_frame,
                text='--',
                font=('微软雅黑', 14, 'bold'),
                bg='#ffffff',
                fg=color
            )
            self.summary_labels[key].pack(pady=(0, 5))
        
        btn_frame = tk.Frame(self.root, bg='#f0f5ff')
        btn_frame.pack(fill='x', padx=30, pady=(0, 25))
        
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
    
    def _load_scores(self):
        student = data_manager.get_student_by_id(self.student_id)
        
        if not student:
            messagebox.showwarning('警告', '未找到学生成绩信息！', parent=self.root)
            return
        
        self.info_labels['ID'].configure(text=str(student.get('ID', '--')))
        self.info_labels['Name'].configure(text=str(student.get('Name', '--')))
        self.info_labels['Class'].configure(text=str(student.get('Class', '--')))
        
        self.score_labels['Math'].configure(text=f"{student.get('Math', 0):.1f}")
        self.score_labels['C'].configure(text=f"{student.get('C', 0):.1f}")
        self.score_labels['Java'].configure(text=f"{student.get('Java', 0):.1f}")
        
        math = student.get('Math', 0)
        c = student.get('C', 0)
        java = student.get('Java', 0)
        
        total = math + c + java
        average = total / 3 if total > 0 else 0
        
        self.summary_labels['Total'].configure(text=f"{total:.1f}")
        self.summary_labels['Average'].configure(text=f"{average:.1f}")
        
        rank = student.get('年级排名', '--')
        self.summary_labels['Rank'].configure(text=f"第{rank}名" if rank != '--' else '--')
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def ViewStudentScoresWindowFunc(student_id):
    ViewStudentScoresWindow(student_id)

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    ViewStudentScoresWindow('2024001')
