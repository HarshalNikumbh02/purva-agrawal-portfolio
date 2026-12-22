@echo off
cd /d "%~dp0"
if not exist .venv (echo Run start_windows.bat first. & pause & exit /b 1)
call .venv\Scripts\activate.bat
python manage.py createsuperuser
pause
