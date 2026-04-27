'''
@coding=UTF-8
@time:2026-04
@ui:Score Manager
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class ScoreManagerWindow:
    def __init__(self, is_teacher=False):
        self.is_teacher = is_teacher
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 成绩录入管理')
        self.root.geometry('1100x750+200+100')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self.current_mode = 'single'
        self.score_entries = {}
        
        self._create_widgets()
        self._update_class_list()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        mode_frame = tk.Frame(self.root, bg='#f0f5ff')
        mode_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            mode_frame,
            text='操作模式:',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 20))
        
        self.mode_var = tk.StringVar(value='single')
        
        tk.Radiobutton(
            mode_frame,
            text='单个学生修改',
            variable=self.mode_var,
            value='single',
            font=('微软雅黑', 11),
            bg='#f0f5ff',
            command=self._switch_mode
        ).pack(side='left', padx=10)
        
        tk.Radiobutton(
            mode_frame,
            text='班级批量录入',
            variable=self.mode_var,
            value='batch',
            font=('微软雅黑', 11),
            bg='#f0f5ff',
            command=self._switch_mode
        ).pack(side='left', padx=10)
        
        self.single_frame = tk.Frame(self.root, bg='#f0f5ff')
        self.single_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self._create_single_mode_widgets()
        
        self.batch_frame = tk.Frame(self.root, bg='#f0f5ff')
        self._create_batch_mode_widgets()
    
    def _create_single_mode_widgets(self):
        search_frame = tk.LabelFrame(
            self.single_frame,
            text='查找学生',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        search_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(
            search_frame,
            text='学号:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).grid(row=0, column=0, padx=5, pady=10)
        
        self.search_id_var = tk.StringVar()
        self.search_id_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_id_var,
            font=('微软雅黑', 11),
            width=20
        )
        self.search_id_entry.grid(row=0, column=1, padx=5, pady=10)
        
        tk.Button(
            search_frame,
            text='🔍 查找',
            font=('微软雅黑', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=self._search_student
        ).grid(row=0, column=2, padx=10, pady=10)
        
        info_frame = tk.LabelFrame(
            self.single_frame,
            text='学生信息',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        info_frame.pack(fill='x', pady=(0, 15))
        
        labels = ['学号:', '姓名:', '性别:', '年龄:', '班级:']
        self.info_labels = {}
        
        for i, label_text in enumerate(labels):
            tk.Label(
                info_frame,
                text=label_text,
                font=('微软雅黑', 11),
                bg='#f0f5ff'
            ).grid(row=0, column=i*2, padx=10, pady=10)
            
            self.info_labels[label_text] = tk.Label(
                info_frame,
                text='--',
                font=('微软雅黑', 11, 'bold'),
                bg='#ffffff',
                width=10,
                relief='solid',
                borderwidth=1
            )
            self.info_labels[label_text].grid(row=0, column=i*2+1, padx=5, pady=10)
        
        score_frame = tk.LabelFrame(
            self.single_frame,
            text='成绩录入 (支持小数，保留1位)',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        score_frame.pack(fill='x', pady=(0, 15))
        
        subjects = [('数学', 'Math'), ('C语言', 'C'), ('Java', 'Java')]
        self.score_vars = {}
        
        for i, (subj_name, subj_key) in enumerate(subjects):
            tk.Label(
                score_frame,
                text=f'{subj_name}:',
                font=('微软雅黑', 11),
                bg='#f0f5ff'
            ).grid(row=0, column=i*3, padx=10, pady=15)
            
            self.score_vars[subj_key] = tk.StringVar(value='0.0')
            entry = ttk.Entry(
                score_frame,
                textvariable=self.score_vars[subj_key],
                font=('微软雅黑', 11),
                width=10
            )
            entry.grid(row=0, column=i*3+1, padx=5, pady=15)
            
            tk.Label(
                score_frame,
                text='分',
                font=('微软雅黑', 11),
                bg='#f0f5ff'
            ).grid(row=0, column=i*3+2, padx=(0, 20), pady=15)
        
        btn_frame = tk.Frame(self.single_frame, bg='#f0f5ff')
        btn_frame.pack(fill='x', pady=20)
        
        tk.Button(
            btn_frame,
            text='💾 保存修改',
            font=('微软雅黑', 11, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._save_single_score
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='🔄 重置',
            font=('微软雅黑', 11),
            bg='#f39c12',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._reset_single
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='返回',
            font=('微软雅黑', 11),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._return
        ).pack(side='right', padx=10)
    
    def _create_batch_mode_widgets(self):
        select_frame = tk.LabelFrame(
            self.batch_frame,
            text='选择班级',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        
        tk.Label(
            select_frame,
            text='班级:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).pack(side='left', padx=(0, 10))
        
        self.batch_class_var = tk.StringVar()
        self.batch_class_combo = ttk.Combobox(
            select_frame,
            textvariable=self.batch_class_var,
            font=('微软雅黑', 11),
            width=18,
            state='readonly'
        )
        self.batch_class_combo.pack(side='left', padx=(0, 20))
        
        tk.Button(
            select_frame,
            text='加载学生列表',
            font=('微软雅黑', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._load_batch_students
        ).pack(side='left', padx=10)
        
        tree_frame = tk.Frame(self.batch_frame)
        
        columns = ['ID', 'Name', 'Math', 'C', 'Java']
        column_names = ['学号', '姓名', '数学', 'C语言', 'Java']
        
        y_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical')
        
        self.batch_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show='headings',
            yscrollcommand=y_scrollbar.set,
            height=15
        )
        
        y_scrollbar.config(command=self.batch_tree.yview)
        
        for col, name in zip(columns, column_names):
            self.batch_tree.heading(col, text=name)
            self.batch_tree.column(col, width=100, anchor='center')
        
        self.batch_tree.column('ID', width=120)
        self.batch_tree.column('Name', width=100)
        
        y_scrollbar.pack(side='right', fill='y')
        self.batch_tree.pack(expand=True, fill='both')
        
        edit_frame = tk.LabelFrame(
            self.batch_frame,
            text='编辑选中学生成绩',
            font=('微软雅黑', 11, 'bold'),
            bg='#f0f5ff',
            padx=15,
            pady=15
        )
        
        subjects = [('数学', 'Math'), ('C语言', 'C'), ('Java', 'Java')]
        self.batch_score_vars = {}
        
        for i, (subj_name, subj_key) in enumerate(subjects):
            tk.Label(
                edit_frame,
                text=f'{subj_name}:',
                font=('微软雅黑', 11),
                bg='#f0f5ff'
            ).grid(row=0, column=i*3, padx=10, pady=10)
            
            self.batch_score_vars[subj_key] = tk.StringVar(value='0.0')
            entry = ttk.Entry(
                edit_frame,
                textvariable=self.batch_score_vars[subj_key],
                font=('微软雅黑', 11),
                width=10
            )
            entry.grid(row=0, column=i*3+1, padx=5, pady=10)
            
            tk.Label(
                edit_frame,
                text='分',
                font=('微软雅黑', 11),
                bg='#f0f5ff'
            ).grid(row=0, column=i*3+2, padx=(0, 15), pady=10)
        
        btn_frame = tk.Frame(self.batch_frame, bg='#f0f5ff')
        
        tk.Button(
            btn_frame,
            text='✅ 更新当前学生',
            font=('微软雅黑', 10, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._update_batch_student
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='📋 填充到表格',
            font=('微软雅黑', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._fill_to_table
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='💾 保存全部修改',
            font=('微软雅黑', 10, 'bold'),
            bg='#e67e22',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._save_all_batch
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='返回',
            font=('微软雅黑', 10),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            width=12,
            cursor='hand2',
            command=self._return
        ).pack(side='right', padx=10)
        
        self.batch_tree.bind('<<TreeviewSelect>>', self._on_batch_select)
        
        select_frame.pack(fill='x', pady=(0, 10))
        tree_frame.pack(expand=True, fill='both', pady=(0, 10))
        edit_frame.pack(fill='x', pady=(0, 10))
        btn_frame.pack(fill='x', pady=(0, 10))
    
    def _switch_mode(self):
        mode = self.mode_var.get()
        if mode == 'single':
            self.batch_frame.pack_forget()
            self.single_frame.pack(fill='both', expand=True, padx=20, pady=10)
        else:
            self.single_frame.pack_forget()
            self.batch_frame.pack(fill='both', expand=True, padx=20, pady=10)
    
    def _update_class_list(self):
        classes = data_manager.get_managed_classes() if self.is_teacher else data_manager.get_all_classes()
        if hasattr(self, 'batch_class_combo'):
            self.batch_class_combo['values'] = classes
    
    def _search_student(self):
        student_id = self.search_id_var.get().strip()
        if not student_id:
            messagebox.showwarning('警告', '请输入学号！')
            return
        
        student = data_manager.get_student_by_id(student_id)
        if not student:
            messagebox.showwarning('警告', '未找到该学生！')
            return
        
        managed_classes = data_manager.get_managed_classes() if self.is_teacher else []
        if self.is_teacher and managed_classes:
            if student.get('Class') not in managed_classes:
                messagebox.showwarning('警告', '您没有权限修改该学生的成绩！')
                return
        
        self.current_student_id = student['ID']
        self.info_labels['学号:'].configure(text=str(student.get('ID', '--')))
        self.info_labels['姓名:'].configure(text=str(student.get('Name', '--')))
        self.info_labels['性别:'].configure(text=str(student.get('Sex', '--')))
        self.info_labels['年龄:'].configure(text=str(student.get('Age', '--')))
        self.info_labels['班级:'].configure(text=str(student.get('Class', '--')))
        
        self.score_vars['Math'].set(f"{student.get('Math', 0):.1f}")
        self.score_vars['C'].set(f"{student.get('C', 0):.1f}")
        self.score_vars['Java'].set(f"{student.get('Java', 0):.1f}")
    
    def _save_single_score(self):
        if not hasattr(self, 'current_student_id'):
            messagebox.showwarning('警告', '请先查找学生！')
            return
        
        try:
            math_score = round(float(self.score_vars['Math'].get()), 1)
            c_score = round(float(self.score_vars['C'].get()), 1)
            java_score = round(float(self.score_vars['Java'].get()), 1)
            
            for score in [math_score, c_score, java_score]:
                if score < 0 or score > 100:
                    raise ValueError('成绩必须在0-100之间')
            
            update_data = {
                'Math': math_score,
                'C': c_score,
                'Java': java_score
            }
            
            result = data_manager.update_student(self.current_student_id, update_data)
            if result:
                messagebox.showinfo('成功', '成绩保存成功！')
            else:
                messagebox.showerror('错误', '保存失败！')
        except ValueError as e:
            messagebox.showwarning('警告', f'请输入有效的成绩数字！\n{str(e)}')
    
    def _reset_single(self):
        self.search_id_var.set('')
        for label in self.info_labels.values():
            label.configure(text='--')
        for var in self.score_vars.values():
            var.set('0.0')
        if hasattr(self, 'current_student_id'):
            delattr(self, 'current_student_id')
    
    def _load_batch_students(self):
        class_name = self.batch_class_var.get()
        if not class_name:
            messagebox.showwarning('警告', '请先选择班级！')
            return
        
        for item in self.batch_tree.get_children():
            self.batch_tree.delete(item)
        
        df = data_manager.get_all_students(class_name)
        self.batch_students_data = {}
        
        if df.empty:
            messagebox.showinfo('提示', '该班级暂无学生数据！')
            return
        
        for _, row in df.iterrows():
            student_id = row['ID']
            values = (
                student_id,
                row.get('Name', ''),
                f"{row.get('Math', 0):.1f}",
                f"{row.get('C', 0):.1f}",
                f"{row.get('Java', 0):.1f}"
            )
            self.batch_tree.insert('', 'end', values=values, iid=str(student_id))
            
            self.batch_students_data[student_id] = {
                'Math': row.get('Math', 0),
                'C': row.get('C', 0),
                'Java': row.get('Java', 0)
            }
    
    def _on_batch_select(self, event):
        selection = self.batch_tree.selection()
        if not selection:
            return
        
        item_id = selection[0]
        values = self.batch_tree.item(item_id, 'values')
        
        try:
            student_id = int(values[0])
            if student_id in self.batch_students_data:
                data = self.batch_students_data[student_id]
                self.batch_score_vars['Math'].set(f"{data.get('Math', 0):.1f}")
                self.batch_score_vars['C'].set(f"{data.get('C', 0):.1f}")
                self.batch_score_vars['Java'].set(f"{data.get('Java', 0):.1f}")
                self.selected_batch_student_id = student_id
        except (ValueError, IndexError):
            pass
    
    def _update_batch_student(self):
        if not hasattr(self, 'selected_batch_student_id'):
            messagebox.showwarning('警告', '请先选择一个学生！')
            return
        
        try:
            math_score = round(float(self.batch_score_vars['Math'].get()), 1)
            c_score = round(float(self.batch_score_vars['C'].get()), 1)
            java_score = round(float(self.batch_score_vars['Java'].get()), 1)
            
            for score in [math_score, c_score, java_score]:
                if score < 0 or score > 100:
                    raise ValueError('成绩必须在0-100之间')
            
            student_id = self.selected_batch_student_id
            self.batch_students_data[student_id] = {
                'Math': math_score,
                'C': c_score,
                'Java': java_score
            }
            
            item_id = str(student_id)
            if self.batch_tree.exists(item_id):
                current_values = list(self.batch_tree.item(item_id, 'values'))
                current_values[2] = f"{math_score:.1f}"
                current_values[3] = f"{c_score:.1f}"
                current_values[4] = f"{java_score:.1f}"
                self.batch_tree.item(item_id, values=current_values)
            
            messagebox.showinfo('成功', '成绩已更新到临时列表！\n请点击"保存全部修改"永久保存。')
        except ValueError as e:
            messagebox.showwarning('警告', f'请输入有效的成绩数字！\n{str(e)}')
    
    def _fill_to_table(self):
        try:
            math_score = round(float(self.batch_score_vars['Math'].get()), 1)
            c_score = round(float(self.batch_score_vars['C'].get()), 1)
            java_score = round(float(self.batch_score_vars['Java'].get()), 1)
            
            for score in [math_score, c_score, java_score]:
                if score < 0 or score > 100:
                    raise ValueError('成绩必须在0-100之间')
            
            result = messagebox.askyesno(
                '确认',
                f'确定要将以下成绩填充到所有学生吗？\n'
                f'数学: {math_score}, C语言: {c_score}, Java: {java_score}'
            )
            
            if not result:
                return
            
            for student_id in self.batch_students_data:
                self.batch_students_data[student_id] = {
                    'Math': math_score,
                    'C': c_score,
                    'Java': java_score
                }
                
                item_id = str(student_id)
                if self.batch_tree.exists(item_id):
                    current_values = list(self.batch_tree.item(item_id, 'values'))
                    current_values[2] = f"{math_score:.1f}"
                    current_values[3] = f"{c_score:.1f}"
                    current_values[4] = f"{java_score:.1f}"
                    self.batch_tree.item(item_id, values=current_values)
            
            messagebox.showinfo('成功', '成绩已填充到所有学生！\n请点击"保存全部修改"永久保存。')
        except ValueError as e:
            messagebox.showwarning('警告', f'请输入有效的成绩数字！\n{str(e)}')
    
    def _save_all_batch(self):
        if not hasattr(self, 'batch_students_data') or not self.batch_students_data:
            messagebox.showwarning('警告', '没有需要保存的数据！')
            return
        
        result = messagebox.askyesno(
            '确认',
            f'确定要保存 {len(self.batch_students_data)} 个学生的成绩吗？'
        )
        
        if not result:
            return
        
        success_count = 0
        fail_count = 0
        
        for student_id, scores in self.batch_students_data.items():
            update_data = {
                'Math': scores['Math'],
                'C': scores['C'],
                'Java': scores['Java']
            }
            
            if data_manager.update_student(student_id, update_data):
                success_count += 1
            else:
                fail_count += 1
        
        messagebox.showinfo(
            '完成',
            f'保存完成！\n成功: {success_count} 条\n失败: {fail_count} 条'
        )
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def ScoreManagerWindowFunc(is_teacher=False):
    ScoreManagerWindow(is_teacher)

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    ScoreManagerWindow()
