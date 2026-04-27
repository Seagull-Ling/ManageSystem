'''
@coding=UTF-8
@time:2026-04
@ui:Login
'''

import tkinter as tk
from tkinter import ttk, messagebox
import time
from PIL import Image, ImageDraw, ImageFont, ImageTk, ImageFilter
import random
import string
import os
import sys

lib_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'lib')
sys.path.insert(0, os.path.dirname(__file__))

from data_manager import data_manager

GENE_CODE_PATH = os.path.join(lib_path, 'gene_code.png')
GENE_NUMBER = 4

class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title('学生信息管理系统 - 登录')
        self.root.geometry('500x600+400+200')
        self.root['bg'] = '#f0f5ff'
        self.root.resizable(False, False)
        
        self.gene_code_value = ''
        self.verify_image = None
        self.verify_photo = None
        
        self._create_widgets()
        self._generate_captcha()
        self._start_clock()
        
        self.root.mainloop()
    
    def _create_widgets(self):
        main_frame = tk.Frame(self.root, bg='#f0f5ff')
        main_frame.pack(expand=True, fill='both', padx=40, pady=30)
        
        title_label = tk.Label(
            main_frame, 
            text='学生信息管理系统', 
            font=('微软雅黑', 24, 'bold'),
            bg='#f0f5ff',
            fg='#2c3e50'
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = tk.Label(
            main_frame,
            text='Student Information Management System',
            font=('微软雅黑', 10),
            bg='#f0f5ff',
            fg='#7f8c8d'
        )
        subtitle_label.pack(pady=(0, 30))
        
        self.time_label = tk.Label(
            main_frame,
            text='',
            font=('微软雅黑', 11),
            bg='#f0f5ff',
            fg='#34495e'
        )
        self.time_label.pack(pady=(0, 20))
        
        form_frame = tk.Frame(main_frame, bg='#f0f5ff')
        form_frame.pack(fill='x')
        
        tk.Label(
            form_frame,
            text='用户名:',
            font=('微软雅黑', 12),
            bg='#f0f5ff',
            fg='#2c3e50'
        ).grid(row=0, column=0, sticky='e', pady=12, padx=(0, 10))
        
        self.username_var = tk.StringVar()
        self.username_entry = ttk.Entry(
            form_frame,
            textvariable=self.username_var,
            font=('微软雅黑', 12),
            width=25
        )
        self.username_entry.grid(row=0, column=1, pady=12, sticky='w')
        self.username_entry.insert(0, 'admin')
        
        tk.Label(
            form_frame,
            text='密   码:',
            font=('微软雅黑', 12),
            bg='#f0f5ff',
            fg='#2c3e50'
        ).grid(row=1, column=0, sticky='e', pady=12, padx=(0, 10))
        
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(
            form_frame,
            textvariable=self.password_var,
            font=('微软雅黑', 12),
            show='●',
            width=25
        )
        self.password_entry.grid(row=1, column=1, pady=12, sticky='w')
        self.password_entry.insert(0, 'admin123')
        
        tk.Label(
            form_frame,
            text='验证码:',
            font=('微软雅黑', 12),
            bg='#f0f5ff',
            fg='#2c3e50'
        ).grid(row=2, column=0, sticky='e', pady=12, padx=(0, 10))
        
        self.verify_var = tk.StringVar()
        self.verify_entry = ttk.Entry(
            form_frame,
            textvariable=self.verify_var,
            font=('微软雅黑', 12),
            width=12
        )
        self.verify_entry.grid(row=2, column=1, pady=12, sticky='w')
        
        self.verify_label = tk.Label(
            form_frame,
            bg='#ffffff',
            cursor='hand2',
            relief='solid',
            borderwidth=1
        )
        self.verify_label.grid(row=2, column=1, pady=12, padx=(120, 0), sticky='w')
        self.verify_label.bind('<Button-1>', lambda e: self._refresh_captcha())
        
        refresh_btn = ttk.Button(
            form_frame,
            text='更换验证码',
            command=self._refresh_captcha,
            width=12
        )
        refresh_btn.grid(row=3, column=1, pady=5, sticky='w')
        
        btn_frame = tk.Frame(main_frame, bg='#f0f5ff')
        btn_frame.pack(pady=30)
        
        login_btn = tk.Button(
            btn_frame,
            text='登 录',
            font=('微软雅黑', 14, 'bold'),
            bg='#3498db',
            fg='white',
            activebackground='#2980b9',
            activeforeground='white',
            relief='flat',
            width=15,
            height=1,
            cursor='hand2',
            command=self._do_login
        )
        login_btn.pack(side='left', padx=10)
        
        reset_btn = tk.Button(
            btn_frame,
            text='重 置',
            font=('微软雅黑', 14),
            bg='#95a5a6',
            fg='white',
            activebackground='#7f8c8d',
            activeforeground='white',
            relief='flat',
            width=15,
            height=1,
            cursor='hand2',
            command=self._do_reset
        )
        reset_btn.pack(side='left', padx=10)
        
        tip_frame = tk.Frame(main_frame, bg='#f0f5ff')
        tip_frame.pack(pady=10)
        
        tip_text = '''测试账号：
管理员: admin / admin123
老师: teacher1 / 123456
学生: 2024001 / 2024001'''
        
        tk.Label(
            tip_frame,
            text=tip_text,
            font=('微软雅黑', 9),
            bg='#f0f5ff',
            fg='#7f8c8d',
            justify='left'
        ).pack()
        
        self.root.bind('<Return>', lambda e: self._do_login())
    
    def _start_clock(self):
        def update():
            time_str = time.strftime('%Y-%m-%d %H:%M:%S')
            self.time_label.configure(text=time_str)
            self.root.after(1000, update)
        update()
    
    def _generate_captcha(self):
        font_paths = [
            'C:\\Windows\\Fonts\\arial.ttf',
            'C:\\Windows\\Fonts\\TIMESBD.TTF',
            'C:\\Windows\\Fonts\\simhei.ttf',
        ]
        
        font_path = None
        for fp in font_paths:
            if os.path.exists(fp):
                font_path = fp
                break
        
        if font_path is None:
            font_path = 'C:\\Windows\\Fonts\\arial.ttf'
        
        size = (120, 40)
        bgcolor = '#e8f4fc'
        fontcolor = (25, 25, 112)
        
        width, height = size
        image = Image.new('RGBA', (width, height), bgcolor)
        
        try:
            font = ImageFont.truetype(font_path, 28)
        except:
            font = ImageFont.load_default()
        
        draw = ImageDraw.Draw(image)
        
        source = list(string.ascii_uppercase + string.digits)
        self.gene_code_value = ''.join(random.sample(source, GENE_NUMBER))
        
        for i, char in enumerate(self.gene_code_value):
            x = 15 + i * 25
            y = random.randint(2, 8)
            draw.text((x, y), char, font=font, fill=fontcolor)
        
        for _ in range(3):
            x1 = random.randint(0, width)
            y1 = random.randint(0, height)
            x2 = random.randint(0, width)
            y2 = random.randint(0, height)
            draw.line([(x1, y1), (x2, y2)], fill=(100, 149, 237), width=1)
        
        for _ in range(50):
            x = random.randint(0, width)
            y = random.randint(0, height)
            draw.point((x, y), fill=(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)))
        
        image = image.filter(ImageFilter.EDGE_ENHANCE_MORE)
        
        os.makedirs(os.path.dirname(GENE_CODE_PATH), exist_ok=True)
        image.save(GENE_CODE_PATH)
        
        self._update_captcha_display()
    
    def _update_captcha_display(self):
        try:
            self.verify_image = Image.open(GENE_CODE_PATH)
            self.verify_photo = ImageTk.PhotoImage(self.verify_image)
            self.verify_label.configure(image=self.verify_photo)
            self.root.update_idletasks()
        except Exception as e:
            print(f"验证码显示错误: {e}")
    
    def _refresh_captcha(self):
        self._generate_captcha()
        self.verify_var.set('')
    
    def _do_login(self):
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        verify_input = self.verify_var.get().strip().upper()
        
        if not username or not password:
            messagebox.showwarning('警告', '用户名和密码不能为空！')
            return
        
        if not verify_input:
            messagebox.showwarning('警告', '请输入验证码！')
            return
        
        if verify_input != self.gene_code_value:
            messagebox.showwarning('警告', '验证码输入错误！')
            self._refresh_captcha()
            return
        
        user = data_manager.verify_user(username, password)
        
        if user:
            messagebox.showinfo('提示', f'登录成功！\n欢迎您，{user["Name"]} ({user["Role"]})')
            self.root.destroy()
            self._open_home(user['Role'])
        else:
            messagebox.showwarning('警告', '用户名或密码错误！')
            self._refresh_captcha()
    
    def _open_home(self, role):
        if role == '管理员':
            from HomeAdmin import AdminHome
            AdminHome()
        elif role == '老师':
            from HomeTeacher import TeacherHome
            TeacherHome()
        elif role == '学生':
            from HomeStudent import StudentHome
            StudentHome()
    
    def _do_reset(self):
        self.username_var.set('')
        self.password_var.set('')
        self.verify_var.set('')
        self._refresh_captcha()

def Login():
    LoginWindow()

if __name__ == '__main__':
    Login()
