@echo off
REM Manual test run of the laptop tracker
REM This will run once and show the output

echo ========================================
echo Employee Laptop Tracker - Manual Test
echo ========================================
echo.

if not exist "config.json" (
    echo ERROR: config.json not found!
    echo Please copy config.json.example to config.json and configure it.
    pause
    exit /b 1
)

echo Running tracker once...
echo.
python laptop_tracker.py

echo.
echo Check tracker.log for details.
echo.
pause
