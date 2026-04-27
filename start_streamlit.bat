@echo off
echo ========================================
echo Student Management System - Streamlit
echo ========================================
echo.
echo Activating conda environment...
call conda activate test1
echo.
echo Starting Streamlit app...
echo.
cd /d d:\TREA\ManageSystem\streamlit_app
streamlit run app.py
pause
