@echo off

REM Run tests script for Windows

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Run tests
python -m pytest tests/ -v

pause