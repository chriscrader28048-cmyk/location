@echo off
REM Employee Laptop Tracker - Advanced Version Uninstallation

echo ========================================
echo Employee Laptop Tracker - Uninstall (Advanced)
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

echo Removing Windows Task Scheduler entry...
schtasks /delete /tn "LaptopTrackerAdvanced" /f

if %errorLevel% equ 0 (
    echo Task Scheduler entry removed successfully!
) else (
    echo WARNING: Task Scheduler entry may not exist or failed to remove
)
echo.

echo ========================================
echo Uninstallation completed!
echo ========================================
echo.
echo The advanced laptop tracker has been removed from startup.
echo.
echo Note: Configuration and log files have NOT been deleted.
echo You can manually delete this folder if needed.
echo.
pause
