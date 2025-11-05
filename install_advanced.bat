@echo off
REM Employee Laptop Tracker - Advanced Version Installation
REM With Google Geolocation API support for precise location tracking

echo ========================================
echo Employee Laptop Tracker - Advanced Installation
echo ========================================
echo.
echo This version includes:
echo  - Windows Location Services
echo  - Google Geolocation API (WiFi-based)
echo  - IP Geolocation (fallback)
echo  - Accuracy: 20-100 meters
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
    echo Creating config.json from example...
    copy config.json.example config.json
    echo.
    echo IMPORTANT: Please configure these settings:
    echo  1. Gmail credentials (email + app password)
    echo  2. Recipient email
    echo  3. Google Geolocation API key (see GOOGLE_API_SETUP.md)
    echo.
    notepad config.json
    echo.
    echo After configuration, press any key to continue...
    pause >nul
)
echo.

echo [4/5] Creating Windows Task Scheduler entry...
set SCRIPT_DIR=%~dp0
set SCRIPT_PATH=%SCRIPT_DIR%laptop_tracker_advanced.py

REM Delete existing task if it exists
schtasks /delete /tn "LaptopTrackerAdvanced" /f >nul 2>&1

REM Create task to run at startup and every 24 hours
schtasks /create /tn "LaptopTrackerAdvanced" /tr "pythonw \"%SCRIPT_PATH%\"" /sc onstart /ru "SYSTEM" /rl highest /f

if %errorLevel% equ 0 (
    echo Task Scheduler entry created successfully!
) else (
    echo ERROR: Failed to create Task Scheduler entry!
    pause
    exit /b 1
)
echo.

echo [5/5] Starting the tracker service...
schtasks /run /tn "LaptopTrackerAdvanced"
echo.

echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo The advanced laptop tracker is now installed and will:
echo  - Run automatically at Windows startup
echo  - Use precise geolocation (20-100m accuracy)
echo  - Send reports every 24 hours (configurable)
echo  - Run silently in the background
echo.
echo Location Methods (in order of priority):
echo  1. Windows Location Services (~50m accuracy)
echo  2. Google Geolocation + WiFi (~20-100m accuracy)
echo  3. IP Geolocation (~5-50km accuracy)
echo.
echo To improve accuracy:
echo  - Enable Windows Location Services
echo  - Configure Google Geolocation API key
echo  - Keep WiFi enabled (even if not connected)
echo.
echo Files:
echo  - Logs: tracker.log
echo  - Config: config.json
echo  - Uninstall: uninstall_advanced.bat
echo  - API Setup Guide: GOOGLE_API_SETUP.md
echo.
pause
