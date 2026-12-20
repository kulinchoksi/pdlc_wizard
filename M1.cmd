@echo off
setlocal
cd /d "%~dp0" || exit /b 2
python -B -X utf8 -m tools.pdlc.m1
set "result=%errorlevel%"
if not "%result%"=="0" echo M1 did not pass. Do not advance.
pause
exit /b %result%
