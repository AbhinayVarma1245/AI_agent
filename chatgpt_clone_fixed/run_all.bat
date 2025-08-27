@echo off
setlocal
cd /d "%~dp0%"
REM Ensure GROQ key is set in the environment where you run this file:
if "%GROQ_API_KEY%"=="" (
  echo ERROR: GROQ_API_KEY not set. Set it first: set GROQ_API_KEY=your_key_here
  pause
  exit /b 1
)
python -m venv .venv
call .venv\Scripts\activate
pip install -r backend\requirements.txt
start "Backend" cmd /k "call .venv\Scripts\activate && python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload"
start "" frontend\index.html
pause
