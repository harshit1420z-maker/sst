@echo off
title Student Study Tracker
echo.
echo  ========================================
echo    STUDENT STUDY TRACKER - Starting...
echo  ========================================
echo.

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo  ERROR: Python is not installed or not in PATH.
    echo.
    echo  Please install Python from: https://www.python.org/downloads/
    echo  Make sure to check "Add Python to PATH" during install.
    echo.
    pause
    exit /b 1
)

:: Run the app
echo  Launching app... (this window will stay open)
echo.
python "%~dp0main.py"

if errorlevel 1 (
    echo.
    echo  Something went wrong. See error above.
    pause
)
