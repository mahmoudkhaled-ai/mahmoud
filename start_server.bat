@echo off
title Wesal AI Backend Server
cd /d "%~dp0backend"
echo.
echo ========================================
echo   Wesal AI Backend Server
echo   http://10.172.241.105:8000
echo   http://10.172.241.105:8000/docs
echo ========================================
echo.
echo Starting server... Please wait ~2 minutes for AI models to load
echo DO NOT CLOSE THIS WINDOW
echo.
call venv\Scripts\activate.bat
python -m uvicorn main:app --host 0.0.0.0 --port 8000
pause
