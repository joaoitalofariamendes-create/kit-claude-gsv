@echo off
rem Dois cliques: instala/atualiza o Kit Claude GSV neste PC. Pode rodar de novo quando quiser.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0instalar.ps1"
pause
