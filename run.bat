@echo off
cd /d "%~dp0"
where python >nul 2>nul || (echo Python topilmadi & pause & exit /b 1)
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt || goto error
python manage.py makemigrations core --noinput || goto error
python manage.py migrate --noinput || goto error
start "EcoLife Bot" cmd /k "cd /d %CD% && .venv\Scripts\python.exe manage.py runbot"
start http://127.0.0.1:8000
.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
pause
exit /b
:error
echo Xatolik yuz berdi. Yuqoridagi yozuvni tekshiring.
pause
