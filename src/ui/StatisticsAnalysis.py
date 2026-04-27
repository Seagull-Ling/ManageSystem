'''
@coding=UTF-8
@time:2026-04
@ui:Statistics Analysis
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class StatisticsAnalysisWindow:
    def __init__(self, is_teacher=False):
        self.is_teacher = is_teacher
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 成绩统计分析')
        self.root.geometry('1000x700+200+100')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self._create_widgets()
        self._update_class_list()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        filter_frame = tk.Frame(self.root, bg='#f0f5ff')
        filter_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            filter_frame,
            text='选择班级:',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 10))
        
        self.class_var = tk.StringVar(value='全部')
        self.class_combo = ttk.Combobox(
            filter_frame,
            textvariable=self.class_var,
            font=('微软雅黑', 11),
            width=18,
            state='readonly'
        )
        self.class_combo.pack(side='left', padx=(0, 20))
        
        tk.Button(
            filter_frame,
            text='📊 生成统计',
            font=('微软雅黑', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._generate_statistics
        ).pack(side='left', padx=10)
        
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
        ).pack(side='left', padx=10)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        
        summary_frame = tk.LabelFrame(
            main_frame,
            text='📈 总体统计概览',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        summary_frame.pack(fill='x', pady=(0, 15))
        
        self.summary_labels = {}
        summary_items = [
            ('学生总数', 'total_students'),
            ('数学平均分', 'math_avg'),
            ('C语言平均分', 'c_avg'),
            ('Java平均分', 'java_avg'),
            ('总平均分', 'total_avg'),
            ('及格率', 'pass_rate')
        ]
        
        for i, (label_text, key) in enumerate(summary_items):
            frame = tk.Frame(summary_frame, bg='#ffffff', relief='solid', borderwidth=1)
            frame.grid(row=0, column=i, padx=10, pady=5, sticky='nsew')
            
            tk.Label(
                frame,
                text=label_text,
                font=('微软雅黑', 10),
                bg='#ffffff',
                fg='#7f8c8d'
            ).pack(pady=(5, 0))
            
            self.summary_labels[key] = tk.Label(
                frame,
                text='--',
                font=('微软雅黑', 14, 'bold'),
                bg='#ffffff',
                fg='#2c3e50'
            )
            self.summary_labels[key].pack(pady=(0, 5))
        
        for i in range(len(summary_items)):
            summary_frame.grid_columnconfigure(i, weight=1)
        
        detail_frame = tk.LabelFrame(
            main_frame,
            text='📋 详细统计数据',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        detail_frame.pack(expand=True, fill='both', pady=(0, 15))
        
        columns = ['Subject', 'Avg', 'Max', 'Min', 'Std', 'PassRate', 'ExcellentRate']
        column_names = ['科目', '平均分', '最高分', '最低分', '标准差', '及格率', '优秀率']
        
        tree_frame = tk.Frame(detail_frame)
        tree_frame.pack(expand=True, fill='both')
        
        y_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical')
        
        self.stats_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show='headings',
            yscrollcommand=y_scrollbar.set,
            height=8
        )
        
        y_scrollbar.config(command=self.stats_tree.yview)
        
        for col, name in zip(columns, column_names):
            self.stats_tree.heading(col, text=name)
            self.stats_tree.column(col, width=100, anchor='center')
        
        y_scrollbar.pack(side='right', fill='y')
        self.stats_tree.pack(expand=True, fill='both')
        
        distribution_frame = tk.LabelFrame(
            main_frame,
            text='📊 分数段分布',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        distribution_frame.pack(fill='x')
        
        self.distribution_text = tk.Text(
            distribution_frame,
            font=('微软雅黑', 10),
            height=6,
            bg='#ffffff',
            relief='solid',
            borderwidth=1
        )
        self.distribution_text.pack(fill='x')
        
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
        ).pack(side='right', padx=10)
    
    def _update_class_list(self):
        classes = data_manager.get_managed_classes() if self.is_teacher else data_manager.get_all_classes()
        values = ['全部'] + classes
        self.class_combo['values'] = values
    
    def _generate_statistics(self):
        class_filter = self.class_var.get()
        if class_filter == '全部':
            class_filter = None
        
        stats = data_manager.get_class_statistics(class_filter)
        
        if not stats:
            messagebox.showinfo('提示', '暂无数据可统计！')
            return
        
        total_students = stats.get('学生人数', 0)
        self.summary_labels['total_students'].configure(text=str(total_students))
        
        math_stats = stats.get('Math', {})
        c_stats = stats.get('C', {})
        java_stats = stats.get('Java', {})
        avg_stats = stats.get('平均分', {})
        total_stats = stats.get('总分', {})
        
        self.summary_labels['math_avg'].configure(text=f"{math_stats.get('平均分', 0):.1f}")
        self.summary_labels['c_avg'].configure(text=f"{c_stats.get('平均分', 0):.1f}")
        self.summary_labels['java_avg'].configure(text=f"{java_stats.get('平均分', 0):.1f}")
        self.summary_labels['total_avg'].configure(text=f"{avg_stats.get('平均分', 0):.1f}")
        
        overall_pass_rate = (math_stats.get('及格率', 0) + c_stats.get('及格率', 0) + java_stats.get('及格率', 0)) / 3
        self.summary_labels['pass_rate'].configure(text=f"{overall_pass_rate:.1f}%")
        
        for item in self.stats_tree.get_children():
            self.stats_tree.delete(item)
        
        subjects_data = [
            ('数学', math_stats),
            ('C语言', c_stats),
            ('Java', java_stats),
            ('总分', total_stats),
            ('平均分', avg_stats)
        ]
        
        for subj_name, subj_stats in subjects_data:
            values = (
                subj_name,
                f"{subj_stats.get('平均分', 0):.1f}",
                f"{subj_stats.get('最高分', 0):.1f}",
                f"{subj_stats.get('最低分', 0):.1f}",
                f"{subj_stats.get('标准差', 0):.1f}",
                f"{subj_stats.get('及格率', 0):.1f}%",
                f"{subj_stats.get('优秀率', 0):.1f}%"
            )
            self.stats_tree.insert('', 'end', values=values)
        
        self._show_distribution(class_filter)
    
    def _show_distribution(self, class_filter):
        df = data_manager.get_all_students(class_filter)
        
        if df.empty:
            self.distribution_text.delete('1.0', 'end')
            self.distribution_text.insert('end', '暂无数据')
            return
        
        score_cols = ['Math', 'C', 'Java']
        ranges = [
            ('90-100', 90, 101),
            ('80-89', 80, 90),
            ('70-79', 70, 80),
            ('60-69', 60, 70),
            ('0-59', 0, 60)
        ]
        
        distribution_text = "分数段分布情况 (人数 | 占比):\n"
        distribution_text += "-" * 80 + "\n"
        
        header = f"{'分数段':<12}"
        for col in score_cols:
            header += f"{col:<15}"
        distribution_text += header + "\n"
        distribution_text += "-" * 80 + "\n"
        
        total = len(df)
        for range_name, low, high in ranges:
            line = f"{range_name:<12}"
            for col in score_cols:
                count = ((df[col] >= low) & (df[col] < high)).sum()
                percent = count / total * 100 if total > 0 else 0
                line += f"{count:>3}人 ({percent:>5.1f}%)  "
            distribution_text += line + "\n"
        
        self.distribution_text.delete('1.0', 'end')
        self.distribution_text.insert('end', distribution_text)
    
    def _refresh(self):
        self._update_class_list()
        self.class_var.set('全部')
        for item in self.stats_tree.get_children():
            self.stats_tree.delete(item)
        for label in self.summary_labels.values():
            label.configure(text='--')
        self.distribution_text.delete('1.0', 'end')
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def StatisticsAnalysisWindowFunc(is_teacher=False):
    StatisticsAnalysisWindow(is_teacher)

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    StatisticsAnalysisWindow()
