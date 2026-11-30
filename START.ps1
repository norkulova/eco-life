$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
python -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { exit 1 }
python manage.py migrate
if ($LASTEXITCODE -ne 0) { exit 1 }
Start-Process powershell -ArgumentList '-NoExit','-Command', "Set-Location '$PSScriptRoot'; python manage.py runbot"
python manage.py runserver
