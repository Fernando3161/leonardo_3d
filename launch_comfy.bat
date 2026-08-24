@echo off
setlocal

set "ROOT=%~dp0"
set "PYTHON=%ROOT%.venv\Scripts\python.exe"

if not exist "%PYTHON%" (
    echo ERROR: Project virtual environment not found at .venv\Scripts\python.exe
    echo Run: py -3.10 -m venv .venv
    exit /b 1
)

"%PYTHON%" "%ROOT%src\launch_comfy.py" %*
exit /b %ERRORLEVEL%
