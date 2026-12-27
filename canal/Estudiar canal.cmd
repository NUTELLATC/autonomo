@echo off
chcp 65001 >nul
title Estudiar canal
cd /d "%~dp0.."
set "PY="
for /d %%b in ("C:\Program Files\Blender Foundation\Blender *") do for /d %%v in ("%%b\*") do if exist "%%v\python\bin\python.exe" set "PY=%%v\python\bin\python.exe"
if not defined PY echo Falta Blender: Autonomo usa su Python.& pause & exit /b 1
"%PY%" -X utf8 canal\estudia.py
if exist canal\privado\INFORME.md start "" notepad canal\privado\INFORME.md
pause
