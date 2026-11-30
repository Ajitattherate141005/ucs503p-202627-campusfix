@echo off
cd /d "%~dp0"
py -m pip install -r requirements.txt
if errorlevel 1 goto fail
start "" http://127.0.0.1:5000
py app.py
pause
exit /b
:fail
echo Installation failed. Ensure Python is installed and internet is available.
pause
