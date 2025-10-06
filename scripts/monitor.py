# monitor.py
import subprocess
import time
import psutil

def sample_nvidia_smi():
    """
    nvidia-smi からGPU使用量情報を取得
    Returns: (used_memory_mb, total_memory_mb, gpu_utilization_percent) or None
    """
    try:
        out = subprocess.check_output([
            "nvidia-smi",
            "--query-gpu=memory.used,memory.total,utilization.gpu",
            "--format=csv,noheader,nounits"
        ], encoding="utf-8")
        used, total, util = out.strip().split(",")
        return int(used), int(total), int(util)
    except Exception as e:
        print(f"Warning: Could not get nvidia-smi data: {e}")
        return None

def sample_cpu_mem():
    """
    CPU使用率とプロセスメモリ使用量を取得
    Returns: (cpu_percent, rss_kb)
    """
    p = psutil.Process()
    return psutil.cpu_percent(interval=None), p.memory_info().rss // 1024

def monitor_interval(duration_s, interval_s=1):
    """
    指定期間中のシステムリソース監視
    Args:
        duration_s: 監視時間（秒）
        interval_s: サンプリング間隔（秒）
    Returns: サンプルデータのリスト
    """
    samples = []
    start = time.time()
    while time.time() - start < duration_s:
        gpu = sample_nvidia_smi()
        cpu, rss_kb = sample_cpu_mem()
        ts = time.time()
        samples.append({
            "ts": ts, 
            "gpu": gpu, 
            "cpu_pct": cpu, 
            "proc_rss_kb": rss_kb
        })
        time.sleep(interval_s)
    return samples

if __name__ == "__main__":
    # テスト実行
    print("Testing monitor functions...")
    samples = monitor_interval(3, 1)
    for i, sample in enumerate(samples):
        print(f"Sample {i+1}: GPU={sample['gpu']}, CPU={sample['cpu_pct']:.1f}%, RSS={sample['proc_rss_kb']}KB")