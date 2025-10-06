# granite_chart_generator.py
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np
import os
from datetime import datetime

# 日本語フォント設定（Windows環境対応）
import matplotlib
matplotlib.use('Agg')  # GUI不要のバックエンド
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# フォント設定をシンプルに
plt.rcParams['font.family'] = ['DejaVu Sans']  # Windows標準フォント
plt.rcParams['figure.figsize'] = (16, 12)
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3

class GraniteChartGenerator:
    def __init__(self):
        self.results_dir = os.path.join("..", "results")
        self.csv_path = os.path.join(self.results_dir, "granite_performance_log.csv")
        self.chart_path = os.path.join(self.results_dir, "granite_performance_charts.png")
        
    def load_data(self):
        """CSVデータを読み込み"""
        try:
            df = pd.read_csv(self.csv_path)
            print(f"✅ Loaded {len(df)} records from {self.csv_path}")
            return df
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return None
    
    def categorize_data(self, df):
        """データをCPU/GPU実行で分類"""
        # GPU使用量で分類（0MB = CPU実行、>0MB = GPU実行）
        cpu_data = df[df['gpu_max_mb'] == 0].copy()
        gpu_data = df[df['gpu_max_mb'] > 0].copy()
        
        print(f"📊 CPU records: {len(cpu_data)}, GPU records: {len(gpu_data)}")
        return cpu_data, gpu_data
    
    def create_performance_comparison_chart(self, cpu_data, gpu_data):
        """CPU vs GPU パフォーマンス比較チャート生成"""
        
        # カテゴリ順序を定義
        categories = ['technical', 'code', 'problem', 'debug', 'algorithm', 'applied']
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('Granite Code Model: CPU vs GPU Performance Comparison', fontsize=16, fontweight='bold')
        
        # 1. レイテンシ比較
        cpu_latency = [cpu_data[cpu_data['test_id'] == cat]['latency_ms'].mean() / 1000 for cat in categories]
        gpu_latency = [gpu_data[gpu_data['test_id'] == cat]['latency_ms'].mean() / 1000 for cat in categories]
        
        x_pos = np.arange(len(categories))
        width = 0.35
        
        bars1 = ax1.bar(x_pos - width/2, cpu_latency, width, label='CPU Mode', color='#ff7f7f', alpha=0.8)
        bars2 = ax1.bar(x_pos + width/2, gpu_latency, width, label='GPU Mode', color='#7f7fff', alpha=0.8)
        
        ax1.set_xlabel('Test Category')
        ax1.set_ylabel('Response Time (seconds)')
        ax1.set_title('Response Time Comparison')
        ax1.set_xticks(x_pos)
        ax1.set_xticklabels(categories, rotation=45)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # バーに値をラベル表示
        for bar in bars1:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.1f}s', ha='center', va='bottom', fontsize=9)
        for bar in bars2:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.1f}s', ha='center', va='bottom', fontsize=9)
        
        # 2. トークン生成速度比較
        cpu_tps = [cpu_data[cpu_data['test_id'] == cat]['tokens_per_sec'].mean() for cat in categories]
        gpu_tps = [gpu_data[gpu_data['test_id'] == cat]['tokens_per_sec'].mean() for cat in categories]
        
        bars3 = ax2.bar(x_pos - width/2, cpu_tps, width, label='CPU Mode', color='#ff7f7f', alpha=0.8)
        bars4 = ax2.bar(x_pos + width/2, gpu_tps, width, label='GPU Mode', color='#7f7fff', alpha=0.8)
        
        ax2.set_xlabel('Test Category')
        ax2.set_ylabel('Tokens per Second')
        ax2.set_title('Generation Speed Comparison')
        ax2.set_xticks(x_pos)
        ax2.set_xticklabels(categories, rotation=45)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # バーに値をラベル表示
        for bar in bars3:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.1f}', ha='center', va='bottom', fontsize=9)
        for bar in bars4:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
                    f'{height:.1f}', ha='center', va='bottom', fontsize=9)
        
        # 3. GPU使用量とCPU使用率
        cpu_usage = [cpu_data[cpu_data['test_id'] == cat]['cpu_max_pct'].mean() for cat in categories]
        gpu_usage = [gpu_data[gpu_data['test_id'] == cat]['cpu_max_pct'].mean() for cat in categories]
        gpu_memory = [gpu_data[gpu_data['test_id'] == cat]['gpu_max_mb'].mean() for cat in categories]
        
        bars5 = ax3.bar(x_pos - width/2, cpu_usage, width, label='CPU Mode', color='#ffbb7f', alpha=0.8)
        bars6 = ax3.bar(x_pos + width/2, gpu_usage, width, label='GPU Mode', color='#7fff7f', alpha=0.8)
        
        ax3.set_xlabel('Test Category')
        ax3.set_ylabel('CPU Usage (%)')
        ax3.set_title('CPU Usage Comparison')
        ax3.set_xticks(x_pos)
        ax3.set_xticklabels(categories, rotation=45)
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # 4. 改善率可視化
        improvement_latency = [(cpu_latency[i] - gpu_latency[i]) / cpu_latency[i] * 100 for i in range(len(categories))]
        improvement_tps = [(gpu_tps[i] - cpu_tps[i]) / cpu_tps[i] * 100 for i in range(len(categories))]
        
        bars7 = ax4.bar(x_pos - width/2, improvement_latency, width, label='Latency Reduction (%)', color='#7fff7f', alpha=0.8)
        bars8 = ax4.bar(x_pos + width/2, improvement_tps, width, label='Speed Improvement (%)', color='#7f7fff', alpha=0.8)
        
        ax4.set_xlabel('Test Category')
        ax4.set_ylabel('Improvement (%)')
        ax4.set_title('GPU Optimization Improvements')
        ax4.set_xticks(x_pos)
        ax4.set_xticklabels(categories, rotation=45)
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        # バーに値をラベル表示
        for bar in bars7:
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + 2,
                    f'{height:.0f}%', ha='center', va='bottom', fontsize=9)
        for bar in bars8:
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2., height + 5,
                    f'{height:.0f}%', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(self.chart_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f"✅ Performance chart saved: {self.chart_path}")
    
    def create_summary_statistics(self, cpu_data, gpu_data):
        """統計サマリーを生成"""
        summary = {
            "CPU Mode": {
                "avg_latency_s": cpu_data['latency_ms'].mean() / 1000,
                "avg_tokens_per_sec": cpu_data['tokens_per_sec'].mean(),
                "avg_cpu_usage": cpu_data['cpu_max_pct'].mean(),
                "total_tests": len(cpu_data)
            },
            "GPU Mode": {
                "avg_latency_s": gpu_data['latency_ms'].mean() / 1000,
                "avg_tokens_per_sec": gpu_data['tokens_per_sec'].mean(),
                "avg_cpu_usage": gpu_data['cpu_max_pct'].mean(),
                "avg_gpu_memory_mb": gpu_data['gpu_max_mb'].mean(),
                "total_tests": len(gpu_data)
            }
        }
        
        # 改善率計算
        if len(cpu_data) > 0 and len(gpu_data) > 0:
            latency_improvement = (1 - summary["GPU Mode"]["avg_latency_s"] / summary["CPU Mode"]["avg_latency_s"]) * 100
            speed_improvement = (summary["GPU Mode"]["avg_tokens_per_sec"] / summary["CPU Mode"]["avg_tokens_per_sec"] - 1) * 100
            cpu_reduction = (1 - summary["GPU Mode"]["avg_cpu_usage"] / summary["CPU Mode"]["avg_cpu_usage"]) * 100
            
            summary["Improvements"] = {
                "latency_reduction_pct": latency_improvement,
                "speed_improvement_pct": speed_improvement,
                "cpu_usage_reduction_pct": cpu_reduction
            }
        
        return summary
    
    def generate_report(self):
        """メインレポート生成"""
        print("🚀 Generating Granite Performance Charts...")
        
        # データ読み込み
        df = self.load_data()
        if df is None:
            return False
        
        # データ分類
        cpu_data, gpu_data = self.categorize_data(df)
        
        if len(cpu_data) == 0 and len(gpu_data) == 0:
            print("❌ No valid data found")
            return False
        
        # チャート生成
        self.create_performance_comparison_chart(cpu_data, gpu_data)
        
        # 統計サマリー
        summary = self.create_summary_statistics(cpu_data, gpu_data)
        
        print("\n📊 Performance Summary:")
        for mode, stats in summary.items():
            if mode != "Improvements":
                print(f"\n{mode}:")
                for key, value in stats.items():
                    if isinstance(value, float):
                        print(f"  {key}: {value:.2f}")
                    else:
                        print(f"  {key}: {value}")
        
        if "Improvements" in summary:
            print(f"\n🚀 GPU Optimization Benefits:")
            improvements = summary["Improvements"]
            print(f"  Latency Reduction: {improvements['latency_reduction_pct']:.1f}%")
            print(f"  Speed Improvement: {improvements['speed_improvement_pct']:.1f}%")
            print(f"  CPU Usage Reduction: {improvements['cpu_usage_reduction_pct']:.1f}%")
        
        return True

def main():
    generator = GraniteChartGenerator()
    success = generator.generate_report()
    
    if success:
        print(f"\n✅ Chart generation completed!")
        print(f"📄 Chart saved to: {generator.chart_path}")
    else:
        print(f"\n❌ Chart generation failed!")

if __name__ == "__main__":
    main()