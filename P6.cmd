@echo off
setlocal
cd /d "%~dp0" || exit /b 2
python -B -X utf8 -m tools.pdlc.p6 %*
set "result=%errorlevel%"
pause
exit /b %result%
