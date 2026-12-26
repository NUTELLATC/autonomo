@echo off
rem Abre la pantalla para decir si los videos estan bien. La enciende si estaba apagada.
setlocal
if not defined AUTONOMO_PUERTO set "AUTONOMO_PUERTO=4173"
set "NODO=node"
where node >nul 2>nul || set "NODO=%USERPROFILE%\.viral-studio\node\node.exe"
"%NODO%" "%~dp0servidor.mjs" --arrancar
if errorlevel 1 (
  echo.
  echo No se pudo abrir la pantalla. Ensenale este mensaje a Claude.
  pause
  exit /b 1
)
start "" "http://127.0.0.1:%AUTONOMO_PUERTO%/"
