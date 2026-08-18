$ProgressPreference = 'SilentlyContinue'

$llama_url = "https://github.com/ggerganov/llama.cpp/releases/download/b3600/llama-b3600-bin-win-vulkan-x64.zip"
$model_1_5b_url = "https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/resolve/main/qwen2.5-coder-1.5b-instruct-q4_k_m.gguf"
$model_7b_url = "https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF/resolve/main/qwen2.5-coder-7b-instruct-q4_k_m.gguf"

# Create directories if they don't exist
New-Item -ItemType Directory -Force -Path "bin" | Out-Null
New-Item -ItemType Directory -Force -Path "models" | Out-Null

Write-Host "1. Đang tải llama-server.exe (Vulkan Backend)..." -ForegroundColor Cyan
Invoke-WebRequest -Uri $llama_url -OutFile "llama.zip"
Expand-Archive -Path "llama.zip" -DestinationPath "llama_temp" -Force
Move-Item -Path "llama_temp\llama-server.exe" -Destination ".\bin\llama-server.exe" -Force
Move-Item -Path "llama_temp\*.dll" -Destination ".\bin\" -Force
Remove-Item -Path "llama.zip" -Force
Remove-Item -Path "llama_temp" -Recurse -Force
Write-Host "Hoàn tất tải llama-server!" -ForegroundColor Green

Write-Host "2. Đang tải Model Qwen2.5-Coder-1.5B (Siêu nhẹ, ~1.1GB)..." -ForegroundColor Cyan
Invoke-WebRequest -Uri $model_1_5b_url -OutFile ".\models\qwen2.5-coder-1.5b.gguf"
Write-Host "Hoàn tất tải 1.5B!" -ForegroundColor Green

Write-Host "3. Đang tải Model Qwen2.5-Coder-7B (Nặng, ~4.5GB)..." -ForegroundColor Cyan
Invoke-WebRequest -Uri $model_7b_url -OutFile ".\models\qwen2.5-coder-7b.gguf"
Write-Host "Hoàn tất tải 7B!" -ForegroundColor Green

Write-Host "TẤT CẢ TÀI NGUYÊN ĐÃ SẴN SÀNG!" -ForegroundColor Yellow
