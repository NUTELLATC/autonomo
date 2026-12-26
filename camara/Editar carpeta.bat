@echo off
chcp 65001 >nul
setlocal
if "%~1"=="" (echo Arrastra una carpeta con videos encima de este archivo. & pause & exit /b)
for /d %%A in ("C:\Program Files\Blender Foundation\Blender *") do for /d %%B in ("%%A\*") do if exist "%%B\python\bin\python.exe" set "PY=%%B\python\bin\python.exe"
if not defined PY (echo No encuentro el Python de Blender. & pause & exit /b)
"%PY%" -X utf8 "%~dp0editar.py" "%~1"
pause
