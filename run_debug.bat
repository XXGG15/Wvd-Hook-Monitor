@echo off
cd /d "%~dp0"
echo cwd=%cd%
echo.
set "PY=%LocalAppData%\Python\pythoncore-3.14-64\python.exe"
if not exist "%PY%" (
  for /f "delims=" %%I in ('where python 2^>nul') do set "PY=%%I"
)
echo PY=%PY%
echo.
"%PY%" "%~dp0rumble_pad_monitor.py"
echo.
echo exit=%errorlevel%
pause
