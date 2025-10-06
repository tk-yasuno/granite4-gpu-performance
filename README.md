# Granite 4.0 GPU Performance Optimization

🚀 **GPU加速によるIBM Granite Codeモデルの3-5倍高速化を実現**

[![Performance](https://img.shields.io/badge/GPU_Speedup-282%25-brightgreen)](https://github.com/tk-yasuno/granite4-gpu-performance)
[![Latency](https://img.shields.io/badge/Latency_Reduction-76%25-blue)](https://github.com/tk-yasuno/granite4-gpu-performance)
[![GPU](https://img.shields.io/badge/GPU-RTX_4060_Ti_16GB-orange)](https://github.com/tk-yasuno/granite4-gpu-performance)

## 📊 Performance Overview

| Metric | CPU Mode | GPU Mode | Improvement |
|--------|----------|----------|-------------|
| **Response Time** | 18.1s | 4.3s | **76.2% faster** |
| **Generation Speed** | 5.6 toks/s | 21.3 toks/s | **282.4% faster** |
| **CPU Usage** | 38.8% | 22.9% | **41.0% reduction** |
| **GPU Memory** | 0MB | 3.6GB | **Optimal utilization** |

![Performance Charts](results/granite_performance_charts.png)

## 🎯 Key Features

- **🚀 GPU Acceleration**: 3-5x performance improvement with NVIDIA GPU
- **📊 Comprehensive Benchmarking**: 6 test categories covering technical, coding, and problem-solving tasks
- **🔧 Auto-optimization Scripts**: One-click GPU setup and performance monitoring
- **📈 Visual Analytics**: Automated chart generation for performance comparison
- **🛠️ Production Ready**: Optimized for 16GB GPU environments

## 🏗️ Architecture

```mermaid
graph TB
    A[Ollama Server] --> B[Granite Code Model]
    B --> C{Processing Mode}
    C -->|CPU Mode| D[CPU Processing<br/>18.1s avg]
    C -->|GPU Mode| E[GPU Processing<br/>4.3s avg]
    E --> F[RTX 4060 Ti<br/>3.6GB VRAM]
    G[Performance Monitor] --> H[Real-time Metrics]
    H --> I[Chart Generation]
```

## 🚀 Quick Start

### Prerequisites
- Windows 11
- NVIDIA GPU (16GB recommended)
- Ollama installed
- Python 3.8+

### 1. Clone Repository
```bash
git clone https://github.com/tk-yasuno/granite4-gpu-performance.git
cd granite4-gpu-performance
```

### 2. Setup Environment
```powershell
# Install Ollama model
ollama pull granite-code

# Setup Python environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. GPU Optimization (One Command)
```powershell
# Automatic GPU optimization
.\granite_gpu_optimize.ps1
```

### 4. Run Benchmarks
```powershell
cd scripts
python granite_quick_test.py      # Quick 6-test benchmark
python granite_evaluation.py      # Detailed 12-test evaluation
python granite_chart_generator.py # Generate performance charts
```

## 📈 Benchmark Results

### Test Categories
1. **Technical** - Architecture explanations and concept clarification
2. **Code** - Python code generation and implementation
3. **Problem** - Data science and analytical problem solving
4. **Debug** - Error identification and bug fixing
5. **Algorithm** - Algorithm implementation and complexity analysis
6. **Applied** - Practical library usage and real-world examples

### Performance Metrics
- **Latency**: Response time in milliseconds
- **Tokens/sec**: Text generation speed
- **GPU Memory**: VRAM utilization
- **CPU Usage**: Processor load percentage

## 🔧 Configuration

### GPU Optimization Settings
```powershell
$env:CUDA_VISIBLE_DEVICES = "0"
$env:OLLAMA_NUM_PARALLEL = "1"
$env:OLLAMA_MAX_LOADED_MODELS = "1"
$env:OLLAMA_GPU_LAYERS = "999"
```

### Model Parameters
```json
{
  "model": "granite-code",
  "max_tokens": 512,
  "temperature": 0.0,
  "top_p": 1.0
}
```

## 📁 Project Structure

```
granite4-gpu-performance/
├── scripts/
│   ├── granite_quick_test.py         # Quick benchmark suite
│   ├── granite_evaluation.py         # Detailed evaluation
│   ├── granite_chart_generator.py    # Performance visualization
│   ├── granite_chart_viewer.py       # HTML viewer generator
│   └── monitor.py                    # System monitoring utilities
├── results/
│   ├── granite_performance_log.csv   # Raw performance data
│   ├── granite_evaluation.md         # Detailed evaluation report
│   ├── granite_performance_charts.png # Performance comparison charts
│   └── granite_performance_viewer.html # Interactive viewer
├── granite_gpu_optimize.ps1          # GPU optimization script
├── QUICK_GUIDE.md                    # Step-by-step guide
└── requirements.txt                  # Python dependencies
```

## 🎨 Visualization

The project generates comprehensive performance visualizations:

- **Response Time Comparison**: CPU vs GPU latency across categories
- **Generation Speed Analysis**: Tokens per second comparison
- **Resource Utilization**: CPU and GPU usage patterns
- **Improvement Metrics**: Percentage gains from GPU optimization

## 🛠️ Troubleshooting

### Common Issues

**GPU not utilized**
```powershell
# Check if model is using GPU
ollama ps
# Should show "100% GPU" not "100% CPU"

# If CPU mode, restart with GPU optimization
.\granite_gpu_optimize.ps1
```

**Slow performance**
```powershell
# Verify GPU memory usage
nvidia-smi
# Should show ~3.6GB usage for granite-code
```

**API connection errors**
```powershell
# Check Ollama server status
curl http://localhost:11434/api/tags
```

## 📊 Advanced Analytics

### Custom Benchmarking
```python
from granite_quick_test import measure_with_monitor

# Custom prompt testing
result = measure_with_monitor("Your custom prompt here", sample_duration=10)
print(f"Latency: {result['latency_ms']}ms")
print(f"Speed: {result['tokens']/result['latency_ms']*1000:.2f} toks/s")
```

### Performance Monitoring
```python
from monitor import monitor_interval

# Real-time system monitoring
samples = monitor_interval(duration_s=30, interval_s=1)
gpu_usage = [s['gpu'][0] for s in samples if s['gpu']]
print(f"Peak GPU memory: {max(gpu_usage)}MB")
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-optimization`)
3. Commit your changes (`git commit -m 'Add amazing optimization'`)
4. Push to the branch (`git push origin feature/amazing-optimization`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- IBM for the Granite Code model
- Ollama team for the excellent local LLM serving platform
- NVIDIA for CUDA GPU acceleration

## 📞 Support

- 📧 Issues: [GitHub Issues](https://github.com/tk-yasuno/granite4-gpu-performance/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/tk-yasuno/granite4-gpu-performance/discussions)

---

**Made with ❤️ for the AI community**

*Optimizing Granite Code performance, one GPU at a time* 🚀