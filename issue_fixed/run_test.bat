@echo off
setlocal

echo === FastData Processor Test Runner (Windows) ===
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo Error: Virtual environment not found!
    echo Please run setup first by creating a virtual environment.
    echo.
    echo Run these commands:
    echo   python -m venv .venv
    echo   .venv\Scripts\activate
    echo   pip install -r requirements.txt
    exit /b 1
)

REM Activate virtual environment and run tests
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo Running tests...
python -m pytest tests/ -v

if %ERRORLEVEL% EQU 0 (
    echo.
    echo === All Tests Passed! ===
) else (
    echo.
    echo === Some Tests Failed ===
    exit /b 1
)

endlocal
