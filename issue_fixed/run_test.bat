@echo off
setlocal enabledelayedexpansion
set "ROOT=%~dp0"
set "PY=%ROOT%\.venv\Scripts\python.exe"
if not exist "%PY%" (
  echo [run_test.bat] .venv python not found. Run setup.sh first.
  exit /b 1
)
"%PY%" "%ROOT%\auto_test.py" %*
