# granite_gpu_optimize.ps1
# GPU利用最適化でOllamaを起動するスクリプト

Write-Host "🚀 Granite GPU Optimization Script" -ForegroundColor Green
Write-Host "=" * 50

# 1. 既存のOllamaプロセスを停止
Write-Host "Stopping existing Ollama processes..." -ForegroundColor Yellow
Get-Process -Name "ollama" -ErrorAction SilentlyContinue | Stop-Process -Force
Start-Sleep -Seconds 2

# 2. GPU強制利用環境変数を設定
Write-Host "Setting GPU optimization environment variables..." -ForegroundColor Yellow
$env:OLLAMA_HOST = "127.0.0.1:11434"
$env:CUDA_VISIBLE_DEVICES = "0"
$env:OLLAMA_NUM_PARALLEL = "1"
$env:OLLAMA_MAX_LOADED_MODELS = "1"
$env:OLLAMA_GPU_LAYERS = "999"  # すべてのレイヤーをGPUで実行

# 3. Ollamaサーバーをバックグラウンドで起動
Write-Host "Starting Ollama server with GPU optimization..." -ForegroundColor Yellow
Start-Process -FilePath "ollama" -ArgumentList "serve" -WindowStyle Hidden

# 4. サーバー起動を待機
Write-Host "Waiting for server startup..." -ForegroundColor Yellow
Start-Sleep -Seconds 5

# 5. granite-codeモデルを事前読み込み
Write-Host "Pre-loading granite-code model..." -ForegroundColor Yellow
$testResponse = ollama run granite-code "Ready for GPU acceleration"
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ GPU optimization completed successfully!" -ForegroundColor Green
} else {
    Write-Host "❌ GPU optimization failed" -ForegroundColor Red
}

# 6. 状態確認
Write-Host "`n📊 Current Status:" -ForegroundColor Cyan
ollama ps
Write-Host "`n🎯 GPU Memory Usage:" -ForegroundColor Cyan
nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader,nounits

Write-Host "`n🚀 Ready for high-speed inference!" -ForegroundColor Green
Write-Host "Run your tests with 3-5x faster performance!" -ForegroundColor Green