@echo off
REM Initialize project setup - Creates .env file and installs dependencies

echo.
echo ======================================================
echo  Road Crack Detection - Project Setup
echo ======================================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please download and install Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python is installed

REM Create virtual environment
echo [INFO] Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo [INFO] Installing dependencies (this may take a few minutes)...
pip install --upgrade pip
pip install -r requirements.txt

REM Copy .env file
if not exist .env (
    echo [INFO] Creating .env file from template...
    copy .env.example .env
    echo [WARNING] Please edit .env file with your configuration
)

echo.
echo ======================================================
echo  Setup Complete!
echo ======================================================
echo.
echo Next steps:
echo 1. Edit .env file with your settings
echo 2. Run: streamlit run app/streamlit/app.py
echo 3. Or run: python app/web/app.py
echo.
echo To activate virtual environment later, run:
echo   venv\Scripts\activate.bat
echo.
pause
