@echo off
REM Recon-AI Backend Setup Script for Windows
echo ============================================================
echo Recon-AI Backend - Quick Setup
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/4] Checking Python version...
python --version

echo.
echo [2/4] Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [3/4] Checking for .env file...
if not exist .env (
    echo .env file not found!
    echo.
    echo Please create a .env file with your Supabase credentials.
    echo You can run: python setup_env.py
    echo.
    echo Or create .env manually with:
    echo   SUPABASE_URL=your_url
    echo   SUPABASE_KEY=your_key
    echo.
    pause
) else (
    echo .env file found!
)

echo.
echo [4/4] Setup complete!
echo.
echo ============================================================
echo Next steps:
echo 1. Make sure .env file has your Supabase credentials
echo 2. Run the database schema in Supabase (docs/database_schema.sql)
echo 3. Start the server with: start_server.bat
echo ============================================================
echo.
pause

