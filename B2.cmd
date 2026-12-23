@echo off
setlocal
cd /d "%~dp0" || exit /b 2
python -B -X utf8 -m tools.pdlc.b2_trial
set "result=%errorlevel%"
pause
exit /b %result%
