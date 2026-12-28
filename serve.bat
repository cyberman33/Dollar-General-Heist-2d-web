@echo off
rem Serve this folder over HTTP for the browser (wasm) build - Windows.
rem Double-click this file, or run: serve.bat [--port 8080] [--no-open]
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 serve.py %*
  goto :eof
)
where python >nul 2>nul
if %errorlevel%==0 (
  python serve.py %*
  goto :eof
)
echo Python 3 is needed to serve this folder (install from python.org).
echo Or serve this folder with any static web server and open the address it prints.
pause
