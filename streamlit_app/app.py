'''
@coding=UTF-8
@auther:Student Management System
@time:2026-04
@ui:Main Streamlit Application
'''

import streamlit as st
import pandas as pd
import base64
from io import BytesIO
from datetime import datetime
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))

from utils.captcha import (
    init_captcha, refresh_captcha, verify_captcha,
    st as captcha_st
)
from utils.data_manager import (
    load_data, save_data, authenticate,
    get_all_students, get_student_by_id, get_student_by_index,
    search_students, update_student_score, export_to_excel,
    COLUMNS, ROOT_USER
)

PAGE_CONFIG = {
    "page_title": "学生管理系统",
    "page_icon": "📚",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

def set_page_style():
    st.markdown("""
    <style>
    .main {
        background-color: #f0f8ff;
    }
    .stButton>button {
        background-color: #1e90ff;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 10px 24px;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #0066cc;
        color: white;
    }
    .stTextInput>div>div>input {
        background-color: #f8f9fa;
        border: 1px solid #ced4da;
        border-radius: 5px;
    }
    .stSelectbox>div>div>div {
        background-color: #f8f9fa;
    }
    .header-text {
        color: #1e90ff;
        font-size: 32px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 20px;
    }
    .subheader-text {
        color: #4169e1;
        font-size: 20px;
        font-weight: bold;
        margin-bottom: 15px;
    }
    .info-box {
        background-color: #e6f2ff;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #1e90ff;
    }
    .success-box {
        background-color: #e8f5e9;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #4caf50;
    }
    .warning-box {
        background-color: #fff3e0;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #ff9800;
    }
    .error-box {
        background-color: #ffebee;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #f44336;
    }
    .sidebar .sidebar-content {
        background-color: #1e90ff;
    }
    .css-1d391kg {
        padding-top: 3.5rem;
    }
    div[data-testid="stSidebarNav"] {
        background-color: #e6f2ff;
    }
    </style>
    """, unsafe_allow_html=True)

def init_session():
    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'user' not in st.session_state:
        st.session_state.user = None
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'login'
    if 'captcha_refresh' not in st.session_state:
        st.session_state.captcha_refresh = 0
    init_captcha()

def get_table_download_link(df, filename="students.xlsx"):
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='学生信息')
    output.seek(0)
    b64 = base64.b64encode(output.read()).decode()
    href = f'<a href="data:application/vnd.openxmlformats-officedocument.spreadsheetml.sheet;base64,{b64}" download="{filename}">下载Excel文件</a>'
    return href

def login_page():
    set_page_style()
    
    st.markdown("""
    <div style="display: flex; justify-content: center;">
        <div style="width: 400px; padding: 20px;">
    """, unsafe_allow_html=True)
    
    st.markdown('<p class="header-text">📚 学生管理系统</p>', unsafe_allow_html=True)
    st.markdown('<p class="subheader-text" style="text-align: center;">用户登录</p>', unsafe_allow_html=True)
    
    username = st.text_input("用户名", placeholder="请输入用户名", key="login_username")
    password = st.text_input("密码", type="password", placeholder="请输入密码", key="login_password")
    captcha_input = st.text_input("验证码", placeholder="请输入验证码", key="login_captcha")
    
    st.image(st.session_state.captcha_image, caption="验证码", use_column_width=True)
    
    st.markdown("""
    <div style="display: flex; gap: 10px; margin-top: 10px;">
    """, unsafe_allow_html=True)
    
    if st.button("🔄 刷新验证码", use_container_width=True, key="refresh_captcha"):
        refresh_captcha()
        st.rerun()
    
    login_btn = st.button("登录", use_container_width=True, key="login_btn")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    if login_btn:
        if not username or not password:
            st.error("请输入用户名和密码！")
        elif not captcha_input:
            st.error("请输入验证码！")
        else:
            if verify_captcha(captcha_input, st.session_state.captcha_code):
                user = authenticate(username, password)
                if user:
                    st.session_state.logged_in = True
                    st.session_state.user = user
                    st.session_state.current_page = 'home'
                    refresh_captcha()
                    st.success("登录成功！")
                    st.rerun()
                else:
                    st.error("用户名或密码错误！")
                    refresh_captcha()
                    st.rerun()
            else:
                st.error("验证码错误！")
                refresh_captcha()
                st.rerun()
    
    st.markdown("""
    <div style="text-align: center; margin-top: 20px; padding: 10px; background-color: #e6f2ff; border-radius: 5px;">
        <p style="color: #666; margin: 5px 0;">
            <strong>测试账号：</strong><br>
            管理员: root / root<br>
            学生: 20001~21000 (密码同用户名)
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)

def sidebar():
    with st.sidebar:
        st.markdown(f"### 👤 {st.session_state.user['name']}")
        st.markdown(f"**角色**: {'管理员' if st.session_state.user['role'] == 'root' else '学生'}")
        st.markdown("---")
        
        if st.session_state.user['role'] == 'root':
            page = st.radio(
                "功能导航",
                ["🏠 首页", "👥 查看学生信息", "✏️ 修改学生成绩", "🔍 搜索成绩", "📊 导出数据"],
                key="nav_root"
            )
        else:
            page = st.radio(
                "功能导航",
                ["🏠 首页", "👤 查看我的信息", "📊 查看我的成绩", "🔍 搜索成绩"],
                key="nav_student"
            )
        
        st.markdown("---")
        if st.button("🚪 退出登录"):
            st.session_state.logged_in = False
            st.session_state.user = None
            st.session_state.current_page = 'login'
            refresh_captcha()
            st.rerun()
        
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.markdown(f"<p style='text-align: center; color: #666; font-size: 12px;'>{current_time}</p>", unsafe_allow_html=True)
        
        return page

def home_page():
    set_page_style()
    page = sidebar()
    
    if page == "🏠 首页":
        st.markdown('<p class="header-text">欢迎来到学生管理系统</p>', unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown(f"""
            <div class="info-box">
                <h3 style="color: #1e90ff;">👋 您好，{st.session_state.user['name']}</h3>
                <p><strong>当前角色：</strong>{'管理员' if st.session_state.user['role'] == 'root' else '学生'}</p>
                <p><strong>登录时间：</strong>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.session_state.user['role'] == 'root':
                df = get_all_students()
                st.metric("系统总学生数", f"{len(df)} 人")
                st.metric("已录入成绩科目", "3 门 (高数、C、Python)")
            else:
                student = get_student_by_index(st.session_state.user['index'])
                if student is not None:
                    st.metric("您的学号", student['学号'])
                    st.metric("您的年龄", f"{student['年龄']} 岁")
        
        with col2:
            st.markdown("""
            <div class="info-box">
                <h3 style="color: #1e90ff;">📋 功能说明</h3>
            """, unsafe_allow_html=True)
            
            if st.session_state.user['role'] == 'root':
                st.markdown("""
                - **查看学生信息**：查看所有学生的基本信息和成绩
                - **修改学生成绩**：选择学生后可以查看并修改其成绩
                - **搜索成绩**：按学号或姓名搜索学生成绩
                - **导出数据**：将所有学生数据导出为Excel文件
                """)
            else:
                st.markdown("""
                - **查看我的信息**：查看您的个人基本信息
                - **查看我的成绩**：查看您的各科成绩
                - **搜索成绩**：按学号或姓名搜索学生成绩
                """)
            st.markdown("</div>", unsafe_allow_html=True)
    
    elif page == "👥 查看学生信息" and st.session_state.user['role'] == 'root':
        view_students_page()
    
    elif page == "✏️ 修改学生成绩" and st.session_state.user['role'] == 'root':
        modify_scores_page()
    
    elif page == "🔍 搜索成绩":
        search_scores_page()
    
    elif page == "📊 导出数据" and st.session_state.user['role'] == 'root':
        export_data_page()
    
    elif page == "👤 查看我的信息" and st.session_state.user['role'] == 'student':
        view_my_info_page()
    
    elif page == "📊 查看我的成绩" and st.session_state.user['role'] == 'student':
        view_my_scores_page()

def view_students_page():
    st.markdown('<p class="header-text">👥 查看学生信息</p>', unsafe_allow_html=True)
    
    df = get_all_students()
    
    st.markdown(f'<p class="subheader-text">共 {len(df)} 名学生</p>', unsafe_allow_html=True)
    
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("🔄 刷新数据"):
            st.rerun()
    
    with col2:
        st.markdown(get_table_download_link(df, "学生信息表.xlsx"), unsafe_allow_html=True)

def modify_scores_page():
    st.markdown('<p class="header-text">✏️ 修改学生成绩</p>', unsafe_allow_html=True)
    
    df = get_all_students()
    
    if 'selected_student_data' not in st.session_state:
        st.session_state.selected_student_data = None
    
    st.markdown('<p class="subheader-text">选择学生</p>', unsafe_allow_html=True)
    
    search_method = st.radio("搜索方式", ["按学号选择", "按姓名搜索"])
    
    if search_method == "按学号选择":
        student_ids = df['学号'].tolist()
        selected_id = st.selectbox("选择学号", student_ids, format_func=lambda x: f"{x}")
        
        if selected_id:
            st.session_state.selected_student_data = df[df['学号'] == selected_id].iloc[0]
    
    else:
        name_search = st.text_input("输入姓名搜索", placeholder="请输入学生姓名")
        if name_search:
            search_results = df[df['姓名'].str.contains(name_search, case=False, na=False)]
            if not search_results.empty:
                selected_name = st.selectbox("选择学生", search_results['姓名'].tolist())
                st.session_state.selected_student_data = df[df['姓名'] == selected_name].iloc[0]
            else:
                st.warning("未找到匹配的学生")
                st.session_state.selected_student_data = None
    
    st.markdown('---')
    
    if st.session_state.selected_student_data is not None:
        selected_student = st.session_state.selected_student_data
        st.markdown('<p class="subheader-text">学生当前信息</p>', unsafe_allow_html=True)
        
        info_col1, info_col2 = st.columns(2)
        
        with info_col1:
            st.markdown(f"""
            <div class="info-box">
                <p><strong>学号：</strong>{selected_student['学号']}</p>
                <p><strong>姓名：</strong>{selected_student['姓名']}</p>
                <p><strong>性别：</strong>{selected_student['性别']}</p>
                <p><strong>年龄：</strong>{selected_student['年龄']} 岁</p>
            </div>
            """, unsafe_allow_html=True)
        
        with info_col2:
            st.markdown(f"""
            <div class="info-box">
                <p><strong>高数成绩：</strong>{selected_student['高数']} 分</p>
                <p><strong>C语言成绩：</strong>{selected_student['C']} 分</p>
                <p><strong>Python成绩：</strong>{selected_student['Python']} 分</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('---')
        st.markdown('<p class="subheader-text">修改成绩</p>', unsafe_allow_html=True)
        
        subject = st.selectbox("选择科目", ["高数", "C", "Python"])
        new_score = st.number_input("新成绩", min_value=0, max_value=100, value=int(selected_student[subject]))
        
        if st.button("提交修改"):
            if update_student_score(selected_student['学号'], subject, new_score):
                st.success(f"成功修改 {selected_student['姓名']} 的 {subject} 成绩为 {new_score} 分！")
                st.session_state.selected_student_data = None
                st.rerun()
            else:
                st.error("修改失败！")
    else:
        st.markdown("""
        <div class="warning-box">
            <p>请选择一个学生，查看其当前成绩并进行修改。</p>
        </div>
        """, unsafe_allow_html=True)

def search_scores_page():
    st.markdown('<p class="header-text">🔍 搜索成绩</p>', unsafe_allow_html=True)
    
    if 'search_results' not in st.session_state:
        st.session_state.search_results = None
    if 'search_performed' not in st.session_state:
        st.session_state.search_performed = False
    
    st.markdown('<p class="subheader-text">搜索条件</p>', unsafe_allow_html=True)
    
    search_by = st.radio("搜索方式", ["按学号", "按姓名"])
    
    keyword = st.text_input(
        "输入搜索内容",
        placeholder=f"请输入{'学号' if search_by == '按学号' else '姓名'}"
    )
    
    search_btn = st.button("🔍 搜索")
    
    if search_btn and keyword:
        if search_by == "按学号":
            try:
                student_id = int(keyword)
                results = search_students(keyword, by='id')
            except:
                st.error("请输入有效的学号（数字）")
                results = pd.DataFrame()
        else:
            results = search_students(keyword, by='name')
        
        st.session_state.search_results = results
        st.session_state.search_performed = True
    
    st.markdown('---')
    
    if st.session_state.search_performed and st.session_state.search_results is not None:
        results = st.session_state.search_results
        
        if not results.empty:
            st.markdown(f'<p class="subheader-text">找到 {len(results)} 条结果</p>', unsafe_allow_html=True)
            st.dataframe(results, use_container_width=True, hide_index=True)
            
            if len(results) == 1:
                student = results.iloc[0]
                st.markdown("---")
                st.markdown('<p class="subheader-text">成绩详情</p>', unsafe_allow_html=True)
                
                score_col1, score_col2, score_col3 = st.columns(3)
                
                with score_col1:
                    st.metric("高数", f"{student['高数']} 分")
                with score_col2:
                    st.metric("C语言", f"{student['C']} 分")
                with score_col3:
                    st.metric("Python", f"{student['Python']} 分")
                
                total = student['高数'] + student['C'] + student['Python']
                avg = total / 3
                st.metric("总分/平均分", f"{total} 分 / {avg:.1f} 分")
        else:
            st.markdown("""
            <div class="warning-box">
                <p>未找到匹配的学生，请检查搜索条件。</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="info-box">
            <p>请选择搜索方式并输入搜索内容，然后点击搜索按钮。</p>
            <ul>
                <li><strong>按学号</strong>：输入完整学号，如 20001</li>
                <li><strong>按姓名</strong>：输入姓名或部分姓名，支持模糊搜索</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

def export_data_page():
    st.markdown('<p class="header-text">📊 导出数据</p>', unsafe_allow_html=True)
    
    df = get_all_students()
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<p class="subheader-text">数据概览</p>', unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="info-box">
            <p><strong>总记录数：</strong>{len(df)} 条</p>
            <p><strong>数据列：</strong>{', '.join(COLUMNS)}</p>
            <p><strong>导出时间：</strong>{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.metric("学生总数", f"{len(df)} 人")
        st.metric("成绩科目", "3 门")
    
    with col2:
        st.markdown('<p class="subheader-text">导出选项</p>', unsafe_allow_html=True)
        
        export_format = st.radio("导出格式", ["Excel (.xlsx)", "CSV (.csv)"])
        
        filename = st.text_input("文件名", value=f"学生成绩_{datetime.now().strftime('%Y%m%d')}")
        
        if st.button("📥 生成导出文件"):
            if export_format == "Excel (.xlsx)":
                st.markdown(get_table_download_link(df, f"{filename}.xlsx"), unsafe_allow_html=True)
                st.success("Excel文件已生成，点击上方链接下载！")
            else:
                csv = df.to_csv(index=False, encoding='utf-8-sig')
                b64 = base64.b64encode(csv.encode('utf-8-sig')).decode()
                href = f'<a href="data:file/csv;base64,{b64}" download="{filename}.csv">下载CSV文件</a>'
                st.markdown(href, unsafe_allow_html=True)
                st.success("CSV文件已生成，点击上方链接下载！")
    
    st.markdown('---')
    st.markdown('<p class="subheader-text">数据预览</p>', unsafe_allow_html=True)
    st.dataframe(df.head(20), use_container_width=True, hide_index=True)
    if len(df) > 20:
        st.info(f"仅显示前20条记录，共 {len(df)} 条记录")

def view_my_info_page():
    st.markdown('<p class="header-text">👤 我的信息</p>', unsafe_allow_html=True)
    
    student = get_student_by_index(st.session_state.user['index'])
    
    if student is not None:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown(f"""
            <div class="info-box">
                <h3 style="color: #1e90ff;">基本信息</h3>
                <p><strong>学号：</strong>{student['学号']}</p>
                <p><strong>姓名：</strong>{student['姓名']}</p>
                <p><strong>性别：</strong>{student['性别']}</p>
                <p><strong>年龄：</strong>{student['年龄']} 岁</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="info-box">
                <h3 style="color: #1e90ff;">选课信息</h3>
                <p><strong>已选课程：</strong></p>
                <ul>
                    <li>📐 高等数学</li>
                    <li>💻 C语言程序设计</li>
                    <li>🐍 Python程序设计</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)

def view_my_scores_page():
    st.markdown('<p class="header-text">📊 我的成绩</p>', unsafe_allow_html=True)
    
    student = get_student_by_index(st.session_state.user['index'])
    
    if student is not None:
        col1, col2, col3 = st.columns(3)
        
        with col1:
            score = student['高数']
            color = "#4caf50" if score >= 60 else "#f44336"
            st.metric("高等数学", f"{score} 分", delta=f"{'及格' if score >= 60 else '不及格'}", delta_color="normal" if score >= 60 else "inverse")
        
        with col2:
            score = student['C']
            color = "#4caf50" if score >= 60 else "#f44336"
            st.metric("C语言程序设计", f"{score} 分", delta=f"{'及格' if score >= 60 else '不及格'}", delta_color="normal" if score >= 60 else "inverse")
        
        with col3:
            score = student['Python']
            color = "#4caf50" if score >= 60 else "#f44336"
            st.metric("Python程序设计", f"{score} 分", delta=f"{'及格' if score >= 60 else '不及格'}", delta_color="normal" if score >= 60 else "inverse")
        
        st.markdown('---')
        
        total = student['高数'] + student['C'] + student['Python']
        avg = total / 3
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("总分", f"{total} 分")
        with col2:
            st.metric("平均分", f"{avg:.1f} 分")
        with col3:
            passed = sum([1 for s in [student['高数'], student['C'], student['Python']] if s >= 60])
            st.metric("及格科目", f"{passed}/3 门")
        
        st.markdown('---')
        st.markdown('<p class="subheader-text">成绩详情</p>', unsafe_allow_html=True)
        
        scores_data = {
            '科目': ['高等数学', 'C语言程序设计', 'Python程序设计'],
            '成绩': [student['高数'], student['C'], student['Python']],
            '状态': ['及格' if s >= 60 else '不及格' for s in [student['高数'], student['C'], student['Python']]]
        }
        
        scores_df = pd.DataFrame(scores_data)
        st.table(scores_df)

def generate_mock_data():
    import random
    from faker import Faker
    
    fake = Faker('zh_CN')
    Faker.seed(42)
    random.seed(42)
    
    df = load_data()
    current_count = len(df)
    
    if current_count >= 1000:
        st.info(f"当前已有 {current_count} 条数据，无需补充。")
        return
    
    need_to_add = 1000 - current_count
    st.info(f"需要补充 {need_to_add} 条虚拟数据...")
    
    new_data = []
    
    start_id = 20011
    if current_count > 0:
        start_id = int(df['学号'].max()) + 1
    
    family_names = ['张', '王', '李', '赵', '刘', '陈', '杨', '黄', '周', '吴',
                   '徐', '孙', '胡', '朱', '高', '林', '何', '郭', '马', '罗',
                   '梁', '宋', '郑', '谢', '韩', '唐', '冯', '于', '董', '萧',
                   '程', '曹', '袁', '邓', '许', '傅', '沈', '曾', '彭', '吕']
    
    given_names = ['伟', '芳', '娜', '秀英', '敏', '静', '丽', '强', '磊', '军',
                  '洋', '勇', '艳', '杰', '娟', '涛', '明', '超', '秀兰', '霞',
                  '平', '刚', '桂英', '文', '华', '玲', '辉', '鑫', '斌', '波',
                  '宇', '浩', '凯', '健', '俊', '帅', '晨', '博', '婷', '雪']
    
    subjects = ['高数', 'C', 'Python']
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i in range(need_to_add):
        student_id = start_id + i
        
        family_name = random.choice(family_names)
        given_name = random.choice(given_names)
        if random.random() > 0.5:
            given_name += random.choice(given_names)
        name = family_name + given_name
        
        sex = random.choice(['男', '女'])
        age = random.randint(17, 22)
        
        avg_score = random.randint(50, 95)
        scores = {
            '高数': max(0, min(100, avg_score + random.randint(-15, 15))),
            'C': max(0, min(100, avg_score + random.randint(-15, 15))),
            'Python': max(0, min(100, avg_score + random.randint(-15, 15)))
        }
        
        student_data = {
            '学号': student_id,
            '姓名': name,
            '性别': sex,
            '年龄': age,
            '高数': scores['高数'],
            'C': scores['C'],
            'Python': scores['Python']
        }
        
        new_data.append(student_data)
        
        progress_bar.progress((i + 1) / need_to_add)
        status_text.text(f"生成进度: {i + 1}/{need_to_add}")
    
    new_df = pd.DataFrame(new_data, columns=COLUMNS)
    combined_df = pd.concat([df, new_df], ignore_index=True)
    save_data(combined_df)
    
    status_text.text(f"成功添加 {need_to_add} 条虚拟数据！总数据量: {len(combined_df)} 条")
    st.success("虚拟数据生成完成！")

def main():
    st.set_page_config(**PAGE_CONFIG)
    init_session()
    set_page_style()
    
    if not st.session_state.logged_in:
        login_page()
    else:
        home_page()

if __name__ == "__main__":
    main()
