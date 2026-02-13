@echo off
REM run tests using the virtual environment and log output
if not exist .venv\Scripts\activate (
    echo Virtual environment not found. Run setup.sh first.
    exit /b 1
)
call .venv\Scripts\activate
if not exist logs mkdir logs
pytest -q > logs\test_run.log
type logs\test_run.log
