@echo off
chcp 65001 >nul
title Conectar YouTube
cd /d "%~dp0.."
set "PY="
for /d %%b in ("C:\Program Files\Blender Foundation\Blender *") do for /d %%v in ("%%b\*") do if exist "%%v\python\bin\python.exe" set "PY=%%v\python\bin\python.exe"
if not defined PY echo Falta Blender: Autonomo usa su Python.& pause & exit /b 1
"%PY%" -X utf8 canal\youtube.py --conectar && "%PY%" -X utf8 canal\estudia.py
pause
