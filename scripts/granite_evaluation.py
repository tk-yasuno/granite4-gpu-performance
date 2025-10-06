# granite_evaluation.py
import csv
import os
import time
import requests
from monitor import monitor_interval

# Ollama API設定
API = "http://localhost:11434/v1/chat/completions"
MODEL = "granite-code"
RESULT_CSV = os.path.join("..", "results", "granite_performance_log.csv")
EVAL_MD = os.path.join("..", "results", "granite_evaluation.md")

# カテゴリ別詳細プロンプト
PROMPTS_PER_CATEGORY = {
    "technical": [
        "Explain transformer attention heads and why they help modeling context.",
        "Compare self-attention to convolution for sequence modeling."
    ],
    "code": [
        "Write a robust Python scraper with retry and rate-limit handling.",
        "Refactor the scraper into async using aiohttp."
    ],
    "problem": [
        "Design pipeline to impute and forecast monthly sales with seasonality.",
        "Propose features to improve anomaly detection on telemetry data."
    ],
    "debug": [
        "Identify and fix this bug: IndexError in provided code snippet that iterates list while deleting items.",
        "Fix off-by-one error in binary search implementation."
    ],
    "algorithm": [
        "Explain merge sort and provide iterative implementation.",
        "Discuss stability and when to use merge vs quick sort."
    ],
    "applied": [
        "Provide scikit-learn cross-validation code and explain KFold vs StratifiedKFold.",
        "Describe nested cross-validation and when it's necessary."
    ]
}

def call_model(prompt, max_tokens=512):
    """
    Ollama API経由でモデルを呼び出し
    Args:
        prompt: 入力プロンプト
        max_tokens: 最大トークン数
    Returns: (latency_s, content)
    """
    payload = {
        "model": MODEL, 
        "messages": [{"role": "user", "content": prompt}], 
        "max_tokens": max_tokens, 
        "temperature": 0.0
    }
    
    t0 = time.time()
    try:
        r = requests.post(API, json=payload, timeout=180)
        latency = time.time() - t0
        r.raise_for_status()
        data = r.json()
        
        # OpenAI互換形式からコンテンツを取得
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        return latency, content
    except Exception as e:
        print(f"Error calling model: {e}")
        return None, ""

def append_eval_md(lines):
    """評価結果をMarkdownファイルに追記"""
    os.makedirs(os.path.join("..", "results"), exist_ok=True)
    with open(EVAL_MD, "a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n\n")

def initialize_eval_md():
    """評価結果ファイルの初期化"""
    os.makedirs(os.path.join("..", "results"), exist_ok=True)
    with open(EVAL_MD, "w", encoding="utf-8") as f:
        f.write(f"# Granite Detailed Evaluation Results\n\n")
        f.write(f"**Model**: {MODEL}\n")
        f.write(f"**Timestamp**: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"**API Endpoint**: {API}\n\n")
        f.write("---\n\n")

def generate_category_summary():
    """CSVデータから集計サマリーを生成"""
    if not os.path.exists(RESULT_CSV):
        return ["No performance log found for aggregation."]
    
    try:
        with open(RESULT_CSV, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        
        # カテゴリ別集計
        aggr = {}
        for r in rows:
            tid = r["test_id"]
            if tid not in aggr:
                aggr[tid] = {"latency_ms": 0, "tokens": 0, "tps": 0, "count": 0}
            
            try:
                aggr[tid]["latency_ms"] += float(r["latency_ms"] or 0)
                aggr[tid]["tokens"] += float(r["tokens"] or 0)
                aggr[tid]["tps"] += float(r["tokens_per_sec"] or 0)
                aggr[tid]["count"] += 1
            except ValueError:
                continue
        
        # 平均値計算
        summary_lines = ["# Performance Summary\n"]
        for k, v in aggr.items():
            if v["count"] > 0:
                avg_latency = v["latency_ms"] / v["count"]
                avg_tokens = v["tokens"] / v["count"]
                avg_tps = v["tps"] / v["count"]
                summary_lines.append(
                    f"- **{k}**: avg_latency={avg_latency:.1f}ms, "
                    f"avg_tokens={avg_tokens:.1f}, avg_tps={avg_tps:.2f}"
                )
        
        return summary_lines
        
    except Exception as e:
        return [f"Error generating summary: {e}"]

def main():
    """メイン実行関数"""
    print(f"Starting Granite Detailed Evaluation with model: {MODEL}")
    print(f"API endpoint: {API}")
    print("-" * 60)
    
    initialize_eval_md()
    
    total_prompts = sum(len(prompts) for prompts in PROMPTS_PER_CATEGORY.values())
    current_prompt = 0
    
    for cat, prompts in PROMPTS_PER_CATEGORY.items():
        print(f"\n=== Category: {cat} ===")
        category_lines = [f"## {cat.title()} Category\n"]
        
        for i, prompt in enumerate(prompts, 1):
            current_prompt += 1
            print(f"[{current_prompt}/{total_prompts}] Processing prompt {i}/{len(prompts)}...")
            print(f"Prompt: {prompt[:60]}...")
            
            # モデル呼び出し
            latency, content = call_model(prompt, max_tokens=512)
            
            if latency is None:
                print("  ❌ Failed to get response")
                continue
            
            # トークン数推定
            tokens = len(content.split()) if content else 0
            
            # 結果記録
            category_lines.extend([
                f"### Prompt {i}: {prompt}\n",
                f"- **Latency**: {round(latency, 3)}s",
                f"- **Tokens**: {tokens}",
                f"- **Tokens/sec**: {round(tokens/latency if latency > 0 else 0, 2)}",
                f"- **Output**:\n",
                "```",
                content[:2000] + ("..." if len(content) > 2000 else ""),
                "```\n"
            ])
            
            print(f"  ✓ Response: {latency:.3f}s, {tokens} tokens")
        
        # カテゴリ結果をファイルに追記
        append_eval_md(category_lines)
        print(f"✓ Category {cat} completed")
    
    # 集計サマリー追加
    print("\nGenerating performance summary...")
    summary_lines = generate_category_summary()
    append_eval_md(summary_lines)
    
    print(f"\n✅ Detailed evaluation completed!")
    print(f"📄 Results saved to: {EVAL_MD}")
    if os.path.exists(RESULT_CSV):
        print(f"📊 Performance log: {RESULT_CSV}")

if __name__ == "__main__":
    main()