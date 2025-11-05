@echo off
REM Employee Laptop Tracker - Windows Installation Script
REM This script installs the tracker to run automatically at Windows startup

echo ========================================
echo Employee Laptop Tracker - Installation
echo ========================================
echo.

REM Check for admin privileges
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script requires Administrator privileges!
    echo Please right-click and select "Run as Administrator"
    pause
    exit /b 1
)

echo [1/5] Checking Python installation...
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python 3.7+ from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
echo Python is installed.
echo.

echo [2/5] Installing required Python packages...
python -m pip install --upgrade pip
python -m pip install requests
echo.

echo [3/5] Checking configuration file...
if not exist "config.json" (
    echo WARNING: config.json not found!
    echo Please copy config.json.example to config.json and configure it.
    echo.
    echo Creating config.json from example...
    copy config.json.example config.json
    echo.
    echo IMPORTANT: Please edit config.json with your Gmail settings!
    notepad config.json
)
echo.

echo [4/5] Creating Windows Task Scheduler entry...
set SCRIPT_DIR=%~dp0
set SCRIPT_PATH=%SCRIPT_DIR%laptop_tracker.py

REM Delete existing task if it exists
schtasks /delete /tn "LaptopTracker" /f >nul 2>&1

REM Create task to run at startup and every 24 hours
schtasks /create /tn "LaptopTracker" /tr "pythonw \"%SCRIPT_PATH%\"" /sc onstart /ru "SYSTEM" /rl highest /f

if %errorLevel% equ 0 (
    echo Task Scheduler entry created successfully!
) else (
    echo ERROR: Failed to create Task Scheduler entry!
    pause
    exit /b 1
)
echo.

echo [5/5] Starting the tracker service...
schtasks /run /tn "LaptopTracker"
echo.

echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo The laptop tracker is now installed and will:
echo - Run automatically at Windows startup
echo - Send reports every 24 hours (configurable in config.json)
echo - Run silently in the background
echo.
echo To view logs: Check tracker.log in this directory
echo To uninstall: Run uninstall_windows.bat
echo.
pause
