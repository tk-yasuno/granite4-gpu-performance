# granite_quick_test.py
import requests
import time
import csv
import os
import threading
from monitor import monitor_interval

# Ollama API設定
API = "http://localhost:11434/v1/chat/completions"
MODEL = "granite-code"
RESULT_CSV = os.path.join("..", "results", "granite_performance_log.csv")

# テストプロンプト定義
TESTS = [
    ("technical", "Explain transformer architecture in two sentences."),
    ("code", "Write a Python function that scrapes titles from example.com using requests and BeautifulSoup."),
    ("problem", "Suggest an approach to clean missing values in a time series for forecasting."),
    ("debug", "Fix the error: TypeError: can only concatenate str (not 'int') to str in given code: x = 'a' + 1"),
    ("algorithm", "Implement bubble sort in Python and explain its complexity."),
    ("applied", "Describe cross validation and provide a scikit-learn example for regression.")
]

def call_model(prompt, max_tokens=512):
    """
    Ollama API経由でモデルを呼び出し
    Args:
        prompt: 入力プロンプト
        max_tokens: 最大トークン数
    Returns: (latency_ms, content)
    """
    payload = {
        "model": MODEL, 
        "messages": [{"role": "user", "content": prompt}], 
        "max_tokens": max_tokens, 
        "temperature": 0.0
    }
    
    t0 = time.time()
    try:
        r = requests.post(API, json=payload, timeout=120)
        latency_ms = int((time.time() - t0) * 1000)
        r.raise_for_status()
        data = r.json()
        
        # OpenAI互換形式からコンテンツを取得
        content = ""
        choices = data.get("choices", [])
        if choices:
            content = choices[0].get("message", {}).get("content", "").strip()
        
        return latency_ms, content
    except Exception as e:
        print(f"Error calling model: {e}")
        return None, ""

def measure_with_monitor(prompt, sample_duration=5):
    """
    プロンプト実行と同時にシステムリソースを監視
    Args:
        prompt: 入力プロンプト
        sample_duration: 監視時間（秒）
    Returns: 測定結果辞書
    """
    results = {}
    
    # バックグラウンドでモデル呼び出し
    def call_in_background():
        results["call"] = call_model(prompt)
    
    t = threading.Thread(target=call_in_background)
    t.start()
    
    # 監視開始
    samples = monitor_interval(sample_duration, interval_s=1)
    
    # モデル呼び出し完了を待機
    t.join(timeout=150)
    
    # 結果取得
    latency_ms, content = results.get("call", (None, ""))
    
    # トークン数推定（単語数ベース）
    tokens = len(content.split()) if content else 0
    
    # GPU最大使用量
    gpu_max = None
    if samples:
        gpu_values = [s["gpu"][0] for s in samples if s["gpu"]]
        gpu_max = max(gpu_values) if gpu_values else None
    
    # CPU最大使用率
    cpu_max = max((s["cpu_pct"] for s in samples), default=None) if samples else None
    
    return {
        "latency_ms": latency_ms, 
        "tokens": tokens, 
        "gpu_max_mb": gpu_max, 
        "cpu_max_pct": cpu_max, 
        "response": content
    }

def ensure_results_csv():
    """結果CSVファイルの初期化"""
    os.makedirs(os.path.join("..", "results"), exist_ok=True)
    if not os.path.exists(RESULT_CSV):
        with open(RESULT_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "timestamp", "test_id", "prompt", "latency_ms", 
                "tokens", "tokens_per_sec", "gpu_max_mb", "cpu_max_pct"
            ])

def main():
    """メイン実行関数"""
    print(f"Starting Granite Quick Test with model: {MODEL}")
    print(f"API endpoint: {API}")
    print("-" * 60)
    
    ensure_results_csv()
    
    for i, (test_id, prompt) in enumerate(TESTS, 1):
        print(f"\n[{i}/{len(TESTS)}] Testing {test_id}...")
        print(f"Prompt: {prompt[:60]}...")
        
        # 測定実行
        r = measure_with_monitor(prompt, sample_duration=6)
        
        # tokens/sec計算
        if r["latency_ms"] and r["latency_ms"] > 0:
            tps = round((r["tokens"] / (r["latency_ms"] / 1000)), 2)
        else:
            tps = 0
        
        # CSV記録
        with open(RESULT_CSV, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                int(time.time()), test_id, prompt, r["latency_ms"], 
                r["tokens"], tps, r["gpu_max_mb"], r["cpu_max_pct"]
            ])
        
        # 結果表示
        print(f"  Result: {r['latency_ms']} ms, {r['tokens']} tokens, {tps} toks/s")
        print(f"  GPU: {r['gpu_max_mb']} MB, CPU: {r['cpu_max_pct']}%")
        
        # レスポンス内容プレビュー
        if r["response"]:
            preview = r["response"][:100] + "..." if len(r["response"]) > 100 else r["response"]
            print(f"  Preview: {preview}")
    
    print(f"\n✓ Quick test completed. Results saved to: {RESULT_CSV}")

if __name__ == "__main__":
    main()