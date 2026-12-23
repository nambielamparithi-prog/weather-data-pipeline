@echo off
cd /d "%~dp0"
"venv\Scripts\python.exe" src\pipeline.py >> data\task_output.log 2>&1