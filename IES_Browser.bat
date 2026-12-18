@echo off
chcp 65001 >nul
rem Opens the IES Browser through a small local web server (Python), so it shows
rem this folder and everything below it without picking a folder by hand.
cd /d "%~dp0"
for %%I in (.) do set "NAME=%%~nxI"

start "IES Browser server" /min python -m http.server 8765 --bind 127.0.0.1
timeout /t 1 /nobreak >nul
start "" "http://127.0.0.1:8765/IES_Browser.html?name=%NAME%"
