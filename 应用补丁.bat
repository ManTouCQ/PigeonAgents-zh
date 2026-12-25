@echo off
chcp 65001 >nul
cd /d "%~dp0"
if "%~1"=="" (
  set /p GD=请输入游戏 game 目录路径（含 pigeon.exe）:
) else (
  set GD=%~1
)
python patch.py --game-dir "%GD%"
if errorlevel 1 goto :done
python post_code_patch.py "%GD%"
:done
pause
