'''
@coding=UTF-8
@time:2026-04
@ui:User Manager
'''

import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

class UserManagerWindow:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title('学生信息管理系统 - 用户账号管理')
        self.root.geometry('1000x700+200+100')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(True, True)
        
        self._create_widgets()
        self._load_users()
        
        self.root.grab_set()
        self.root.mainloop()
    
    def _create_widgets(self):
        header_frame = tk.Frame(self.root, bg='#f0f5ff')
        header_frame.pack(fill='x', padx=20, pady=15)
        
        tk.Label(
            header_frame,
            text='👤 用户账号管理',
            font=('微软雅黑', 16, 'bold'),
            bg='#f0f5ff',
            fg='#2c3e50'
        ).pack(side='left')
        
        btn_style = {
            'font': ('微软雅黑', 10, 'bold'),
            'fg': 'white',
            'relief': 'flat',
            'width': 10,
            'cursor': 'hand2'
        }
        
        tk.Button(
            header_frame,
            text='➕ 添加用户',
            bg='#27ae60',
            command=self._show_add_dialog,
            **btn_style
        ).pack(side='right', padx=5)
        
        tk.Button(
            header_frame,
            text='🔄 刷新',
            bg='#3498db',
            command=self._load_users,
            **btn_style
        ).pack(side='right', padx=5)
        
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=20, pady=(0, 20))
        
        columns = ['Username', 'Name', 'Role', 'ManagedClasses', 'Password']
        column_names = ['用户名', '姓名', '角色', '管理班级', '密码']
        
        tree_frame = tk.Frame(main_frame)
        tree_frame.pack(expand=True, fill='both')
        
        y_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical')
        x_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal')
        
        self.user_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show='headings',
            yscrollcommand=y_scrollbar.set,
            xscrollcommand=x_scrollbar.set
        )
        
        y_scrollbar.config(command=self.user_tree.yview)
        x_scrollbar.config(command=self.user_tree.xview)
        
        for col, name in zip(columns, column_names):
            self.user_tree.heading(col, text=name)
            self.user_tree.column(col, width=120, anchor='center')
        
        self.user_tree.column('ManagedClasses', width=200)
        
        y_scrollbar.pack(side='right', fill='y')
        x_scrollbar.pack(side='bottom', fill='x')
        self.user_tree.pack(expand=True, fill='both')
        
        action_frame = tk.Frame(main_frame, bg='#f0f5ff')
        action_frame.pack(fill='x', pady=10)
        
        tk.Button(
            action_frame,
            text='✏️ 编辑选中用户',
            font=('微软雅黑', 10, 'bold'),
            bg='#f39c12',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._edit_selected_user
        ).pack(side='left', padx=5)
        
        tk.Button(
            action_frame,
            text='🗑️ 删除选中用户',
            font=('微软雅黑', 10, 'bold'),
            bg='#e74c3c',
            fg='white',
            relief='flat',
            width=15,
            cursor='hand2',
            command=self._delete_selected_user
        ).pack(side='left', padx=5)
        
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
    
    def _load_users(self):
        for item in self.user_tree.get_children():
            self.user_tree.delete(item)
        
        df = data_manager.get_all_users()
        
        if df.empty:
            return
        
        for _, row in df.iterrows():
            managed_classes = row.get('ManagedClasses', '')
            if managed_classes is None:
                managed_classes = ''
            
            values = (
                row.get('Username', ''),
                row.get('Name', ''),
                row.get('Role', ''),
                str(managed_classes),
                row.get('Password', '')
            )
            self.user_tree.insert('', 'end', values=values)
    
    def _show_add_dialog(self):
        self._show_user_dialog(is_edit=False)
    
    def _edit_selected_user(self):
        selection = self.user_tree.selection()
        if not selection:
            messagebox.showwarning('警告', '请先选择一个用户！')
            return
        
        item_id = selection[0]
        values = self.user_tree.item(item_id, 'values')
        
        self._show_user_dialog(
            is_edit=True,
            original_username=values[0],
            name=values[1],
            role=values[2],
            managed_classes=values[3],
            password=values[4]
        )
    
    def _show_user_dialog(self, is_edit=False, original_username='', name='', role='学生', managed_classes='', password=''):
        dialog = tk.Toplevel()
        dialog.title('编辑用户' if is_edit else '添加用户')
        dialog.geometry('450x400+400+250')
        dialog['bg'] = '#f0f5ff'
        dialog.resizable(False, False)
        dialog.grab_set()
        
        frame = tk.Frame(dialog, bg='#f0f5ff', padx=30, pady=30)
        frame.pack(expand=True, fill='both')
        
        tk.Label(
            frame,
            text='编辑用户信息' if is_edit else '添加新用户',
            font=('微软雅黑', 14, 'bold'),
            bg='#f0f5ff',
            fg='#2c3e50'
        ).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        tk.Label(
            frame,
            text='用户名:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).grid(row=1, column=0, sticky='e', pady=10, padx=5)
        
        username_var = tk.StringVar(value=original_username)
        username_entry = ttk.Entry(
            frame,
            textvariable=username_var,
            font=('微软雅黑', 11),
            width=25,
            state='readonly' if is_edit else 'normal'
        )
        username_entry.grid(row=1, column=1, pady=10, sticky='w')
        
        tk.Label(
            frame,
            text='姓名:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).grid(row=2, column=0, sticky='e', pady=10, padx=5)
        
        name_var = tk.StringVar(value=name)
        name_entry = ttk.Entry(
            frame,
            textvariable=name_var,
            font=('微软雅黑', 11),
            width=25
        )
        name_entry.grid(row=2, column=1, pady=10, sticky='w')
        
        tk.Label(
            frame,
            text='密码:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).grid(row=3, column=0, sticky='e', pady=10, padx=5)
        
        password_var = tk.StringVar(value=password)
        password_entry = ttk.Entry(
            frame,
            textvariable=password_var,
            font=('微软雅黑', 11),
            width=25
        )
        password_entry.grid(row=3, column=1, pady=10, sticky='w')
        
        tk.Label(
            frame,
            text='角色:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).grid(row=4, column=0, sticky='e', pady=10, padx=5)
        
        role_var = tk.StringVar(value=role)
        role_combo = ttk.Combobox(
            frame,
            textvariable=role_var,
            values=['管理员', '老师', '学生'],
            font=('微软雅黑', 11),
            width=23,
            state='readonly'
        )
        role_combo.grid(row=4, column=1, pady=10, sticky='w')
        
        tk.Label(
            frame,
            text='管理班级:',
            font=('微软雅黑', 11),
            bg='#f0f5ff'
        ).grid(row=5, column=0, sticky='e', pady=10, padx=5)
        
        managed_classes_var = tk.StringVar(value=managed_classes)
        managed_classes_entry = ttk.Entry(
            frame,
            textvariable=managed_classes_var,
            font=('微软雅黑', 11),
            width=25
        )
        managed_classes_entry.grid(row=5, column=1, pady=10, sticky='w')
        
        hint_label = tk.Label(
            frame,
            text='(多个班级用逗号分隔，如: 计算机1班,计算机2班)',
            font=('微软雅黑', 9),
            bg='#f0f5ff',
            fg='#7f8c8d'
        )
        hint_label.grid(row=6, column=0, columnspan=2, pady=(0, 20))
        
        btn_frame = tk.Frame(frame, bg='#f0f5ff')
        btn_frame.grid(row=7, column=0, columnspan=2, pady=10)
        
        def save_user():
            uname = username_var.get().strip()
            pwd = password_var.get().strip()
            r = role_var.get()
            n = name_var.get().strip()
            mc = managed_classes_var.get().strip()
            
            if not uname:
                messagebox.showwarning('警告', '用户名不能为空！', parent=dialog)
                return
            
            if not pwd:
                messagebox.showwarning('警告', '密码不能为空！', parent=dialog)
                return
            
            if r == '学生':
                try:
                    int(uname)
                except ValueError:
                    messagebox.showwarning('警告', '学生账号的用户名必须是数字学号！', parent=dialog)
                    return
            
            if is_edit:
                update_data = {
                    'Password': pwd,
                    'Name': n,
                    'Role': r,
                    'ManagedClasses': mc
                }
                if data_manager.update_user(uname, update_data):
                    messagebox.showinfo('成功', '用户信息更新成功！', parent=dialog)
                    dialog.destroy()
                    self._load_users()
                else:
                    messagebox.showerror('错误', '更新失败！', parent=dialog)
            else:
                if data_manager.add_user(uname, pwd, r, n, mc):
                    messagebox.showinfo('成功', '用户添加成功！', parent=dialog)
                    dialog.destroy()
                    self._load_users()
                else:
                    messagebox.showwarning('警告', '用户名已存在！', parent=dialog)
        
        tk.Button(
            btn_frame,
            text='保存',
            font=('微软雅黑', 11, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=save_user
        ).pack(side='left', padx=10)
        
        tk.Button(
            btn_frame,
            text='取消',
            font=('微软雅黑', 11),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            width=10,
            cursor='hand2',
            command=dialog.destroy
        ).pack(side='left', padx=10)
        
        dialog.mainloop()
    
    def _delete_selected_user(self):
        selection = self.user_tree.selection()
        if not selection:
            messagebox.showwarning('警告', '请先选择一个用户！')
            return
        
        item_id = selection[0]
        values = self.user_tree.item(item_id, 'values')
        username = values[0]
        name = values[1]
        role = values[2]
        
        result = messagebox.askyesno(
            '确认删除',
            f'确定要删除以下用户吗？\n\n'
            f'用户名: {username}\n'
            f'姓名: {name}\n'
            f'角色: {role}\n\n'
            f'此操作不可撤销！'
        )
        
        if result:
            if data_manager.delete_user(username):
                messagebox.showinfo('成功', '用户删除成功！')
                self._load_users()
            else:
                messagebox.showerror('错误', '删除失败！')
    
    def _return(self):
        self.root.grab_release()
        self.root.destroy()

def UserManagerWindowFunc():
    UserManagerWindow()

if __name__ == '__main__':
    root = tk.Tk()
    root.withdraw()
    UserManagerWindow()
