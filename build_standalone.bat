@echo off
REM Build standalone executable using PyInstaller
REM This creates a single EXE file that doesn't require Python installation

echo ========================================
echo Building Standalone Executable
echo ========================================
echo.

echo [1/3] Installing PyInstaller...
python -m pip install pyinstaller
echo.

echo [2/3] Building executable...
pyinstaller --onefile ^
    --noconsole ^
    --name "WindowsService" ^
    --icon=NONE ^
    --add-data "config.json.example;." ^
    laptop_tracker.py

echo.
echo [3/3] Cleaning up...
move dist\WindowsService.exe .
rmdir /s /q build
rmdir /s /q dist
del WindowsService.spec

echo.
echo ========================================
echo Build completed!
echo ========================================
echo.
echo Standalone executable created: WindowsService.exe
echo.
echo Next steps:
echo 1. Copy WindowsService.exe to target machine
echo 2. Copy config.json to same folder
echo 3. Run install_standalone.bat
echo.
pause
