@echo off
echo ==================================================
echo KHOI DONG LLAMA SERVER - MODEL QWEN 1.5B
echo ==================================================
echo Dang nap model qwen2.5-coder-1.5b.gguf vao RAM...
echo Chuan bi san sang sinh code...
..\bin\llama-server.exe -m ..\models\qwen2.5-coder-1.5b.gguf -c 2048 --port 8081
pause
