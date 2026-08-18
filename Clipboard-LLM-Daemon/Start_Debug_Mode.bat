@echo off
title AutoWebCoder Daemon Launcher

echo [INFO] Initializing system services...
echo [INFO] Starting LLaMA Inferencing Engine (1.5B)...
start "LLaMa AI Server (1.5B)" cmd /k "cd scripts && start_llama_1.5B.bat"

echo [INFO] Starting Python Daemon (Keyboard Hook & WebSocket)...
start "Python Daemon Server" cmd /k ".\venv\Scripts\python.exe src\main.py"

echo [INFO] All services successfully deployed.
echo [INFO] Refer to autowebcoder.log for detailed execution traces.
pause
