@echo off
title Expense Tracker Setup
echo ================================
echo   Expense Tracker Setup Script
echo ================================
echo.

REM ---- Step 1: Create Virtual Environment ----
echo Creating virtual environment...
python -m venv venv

REM ---- Step 2: Activate Virtual Environment ----
echo Activating virtual environment...
call venv\Scripts\activate

REM ---- Step 3: Upgrade pip ----
echo Upgrading pip...
python -m pip install --upgrade pip

REM ---- Step 4: Install Requirements ----
echo Installing dependencies...
pip install PyQt5 matplotlib

REM ---- Step 5: Run Application ----
echo Launching Expense Tracker...
python main.py

echo.
echo Setup complete! Application started.
pause