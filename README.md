# iot-sensor-dashboard
Virtual IoT sensor telemetry dashboard simulating ESP32 temperature, humidity, and voltage readings with live Chart.js visualization and Flask API.

# Virtual IoT Sensor Telemetry Dashboard (ESP32 Simulator)

A real-time IoT monitoring dashboard built with **Python (Flask)** and **Chart.js** that simulates **ESP32** telemetry data (Temperature, Humidity, and ADC Supply Voltage) with threshold alerts.

## Features
- Simulated live REST API (`/api/telemetry`) generating realistic sensor readings
- Real-time rolling line chart for Temperature and Humidity
- High-temperature threshold alert system (> 34 °C)
- Ready to connect directly to a real ESP32 over HTTP

## Tech Stack
- Python 3 & Flask
- HTML5, CSS3, JavaScript (Chart.js)

## How to Run
1. Install Flask:
   ```bash
   pip install flask
   
Start the server : python app.py

Open http://127.0.0.1:5000 in your browser.

