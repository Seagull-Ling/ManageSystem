'''
@coding=UTF-8
@time:2026-04
@ui:View Students
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class ViewStudentsWindow:
    def __init__(self, is_teacher=False):
        self.is_teacher = is_teacher
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 查看学生信息')
        self.root.geometry('1200x700+200+100')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self._create_widgets()
        self._load_data()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        filter_frame = tk.Frame(self.root, bg='#f0f5ff')
        filter_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            filter_frame,
            text='班级筛选:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 10))
        
        self.class_var = tk.StringVar(value='全部')
        self.class_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.class_var,
            font=('微软雅黑', 11),
            width=15,
            state='readonly'
        )
        self.class_combo.pack(side='left', padx=(0, 20))
        
        tk.Button(
            filter_frame,
            text='🔍 查询',
            font=('微软雅黑', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=self._load_data
        ).pack(side='left', padx=(0, 10))
        
        tk.Button(
            filter_frame,
            text='🔄 刷新',
            font=('微软雅黑', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=self._refresh
        ).pack(side='left', padx=(0, 10))
        
        search_frame = tk.Frame(filter_frame, bg='#f0f5ff')
        search_frame.pack(side='right')
        
        tk.Label(
            search_frame,
            text='搜索:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=('微软雅黑', 11),
            width=20
        )
        self.search_entry.pack(side='left', padx=(0, 10))
        
        tk.Button(
            search_frame,
            text='搜索',
            font=('微软雅黑', 10),
            bg='#f39c12',
            fg='white',
            relief='flat',
            width=8,
            cursor='hand2',
            command=self._search
        ).pack(side='left')
        
        columns = [
            'ID', 'Name', 'Sex', 'Age', 'Class',
            'Math', 'C', 'Java', 'Total', 'Average', 'Rank'
        ]
        column_names = [
            '学号', '姓名', '性别', '年龄', '班级',
            '数学', 'C语言', 'Java', '总分', '平均分', '年级排名'
        ]
        
        tree_frame = tk.Frame(self.root)
        tree_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        
        y_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical')
        x_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal')
        
        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show='headings',
            yscrollcommand=y_scrollbar.set,
            xscrollcommand=x_scrollbar.set
        )
        
        y_scrollbar.config(command=self.tree.yview)
        x_scrollbar.config(command=self.tree.xview)
        
        y_scrollbar.pack(side='right', fill='y')
        x_scrollbar.pack(side='bottom', fill='x')
        self.tree.pack(expand=True, fill='both')
        
        for col, name in zip(columns, column_names):
            self.tree.heading(col, text=name)
            self.tree.column(col, width=80, anchor='center')
        
        self.tree.column('ID', width=100)
        self.tree.column('Name', width=80)
        self.tree.column('Class', width=100)
        
        btn_frame = tk.Frame(self.root, bg='#f0f5ff')
        btn_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        tk.Button(
            btn_frame,
            text='返回',
            font=('微软雅黑', 11, 'bold'),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._return
        ).pack(side='left', padx=10)
        
        self._update_class_list()
    
    def _update_class_list(self):
        classes = data_manager.get_managed_classes() if self.is_teacher else data_manager.get_all_classes()
        values = ['全部'] + classes
        self.class_combo['values'] = values
    
    def _load_data(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        class_filter = self.class_var.get()
        if class_filter == '全部':
            class_filter = None
        
        df = data_manager.get_all_students(class_filter)
        
        if df.empty:
            return
        
        for _, row in df.iterrows():
            values = (
                row.get('ID', ''),
                row.get('Name', ''),
                row.get('Sex', ''),
                row.get('Age', ''),
                row.get('Class', ''),
                f"{row.get('Math', 0):.1f}",
                f"{row.get('C', 0):.1f}",
                f"{row.get('Java', 0):.1f}",
                f"{row.get('总分', 0):.1f}",
                f"{row.get('平均分', 0):.1f}",
                row.get('年级排名', '')
            )
            self.tree.insert('', 'end', values=values)
    
    def _refresh(self):
        self._update_class_list()
        self.class_var.set('全部')
        self.search_var.set('')
        self._load_data()
    
    def _search(self):
        keyword = self.search_var.get().strip()
        if not keyword:
            self._load_data()
            return
        
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        class_filter = self.class_var.get()
        if class_filter == '全部':
            class_filter = None
        
        df = data_manager.get_all_students(class_filter)
        
        if df.empty:
            return
        
        mask = df['ID'].astype(str).str.contains(keyword, case=False) | \
               df['Name'].astype(str).str.contains(keyword, case=False)
        
        filtered_df = df[mask]
        
        for _, row in filtered_df.iterrows():
            values = (
                row.get('ID', ''),
                row.get('Name', ''),
                row.get('Sex', ''),
                row.get('Age', ''),
                row.get('Class', ''),
                f"{row.get('Math', 0):.1f}",
                f"{row.get('C', 0):.1f}",
                f"{row.get('Java', 0):.1f}",
                f"{row.get('总分', 0):.1f}",
                f"{row.get('平均分', 0):.1f}",
                row.get('年级排名', '')
            )
            self.tree.insert('', 'end', values=values)
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def ViewStudentsWindowFunc(is_teacher=False):
    ViewStudentsWindow(is_teacher)

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    ViewStudentsWindow()
