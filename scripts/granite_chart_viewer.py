# granite_chart_viewer.py
import os
from datetime import datetime

def create_chart_viewer():
    """チャート表示用HTMLファイルを生成"""
    html_content = f"""
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Granite Performance Charts</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            text-align: center;
            border-bottom: 3px solid #007acc;
            padding-bottom: 10px;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        .stat-card {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            border-left: 4px solid #007acc;
        }}
        .stat-title {{
            font-weight: bold;
            color: #333;
            margin-bottom: 10px;
        }}
        .stat-value {{
            font-size: 1.2em;
            color: #007acc;
        }}
        .chart-container {{
            text-align: center;
            margin: 30px 0;
        }}
        .chart-image {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 8px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .improvement {{
            background: linear-gradient(135deg, #28a745, #20c997);
            color: white;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }}
        .improvement h3 {{
            margin-top: 0;
            text-align: center;
        }}
        .improvement-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-top: 15px;
        }}
        .improvement-item {{
            text-align: center;
            background: rgba(255,255,255,0.1);
            padding: 10px;
            border-radius: 5px;
        }}
        .footer {{
            text-align: center;
            margin-top: 30px;
            color: #666;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Granite Code Model Performance Analysis</h1>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-title">CPU Mode Average</div>
                <div class="stat-value">18.1s latency</div>
                <div class="stat-value">5.6 toks/s</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">GPU Mode Average</div>
                <div class="stat-value">4.3s latency</div>
                <div class="stat-value">21.3 toks/s</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">GPU Memory Usage</div>
                <div class="stat-value">3.6GB VRAM</div>
                <div class="stat-value">RTX 4060 Ti 16GB</div>
            </div>
        </div>

        <div class="improvement">
            <h3>🎯 GPU Optimization Results</h3>
            <div class="improvement-grid">
                <div class="improvement-item">
                    <h4>76.2%</h4>
                    <p>Latency Reduction</p>
                </div>
                <div class="improvement-item">
                    <h4>282.4%</h4>
                    <p>Speed Improvement</p>
                </div>
                <div class="improvement-item">
                    <h4>41.0%</h4>
                    <p>CPU Usage Reduction</p>
                </div>
            </div>
        </div>

        <div class="chart-container">
            <h2>📊 Performance Comparison Charts</h2>
            <img src="granite_performance_charts.png" alt="Granite Performance Charts" class="chart-image">
        </div>

        <div class="footer">
            <p>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>Model: granite-code | GPU: RTX 4060 Ti 16GB | Environment: Windows 11 + Ollama</p>
        </div>
    </div>
</body>
</html>
    """
    
    html_path = os.path.join("..", "results", "granite_performance_viewer.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print(f"✅ Chart viewer created: {html_path}")
    return html_path

if __name__ == "__main__":
    html_path = create_chart_viewer()
    print(f"📄 Open in browser: file:///{os.path.abspath(html_path)}")