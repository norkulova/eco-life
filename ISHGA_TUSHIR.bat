@echo off
cd /d "%~dp0"
python manage.py makemigrations core
if errorlevel 1 goto error
python manage.py migrate
if errorlevel 1 goto error
start "EcoLife Bot" cmd /k python manage.py runbot
python manage.py runserver
pause
exit /b
:error
echo XATO: terminaldagi xabarni tekshiring.
pause
