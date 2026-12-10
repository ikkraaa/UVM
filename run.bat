@echo off
chcp 65001 >nul
set "PYTHONPATH=%~dp0src"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
if "%~1"=="test" (
    python -m unittest discover -s "%~dp0tests" -v
) else (
    python -m uvm.cli %*
)
