'''
@coding=UTF-8
@time:2026-04
@ui:Class Analysis
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class ClassAnalysisWindow:
    def __init__(self, is_teacher=False):
        self.is_teacher = is_teacher
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 班级成绩分析')
        self.root.geometry('1100x750+200+100')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self._create_widgets()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#f0f5ff')
        header_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            header_frame,
            text='📊 班级成绩对比分析',
            font=('微软雅黑', 16, 'bold'),
            bg='#f0f5ff',
            fg='#2c3e50'
        ).pack(side='left')
        
        tk.Button(
            header_frame,
            text='🔄 刷新分析',
            font=('微软雅黑', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._generate_analysis
        ).pack(side='right')
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        
        comparison_frame = tk.LabelFrame(
            main_frame,
            text='📈 各班级平均分对比',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        comparison_frame.pack(fill='x', pady=(0, 15))
        
        columns = ['Class', 'StudentCount', 'MathAvg', 'CAvg', 'JavaAvg', 'TotalAvg', 'Rank']
        column_names = ['班级', '学生人数', '数学平均分', 'C语言平均分', 'Java平均分', '总平均分', '排名']
        
        tree_frame = tk.Frame(comparison_frame)
        tree_frame.pack(fill='x')
        
        y_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical')
        
        self.comparison_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show='headings',
            yscrollcommand=y_scrollbar.set,
            height=8
        )
        
        y_scrollbar.config(command=self.comparison_tree.yview)
        
        for col, name in zip(columns, column_names):
            self.comparison_tree.heading(col, text=name)
            self.comparison_tree.column(col, width=100, anchor='center')
        
        self.comparison_tree.column('Class', width=120)
        
        y_scrollbar.pack(side='right', fill='y')
        self.comparison_tree.pack(fill='x')
        
        ranking_frame = tk.LabelFrame(
            main_frame,
            text='🏆 班级总分排名 (按平均分)',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        ranking_frame.pack(fill='x', pady=(0, 15))
        
        self.ranking_text = tk.Text(
            ranking_frame,
            font=('微软雅黑', 11),
            height=6,
            bg='#ffffff',
            relief='solid',
            borderwidth=1
        )
        self.ranking_text.pack(fill='x')
        
        detail_frame = tk.LabelFrame(
            main_frame,
            text='📋 班级详细分析报告',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        detail_frame.pack(expand=True, fill='both')
        
        self.detail_text = tk.Text(
            detail_frame,
            font=('微软雅黑', 10),
            bg='#ffffff',
            relief='solid',
            borderwidth=1
        )
        self.detail_text.pack(expand=True, fill='both')
        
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
        
        self._generate_analysis()
    
    def _generate_analysis(self):
        all_stats = data_manager.get_all_classes_statistics()
        
        if not all_stats:
            messagebox.showinfo('提示', '暂无班级数据可分析！')
            return
        
        managed_classes = data_manager.get_managed_classes() if self.is_teacher else []
        if self.is_teacher and managed_classes:
            all_stats = {k: v for k, v in all_stats.items() if k in managed_classes}
        
        if not all_stats:
            messagebox.showinfo('提示', '您没有管理任何班级的数据！')
            return
        
        for item in self.comparison_tree.get_children():
            self.comparison_tree.delete(item)
        
        class_data = []
        for class_name, stats in all_stats.items():
            math_stats = stats.get('Math', {})
            c_stats = stats.get('C', {})
            java_stats = stats.get('Java', {})
            avg_stats = stats.get('平均分', {})
            
            class_data.append({
                'name': class_name,
                'count': stats.get('学生人数', 0),
                'math_avg': math_stats.get('平均分', 0),
                'c_avg': c_stats.get('平均分', 0),
                'java_avg': java_stats.get('平均分', 0),
                'total_avg': avg_stats.get('平均分', 0),
                'stats': stats
            })
        
        class_data.sort(key=lambda x: x['total_avg'], reverse=True)
        
        for i, data in enumerate(class_data):
            values = (
                data['name'],
                data['count'],
                f"{data['math_avg']:.1f}",
                f"{data['c_avg']:.1f}",
                f"{data['java_avg']:.1f}",
                f"{data['total_avg']:.1f}",
                f"第{i+1}名"
            )
            
            tags = ()
            if i == 0:
                tags = ('first',)
            elif i == 1:
                tags = ('second',)
            elif i == 2:
                tags = ('third',)
            
            self.comparison_tree.insert('', 'end', values=values, tags=tags)
        
        self.comparison_tree.tag_configure('first', background='#fff3cd')
        self.comparison_tree.tag_configure('second', background='#e2e3e5')
        self.comparison_tree.tag_configure('third', background='#f8d7da')
        
        ranking_text = "🏆 班级排名 (按总平均分从高到低):\n"
        ranking_text += "-" * 70 + "\n"
        
        medals = ['🥇', '🥈', '🥉']
        for i, data in enumerate(class_data):
            medal = medals[i] if i < 3 else f"  {i+1}."
            ranking_text += (
                f"{medal} {data['name']:15} - 总平均分: {data['total_avg']:>5.1f}分 "
                f"(数学:{data['math_avg']:.1f}, C:{data['c_avg']:.1f}, Java:{data['java_avg']:.1f})\n"
            )
        
        self.ranking_text.delete('1.0', 'end')
        self.ranking_text.insert('end', ranking_text)
        
        self._generate_detail_report(class_data)
    
    def _generate_detail_report(self, class_data):
        report = "=" * 90 + "\n"
        report += "                              班级成绩详细分析报告\n"
        report += "=" * 90 + "\n\n"
        
        if len(class_data) >= 2:
            best_class = class_data[0]
            worst_class = class_data[-1]
            avg_diff = best_class['total_avg'] - worst_class['total_avg']
            
            report += "【班级差距分析】\n"
            report += f"  • 最高分班级: {best_class['name']} (平均分: {best_class['total_avg']:.1f})\n"
            report += f"  • 最低分班级: {worst_class['name']} (平均分: {worst_class['total_avg']:.1f})\n"
            report += f"  • 班均差距: {avg_diff:.1f} 分\n"
            
            if avg_diff > 15:
                report += f"  ⚠️  建议: 班级之间差距较大({avg_diff:.1f}分)，建议关注{worst_class['name']}的教学效果\n"
            elif avg_diff > 5:
                report += f"  ℹ️  提示: 班级之间存在一定差距({avg_diff:.1f}分)，整体分布较为合理\n"
            else:
                report += f"  ✅  良好: 班级之间差距较小({avg_diff:.1f}分)，整体水平均衡\n"
            report += "\n"
        
        report += "【各科目班级分布分析】\n"
        report += "-" * 90 + "\n"
        
        subjects = [
            ('数学', 'math_avg'),
            ('C语言', 'c_avg'),
            ('Java', 'java_avg'),
            ('总平均分', 'total_avg')
        ]
        
        for subj_name, subj_key in subjects:
            scores = [d[subj_key] for d in class_data]
            max_score = max(scores)
            min_score = min(scores)
            avg_score = sum(scores) / len(scores)
            std_dev = (sum((s - avg_score) ** 2 for s in scores) / len(scores)) ** 0.5
            
            report += f"\n{subj_name}:\n"
            report += f"  • 最高班级平均分: {max_score:.1f}\n"
            report += f"  • 最低班级平均分: {min_score:.1f}\n"
            report += f"  • 班级平均分均值: {avg_score:.1f}\n"
            report += f"  • 标准差(分布分散程度): {std_dev:.1f}\n"
            
            if std_dev > 10:
                report += f"  📊 分布分析: 标准差较大({std_dev:.1f})，说明各班级{subj_name}成绩分布较分散\n"
            elif std_dev > 5:
                report += f"  📊 分布分析: 标准差适中({std_dev:.1f})，各班级{subj_name}成绩分布合理\n"
            else:
                report += f"  📊 分布分析: 标准差较小({std_dev:.1f})，各班级{subj_name}成绩分布较集中\n"
        
        report += "\n" + "=" * 90 + "\n"
        report += "分析说明:\n"
        report += "  • 标准差越大，说明班级之间的成绩差异越大，分布越分散\n"
        report += "  • 标准差越小，说明班级之间的成绩差异越小，分布越集中\n"
        report += "  • 建议关注标准差较大的科目，可能需要均衡教学资源\n"
        report += "=" * 90 + "\n"
        
        self.detail_text.delete('1.0', 'end')
        self.detail_text.insert('end', report)
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def ClassAnalysisWindowFunc(is_teacher=False):
    ClassAnalysisWindow(is_teacher)

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    ClassAnalysisWindow()
