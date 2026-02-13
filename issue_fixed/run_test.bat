@echo off
setlocal
set ROOT_DIR=%~dp0
set VENV_DIR=%ROOT_DIR%\.venv

if not exist "%VENV_DIR%" (
    echo [run_test] Creating virtual environment at %VENV_DIR%
    python -m venv "%VENV_DIR%"
    call "%VENV_DIR%\Scripts\python.exe" -m pip install --upgrade pip setuptools wheel
    call "%VENV_DIR%\Scripts\python.exe" -m pip install -r "%ROOT_DIR%requirements.txt"
)

call "%VENV_DIR%\Scripts\python.exe" "%ROOT_DIR%auto_test.py" %*
set EXITCODE=%ERRORLEVEL%
endlocal & exit /b %EXITCODE%
