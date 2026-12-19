import random
import time
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ESP32 Virtual IoT Telemetry Dashboard</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    * { box-sizing: border-box; font-family: 'Segoe UI', system-ui, sans-serif; }
    body { margin: 0; background: #0f172a; color: #f8fafc; padding: 24px; }
    .container { max-width: 1000px; margin: 0 auto; }
    h1 { margin: 0 0 6px; color: #38bdf8; }
    p.sub { margin: 0 0 20px; color: #94a3b8; }
    .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-bottom: 20px; }
    .card { background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 18px; }
    .label { color: #94a3b8; font-size: 0.9rem; }
    .value { font-size: 2rem; font-weight: bold; margin-top: 8px; }
    .alert { color: #f87171; font-size: 0.85rem; margin-top: 6px; display: none; }
    .chart-box { background: #1e293b; border: 1px solid #334155; border-radius: 12px; padding: 18px; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Virtual IoT Sensor Dashboard (ESP32 Simulator)</h1>
    <p class="sub">Real-time telemetry stream for Temperature, Humidity & Supply Voltage</p>

    <div class="cards">
      <div class="card">
        <div class="label">Temperature (DHT22)</div>
        <div class="value" id="tempVal" style="color:#f97316;">-- °C</div>
        <div class="alert" id="tempAlert">High Temperature Alert!</div>
      </div>
      <div class="card">
        <div class="label">Humidity (DHT22)</div>
        <div class="value" id="humVal" style="color:#38bdf8;">-- %</div>
      </div>
      <div class="card">
        <div class="label">Supply Voltage (ADC)</div>
        <div class="value" id="voltVal" style="color:#4ade80;">-- V</div>
      </div>
    </div>

    <div class="chart-box">
      <canvas id="telemetryChart" height="100"></canvas>
    </div>
  </div>

  <script>
    const ctx = document.getElementById('telemetryChart').getContext('2d');
    const chart = new Chart(ctx, {
      type: 'line',
      data: {
        labels: [],
        datasets: [
          { label: 'Temperature (°C)', data: [], borderColor: '#f97316', tension: 0.3 },
          { label: 'Humidity (%)', data: [], borderColor: '#38bdf8', tension: 0.3 }
        ]
      },
      options: {
        animation: false,
        scales: {
          x: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' } },
          y: { ticks: { color: '#94a3b8' }, grid: { color: '#334155' } }
        },
        plugins: { legend: { labels: { color: '#f8fafc' } } }
      }
    });

    async function fetchTelemetry() {
      const res = await fetch('/api/telemetry');
      const data = await res.json();

      document.getElementById('tempVal').textContent = data.temperature + ' °C';
      document.getElementById('humVal').textContent = data.humidity + ' %';
      document.getElementById('voltVal').textContent = data.voltage + ' V';
      document.getElementById('tempAlert').style.display = data.temperature > 34 ? 'block' : 'none';

      chart.data.labels.push(data.timestamp);
      chart.data.datasets[0].data.push(data.temperature);
      chart.data.datasets[1].data.push(data.humidity);

      if (chart.data.labels.length > 20) {
        chart.data.labels.shift();
        chart.data.datasets.forEach(ds => ds.data.shift());
      }
      chart.update();
    }

    fetchTelemetry();
    setInterval(fetchTelemetry, 1500);
  </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_PAGE)

@app.route('/api/telemetry')
def telemetry():
    return jsonify({
        'timestamp': time.strftime('%H:%M:%S'),
        'temperature': round(random.uniform(25.0, 36.5), 1),
        'humidity': round(random.uniform(45.0, 75.0), 1),
        'voltage': round(random.uniform(3.22, 3.35), 2)
    })

if __name__ == '__main__':
    app.run(debug=True)