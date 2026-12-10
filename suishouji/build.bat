@echo off
chcp 65001 >nul
rem 打包成免安装目录：dist\Suiji\Suiji.exe
cd /d "%~dp0"
python -m pip install -U pyinstaller
python -m PyInstaller --noconfirm --onedir --windowed --name Suiji suiji.py
echo.
echo 完成：dist\Suiji\Suiji.exe
pause
