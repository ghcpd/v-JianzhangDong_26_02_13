@echo off
REM Batch script to run tests on Windows

echo =================================================
echo Running tests on Windows
echo =================================================
echo.

if not exist ".venv" (
    echo Error: Virtual environment not found. Run setup first with:
    echo   python -m venv .venv
    echo   .\.venv\Scripts\pip install -r requirements.txt
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Create logs directory if it doesn't exist
if not exist "logs" (
    mkdir logs
)

REM Run pytest with output to console and file
echo Running pytest...
pytest tests/ -v --tb=short 2>&1 | tee logs/test_run.log

if errorlevel 1 (
    echo.
    echo ❌ Tests failed! Check logs/test_run.log for details
    pause
    exit /b 1
) else (
    echo.
    echo ✓ All tests passed!
    echo Results saved to logs/test_run.log
    pause
)
