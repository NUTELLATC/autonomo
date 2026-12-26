@echo off
chcp 65001 >nul
title Autonomo
cd /d "%~dp0"
set "PY="
for /d %%b in ("C:\Program Files\Blender Foundation\Blender *") do for /d %%v in ("%%b\*") do if exist "%%v\python\bin\python.exe" set "PY=%%v\python\bin\python.exe"
if not defined PY echo Falta Blender: Autonomo usa su Python.& pause & exit /b 1
call pantalla\abrir.cmd
"%PY%" -X utf8 autonomo.py %*
pause
