@echo off
cd /d "%~dp0"
echo Installing pyinstaller ...
python -m pip install pyinstaller vgamepad==0.1.0
echo Building exe ...
python -m PyInstaller --noconfirm --clean --noconsole --onefile --collect-all vgamepad --add-data "hook_chime.wav;." --name "WizdaryHookMonitor_v1.0" rumble_pad_monitor.py
echo.
echo Done.
echo EXE: dist\WizdaryHookMonitor_v1.0.exe
echo Rename it if you want a Chinese filename.
pause
