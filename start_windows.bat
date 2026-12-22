@echo off
cd /d "%~dp0"
if not exist .venv (
  py -3 -m venv .venv || (echo Install Python 3.10 or newer from python.org, then run this again. & pause & exit /b 1)
)
call .venv\Scripts\activate.bat
python -m pip install -q -r requirements.txt || (pause & exit /b 1)
if not exist .env copy .env.example .env >nul
python manage.py migrate -v 0 || (pause & exit /b 1)
python manage.py seed_portfolio
echo.
echo Site:  http://127.0.0.1:8000
echo Admin: http://127.0.0.1:8000/admin/   (create your login once with create_admin_windows.bat)
echo Close this window to stop the site.
start "" http://127.0.0.1:8000
python manage.py runserver
pause
