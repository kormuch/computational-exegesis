@echo off
chcp 65001 >nul
echo Starting Exegesis Tool Dashboard...
echo http://localhost:5000
start http://localhost:5000
python "%~dp0app.py"
