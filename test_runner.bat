@echo off
cd /d %~dp0
.\.venv\Scripts\python.exe -m pytest tests\test_module1.py --tb=line -q
echo.
echo ========================================
echo.
.\.venv\Scripts\python.exe ask.py "What is FinnacleDesk?" --as E012
echo.
echo ========================================
echo.
.\.venv\Scripts\python.exe check.py
