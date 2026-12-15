@echo off
cd /d "%~dp0"
echo ==========================================
echo  Customer Segmentation - Project Launcher
echo ==========================================

if not exist ".venv\Scripts\python.exe" (
    echo [1/4] Creating Python virtual environment...
    py -m venv .venv
) else (
    echo [1/4] Using existing .venv environment...
)

echo [2/4] Activating environment...
call .venv\Scripts\activate.bat

echo [3/4] Installing project dependencies...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo [4/4] Checking dataset...
python download_dataset.py
if errorlevel 1 pause & exit /b 1

echo Launching Streamlit...
python -m streamlit run app.py
pause
