'''
@coding=UTF-8
@auther:Student Management System
@time:2026-04
@ui:Test Script
'''

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

print("=" * 60)
print("Test Student Management System Streamlit App")
print("=" * 60)

print("\n1. Testing Data Manager...")
try:
    from utils.data_manager import (
        load_data, save_data, authenticate,
        get_all_students, get_student_by_id,
        search_students, update_student_score, COLUMNS
    )
    
    df = get_all_students()
    print("   Data loaded successfully, total records:", len(df))
    print("   Columns:", COLUMNS)
    
    print("\n2. Testing User Authentication...")
    root_user = authenticate('root', 'root')
    assert root_user is not None, "Root authentication failed"
    print("   Root authentication success:", root_user)
    
    student_user = authenticate('20001', '20001')
    assert student_user is not None, "Student authentication failed"
    print("   Student authentication success:", student_user)
    
    print("\n3. Testing Search Function...")
    results = search_students('20001', by='id')
    assert len(results) == 1, "Search by ID failed"
    print("   Search by ID success, results:", len(results))
    
    results = search_students('stu', by='name')
    assert len(results) >= 1, "Search by name failed"
    print("   Search by name success, results:", len(results))
    
    print("\n4. Testing Captcha Module...")
    from utils.captcha import (
        generate_captcha_text, generate_captcha_image,
        verify_captcha
    )
    
    code = generate_captcha_text()
    print("   Generated captcha:", code)
    
    img_buf = generate_captcha_image(code)
    print("   Generated captcha image, size:", len(img_buf.getvalue()), "bytes")
    
    assert verify_captcha(code.lower(), code) == True, "Case-insensitive verify failed"
    assert verify_captcha(code.upper(), code) == True, "Case-insensitive verify failed"
    assert verify_captcha('wrong', code) == False, "Wrong captcha verify failed"
    print("   Captcha case-insensitive verification success")
    
    print("\n" + "=" * 60)
    print("All tests passed!")
    print("=" * 60)
    
    print("\nProject Info:")
    print("  Total students:", len(df))
    print("  ID range:", df['学号'].min(), "~", df['学号'].max())
    print("  Subjects: Math, C, Python")
    
    print("\nStart Command:")
    print("  cd d:\\TREA\\ManageSystem\\streamlit_app")
    print("  streamlit run app.py")
    
    print("\nTest Accounts:")
    print("  Admin: root / root")
    print("  Student: 20001~21000 (password same as username)")
    
except Exception as e:
    print("\nTest failed:", e)
    import traceback
    traceback.print_exc()
    sys.exit(1)
