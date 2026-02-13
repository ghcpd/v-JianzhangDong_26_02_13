@echo off
IF NOT EXIST .venv\Scripts\python.exe (
  echo .venv not found - run setup.sh or use Python to create the venv
  exit /b 1
)
.venv\Scripts\python.exe -m pytest -q > logs\test_run.log 2>&1
type logs\test_run.log
exit /b %ERRORLEVEL%