'''
@coding=UTF-8
@time:2026-04
@ui:Class Analysis with Charts
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

try:
    import matplotlib
    matplotlib.use('TkAgg')
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    from matplotlib.figure import Figure
    import numpy as np
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("matplotlib not available. Charts will be disabled.")

class ClassAnalysisWindow:
    def __init__(self, is_teacher=False):
        self.is_teacher = is_teacher
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 班级成绩分析')
        self.root.geometry('1200x800+150+80')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self.class_data = []
        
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
        
        if not MATPLOTLIB_AVAILABLE:
            warning_label = tk.Label(
                header_frame,
                text='⚠️ 未安装matplotlib，图表功能不可用',
                font=('微软雅黑', 10),
                bg='#fff3cd',
                fg='#856404',
                padx=10,
                pady=5
            )
            warning_label.pack(side='right', padx=20)
        
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        
        self._create_overview_tab()
        
        if MATPLOTLIB_AVAILABLE:
            self._create_bar_chart_tab()
            self._create_box_plot_tab()
            self._create_distribution_tab()
        
        self._generate_analysis()
    
    def _create_overview_tab(self):
        overview_frame = tk.Frame(self.notebook, bg='#f0f5ff')
        self.notebook.add(overview_frame, text='📋 数据概览')
        
        comparison_frame = tk.LabelFrame(
            overview_frame,
            text='📈 各班级平均分对比',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        comparison_frame.pack(fill='x', pady=(0, 15), padx=15)
        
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
            overview_frame,
            text='🏆 班级总分排名 (按平均分)',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        ranking_frame.pack(fill='x', pady=(0, 15), padx=15)
        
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
            overview_frame,
            text='📋 班级详细分析报告',
            font=('微软雅黑', 12, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        detail_frame.pack(expand=True, fill='both', padx=15)
        
        self.detail_text = tk.Text(
            detail_frame,
            font=('微软雅黑', 10),
            bg='#ffffff',
            relief='solid',
            borderwidth=1
        )
        self.detail_text.pack(expand=True, fill='both')
    
    def _create_bar_chart_tab(self):
        bar_frame = tk.Frame(self.notebook, bg='#f0f5ff')
        self.notebook.add(bar_frame, text='📊 平均分柱状图')
        
        control_frame = tk.Frame(bar_frame, bg='#f0f5ff')
        control_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            control_frame,
            text='选择科目:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 10))
        
        self.bar_subject_var = tk.StringVar(value='Total')
        subject_combo = ttk.Combobox(
            control_frame,
            textvariable=self.bar_subject_var,
            values=[
                ('Total', '总平均分'),
                ('Math', '数学'),
                ('C', 'C语言'),
                ('Java', 'Java')
            ],
            font=('微软雅黑', 11),
            width=15,
            state='readonly'
        )
        subject_combo.pack(side='left', padx=(0, 20))
        
        tk.Button(
            control_frame,
            text='生成图表',
            font=('微软雅黑', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=self._update_bar_chart
        ).pack(side='left')
        
        self.bar_chart_frame = tk.Frame(bar_frame, bg='#ffffff')
        self.bar_chart_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
    
    def _create_box_plot_tab(self):
        box_frame = tk.Frame(self.notebook, bg='#f0f5ff')
        self.notebook.add(box_frame, text='📦 分布箱线图')
        
        info_label = tk.Label(
            box_frame,
            text='箱线图说明：箱子表示中间50%的数据，线表示数据范围，可直观看出哪个班分布更分散',
            font=('微软雅黑', 10),
            bg='#e8f4fc',
            fg='#2c3e50',
            pady=10
        )
        info_label.pack(fill='x', padx=20, pady=15)
        
        self.box_chart_frame = tk.Frame(box_frame, bg='#ffffff')
        self.box_chart_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
    
    def _create_distribution_tab(self):
        dist_frame = tk.Frame(self.notebook, bg='#f0f5ff')
        self.notebook.add(dist_frame, text='📈 分数段分布')
        
        control_frame = tk.Frame(dist_frame, bg='#f0f5ff')
        control_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            control_frame,
            text='选择班级:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 10))
        
        self.dist_class_var = tk.StringVar(value='全部班级')
        self.dist_class_combo = ttk.Combobox(
            control_frame,
            textvariable=self.dist_class_var,
            font=('微软雅黑', 11),
            width=18,
            state='readonly'
        )
        self.dist_class_combo.pack(side='left', padx=(0, 20))
        
        tk.Button(
            control_frame,
            text='生成图表',
            font=('微软雅黑', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=self._update_distribution_chart
        ).pack(side='left')
        
        self.dist_chart_frame = tk.Frame(dist_frame, bg='#ffffff')
        self.dist_chart_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
    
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
        
        self.class_data = []
        self.all_class_names = list(all_stats.keys())
        
        for class_name, stats in all_stats.items():
            math_stats = stats.get('Math', {})
            c_stats = stats.get('C', {})
            java_stats = stats.get('Java', {})
            avg_stats = stats.get('平均分', {})
            
            self.class_data.append({
                'name': class_name,
                'count': stats.get('学生人数', 0),
                'math_avg': math_stats.get('平均分', 0),
                'c_avg': c_stats.get('平均分', 0),
                'java_avg': java_stats.get('平均分', 0),
                'total_avg': avg_stats.get('平均分', 0),
                'stats': stats
            })
        
        self.class_data.sort(key=lambda x: x['total_avg'], reverse=True)
        
        self._update_overview_table()
        
        if MATPLOTLIB_AVAILABLE:
            self._update_class_combos()
            self._update_bar_chart()
            self._update_box_plot()
            self._update_distribution_chart()
    
    def _update_overview_table(self):
        for item in self.comparison_tree.get_children():
            self.comparison_tree.delete(item)
        
        for i, data in enumerate(self.class_data):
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
        for i, data in enumerate(self.class_data):
            medal = medals[i] if i < 3 else f"  {i+1}."
            ranking_text += (
                f"{medal} {data['name']:15} - 总平均分: {data['total_avg']:>5.1f}分 "
                f"(数学:{data['math_avg']:.1f}, C:{data['c_avg']:.1f}, Java:{data['java_avg']:.1f})\n"
            )
        
        self.ranking_text.delete('1.0', 'end')
        self.ranking_text.insert('end', ranking_text)
        
        self._generate_detail_report()
    
    def _update_class_combos(self):
        class_names = ['全部班级'] + [d['name'] for d in self.class_data]
        self.dist_class_combo['values'] = class_names
        if class_names:
            self.dist_class_var.set(class_names[0])
    
    def _update_bar_chart(self):
        if not MATPLOTLIB_AVAILABLE or not self.class_data:
            return
        
        for widget in self.bar_chart_frame.winfo_children():
            widget.destroy()
        
        subject_key = self.bar_subject_var.get()
        
        subject_map = {
            'Total': ('total_avg', '总平均分'),
            'Math': ('math_avg', '数学'),
            'C': ('c_avg', 'C语言'),
            'Java': ('java_avg', 'Java')
        }
        
        data_key, subject_name = subject_map.get(subject_key, ('total_avg', '总平均分'))
        
        class_names = [d['name'] for d in self.class_data]
        scores = [d[data_key] for d in self.class_data]
        
        fig = Figure(figsize=(10, 6), dpi=100)
        ax = fig.add_subplot(111)
        
        colors = plt.cm.Set3(np.linspace(0, 1, len(class_names)))
        bars = ax.bar(class_names, scores, color=colors, edgecolor='black', alpha=0.8)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                   f'{height:.1f}',
                   ha='center', va='bottom', fontsize=10)
        
        ax.set_xlabel('班级', fontsize=12)
        ax.set_ylabel('平均分', fontsize=12)
        ax.set_title(f'各班级{subject_name}平均分对比', fontsize=14, fontweight='bold')
        ax.set_ylim(0, 105)
        ax.grid(axis='y', alpha=0.3)
        plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, master=self.bar_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill='both')
    
    def _update_box_plot(self):
        if not MATPLOTLIB_AVAILABLE:
            return
        
        for widget in self.box_chart_frame.winfo_children():
            widget.destroy()
        
        all_class_scores = {}
        all_classes = data_manager.get_all_classes()
        
        for class_name in all_classes:
            managed_classes = data_manager.get_managed_classes() if self.is_teacher else []
            if self.is_teacher and managed_classes and class_name not in managed_classes:
                continue
            
            df = data_manager.get_all_students(class_name)
            if not df.empty:
                all_class_scores[class_name] = {
                    'Math': df['Math'].tolist(),
                    'C': df['C'].tolist(),
                    'Java': df['Java'].tolist(),
                    'Total': df['总分'].tolist()
                }
        
        if not all_class_scores:
            return
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 8), dpi=100)
        fig.suptitle('各班级成绩分布箱线图 (箱子越短表示分布越集中)', fontsize=14, fontweight='bold')
        
        subjects = [
            ('Math', '数学', axes[0, 0]),
            ('C', 'C语言', axes[0, 1]),
            ('Java', 'Java', axes[1, 0]),
            ('Total', '总分', axes[1, 1])
        ]
        
        class_names = list(all_class_scores.keys())
        
        for subj_key, subj_name, ax in subjects:
            data_to_plot = [all_class_scores[cn][subj_key] for cn in class_names]
            
            bp = ax.boxplot(data_to_plot, patch_artist=True, labels=class_names)
            
            colors = plt.cm.Set3(np.linspace(0, 1, len(class_names)))
            for patch, color in zip(bp['boxes'], colors):
                patch.set_facecolor(color)
                patch.set_alpha(0.7)
            
            ax.set_title(subj_name, fontsize=12, fontweight='bold')
            ax.set_ylabel('分数', fontsize=10)
            ax.grid(axis='y', alpha=0.3)
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, master=self.box_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill='both')
    
    def _update_distribution_chart(self):
        if not MATPLOTLIB_AVAILABLE:
            return
        
        for widget in self.dist_chart_frame.winfo_children():
            widget.destroy()
        
        selected_class = self.dist_class_var.get()
        
        if selected_class == '全部班级':
            df = data_manager.get_all_students()
            title = '全年级分数段分布'
        else:
            df = data_manager.get_all_students(selected_class)
            title = f'{selected_class} 分数段分布'
        
        if df.empty:
            return
        
        fig, axes = plt.subplots(1, 3, figsize=(14, 5), dpi=100)
        fig.suptitle(title, fontsize=14, fontweight='bold')
        
        bins = [0, 60, 70, 80, 90, 101]
        bin_labels = ['不及格', '及格', '中等', '良好', '优秀']
        
        subjects = [
            ('Math', '数学'),
            ('C', 'C语言'),
            ('Java', 'Java')
        ]
        
        colors = ['#e74c3c', '#f39c12', '#3498db', '#27ae60', '#9b59b6']
        
        for i, (subj_key, subj_name) in enumerate(subjects):
            ax = axes[i]
            scores = df[subj_key].tolist()
            
            hist, _ = np.histogram(scores, bins=bins)
            
            bars = ax.bar(bin_labels, hist, color=colors, edgecolor='black', alpha=0.8)
            
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                       f'{int(height)}人',
                       ha='center', va='bottom', fontsize=10)
            
            ax.set_title(subj_name, fontsize=12, fontweight='bold')
            ax.set_ylabel('人数', fontsize=10)
            ax.grid(axis='y', alpha=0.3)
            ax.set_ylim(0, max(hist) * 1.2 if max(hist) > 0 else 10)
        
        fig.tight_layout()
        
        canvas = FigureCanvasTkAgg(fig, master=self.dist_chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(expand=True, fill='both')
    
    def _generate_detail_report(self):
        report = "=" * 90 + "\n"
        report += "                              班级成绩详细分析报告\n"
        report += "=" * 90 + "\n\n"
        
        if len(self.class_data) >= 2:
            best_class = self.class_data[0]
            worst_class = self.class_data[-1]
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
            scores = [d[subj_key] for d in self.class_data]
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
        report += "  • 箱线图可直观展示各班级内部的成绩分布情况\n"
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
