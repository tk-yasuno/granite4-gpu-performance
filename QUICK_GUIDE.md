# 🚀 Granite GPU Performance - Quick Guide

**5分でGPU加速を実現し、3-5倍の性能向上を体験**

## ⚡ 1-Minute Setup

### Step 1: 前提条件確認
```powershell
# GPU確認
nvidia-smi

# Ollama確認
ollama --version

# Python確認
python --version
```

### Step 2: モデル取得
```powershell
ollama pull granite-code
```

### Step 3: GPU最適化（ワンコマンド）
```powershell
.\granite_gpu_optimize.ps1
```

✅ **これで準備完了！**

## 🎯 基本ベンチマーク実行

### クイックテスト（1-2分）
```powershell
cd scripts
python granite_quick_test.py
```

**期待される結果:**
- CPU Mode: 15-40秒の応答時間
- GPU Mode: 3-7秒の応答時間
- 改善率: 70-80%短縮

### 詳細評価（3-5分）
```powershell
python granite_evaluation.py
```

## 📊 結果確認

### パフォーマンスチャート生成
```powershell
python granite_chart_generator.py
```

### インタラクティブビューア
```powershell
python granite_chart_viewer.py
# ブラウザで results/granite_performance_viewer.html を開く
```

## 🔧 設定値チェック

### GPU使用確認
```powershell
ollama ps
# 結果: granite-code:latest ... 100% GPU ← これが重要
```

### メモリ使用量確認
```powershell
nvidia-smi
# GPU Memory-Usage: 3637MiB / 16380MiB ← 約3.6GB使用
```

## 📈 期待されるパフォーマンス

| カテゴリ | CPU時間 | GPU時間 | 改善率 |
|---------|---------|---------|--------|
| Technical | 8.5s | 3.0s | 65% |
| Code | 11.6s | 3.6s | 69% |
| Problem | 25.8s | 5.1s | 80% |
| Debug | 9.8s | 3.1s | 68% |
| Algorithm | 11.9s | 3.8s | 68% |
| Applied | 40.9s | 7.1s | 83% |

## 🛠️ トラブルシューティング

### GPU利用されない場合
```powershell
# 症状: ollama ps で "100% CPU" と表示
# 解決: GPU最適化スクリプト再実行
.\granite_gpu_optimize.ps1
```

### 性能改善しない場合
```powershell
# 症状: 応答時間が15秒以上
# 解決1: Ollamaプロセス完全再起動
taskkill /F /IM ollama.exe
.\granite_gpu_optimize.ps1

# 解決2: システム再起動後に再実行
```

### メモリ不足エラー
```powershell
# 症状: GPU memory allocation failed
# 解決: 並列実行数を制限
$env:OLLAMA_NUM_PARALLEL = "1"
$env:OLLAMA_MAX_LOADED_MODELS = "1"
```

## 📋 チェックリスト

### ✅ 事前準備
- [ ] Windows 11
- [ ] NVIDIA GPU (8GB以上推奨)
- [ ] Ollama インストール済み
- [ ] Python 3.8+ インストール済み
- [ ] nvidia-smi コマンド利用可能

### ✅ セットアップ確認
- [ ] `ollama pull granite-code` 成功
- [ ] `granite_gpu_optimize.ps1` 実行完了
- [ ] `ollama ps` で "100% GPU" 表示
- [ ] `nvidia-smi` で3-4GB GPU使用確認

### ✅ 動作確認
- [ ] `granite_quick_test.py` で平均5秒以下の応答
- [ ] 生成速度 15 toks/s 以上
- [ ] GPU使用量 3.6GB 前後
- [ ] CPU使用率 25%以下

## 🎯 最適化のポイント

### 1. 単一モデル運用
- 複数モデルの同時読み込みを避ける
- メモリを集中的に使用

### 2. 適切なバッチサイズ
- max_tokens: 512-1024が最適
- 長すぎるとメモリ不足のリスク

### 3. 並列処理制限
- OLLAMA_NUM_PARALLEL=1
- 16GB GPU環境での安定動作

### 4. 定期的な監視
- GPU使用率の確認
- メモリリーク検出

## 🔄 定期メンテナンス

### 週次メンテナンス
```powershell
# GPU最適化状態の確認
ollama ps
nvidia-smi

# 必要に応じて最適化再実行
.\granite_gpu_optimize.ps1
```

### パフォーマンス履歴
```powershell
# 定期的なベンチマーク実行
python granite_quick_test.py

# 結果の比較（CSVファイル確認）
# results/granite_performance_log.csv
```

## 📞 サポート

### よくある質問
1. **Q: 改善率が50%以下の場合は？**
   A: GPU最適化スクリプトを再実行し、Ollamaサーバーを完全に再起動してください。

2. **Q: メモリ不足でクラッシュする場合は？**
   A: max_tokensを256に下げるか、他のGPUプロセスを終了してください。

3. **Q: 複数GPUでの利用は可能？**
   A: 現在の設定は単一GPU最適化です。マルチGPU対応は今後の拡張予定です。

### 問題報告
- GitHub Issues: 技術的な問題
- Performance logs: 結果ファイルを添付

---

**⏱️ 総所要時間: 5-10分**  
**🎯 期待効果: 3-5倍高速化**  
**💡 推奨環境: RTX 4060 Ti 16GB以上**