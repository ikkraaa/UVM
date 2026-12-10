@echo off
chcp 65001 >nul
set "PYTHONPATH=%~dp0src"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
if "%~1"=="test" goto test
if "%~1"=="asm" goto asm
if "%~1"=="run" goto run
echo Использование: run.bat test^|asm^|run [аргументы]
exit /b 2

:test
python -m unittest discover -s "%~dp0tests" -v
exit /b %errorlevel%

:asm
python -m uvm.asm_cli %2 %3 %4 %5
exit /b %errorlevel%

:run
python -m uvm.interp_cli %2 %3 %4 %5
exit /b %errorlevel%
