# 🌾 IoT-Enabled Smart Agriculture Monitoring System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0+-000000?style=for-the-badge&logo=flask&logoColor=white)
![Arduino](https://img.shields.io/badge/Arduino-Compatible-00979D?style=for-the-badge&logo=arduino&logoColor=white)
![IoT](https://img.shields.io/badge/IoT-Smart_Agriculture-22c55e?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

**A complete IoT system for real-time crop health monitoring, automated irrigation control, and smart farming alerts.**

*Built with Python simulation + Flask web dashboard + Arduino/Wokwi support*

[Features](#-features) •
[Architecture](#-architecture) •
[Quick Start](#-quick-start) •
[Dashboard](#-dashboard) •
[Arduino/Wokwi](#-arduinowokwi-simulation) •
[Interview Prep](#-interview-preparation)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [IoT Concepts Used](#-iot-concepts-used)
- [Features](#-features)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Hardware/Simulation Components](#-hardwaresimulation-components)
- [Folder Structure](#-folder-structure)
- [Quick Start](#-quick-start)
- [How to Run](#-how-to-run)
- [Dashboard](#-dashboard)
- [Arduino/Wokwi Simulation](#-arduinowokwi-simulation)
- [Sample Output](#-sample-output)
- [Screenshots](#-screenshots)
- [Learning Outcomes](#-learning-outcomes)
- [Interview Preparation](#-interview-preparation)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌍 Overview

This project implements a **complete IoT-based Smart Agriculture Monitoring System** that:

- 📡 **Monitors** soil moisture, temperature, humidity, light intensity, and water level using virtual sensors
- 🧠 **Analyzes** sensor data against configurable thresholds to detect crop stress conditions
- 💧 **Controls** an irrigation pump automatically based on soil moisture levels
- 🔔 **Generates alerts** for dry soil, extreme temperatures, low water, and other critical conditions
- 📊 **Visualizes** everything on a beautiful real-time web dashboard with live charts
- 📝 **Logs** all data to CSV for analysis and reporting

> **Note:** This project is designed for students and IoT learners who may not have physical hardware. It uses **Python-based virtual simulation** as the primary approach, with **Arduino/Wokwi code** provided as a bonus.

---

## ❓ Problem Statement

Agriculture faces critical challenges:

- **20-30% crop losses** due to improper irrigation timing
- **Manual monitoring** is labor-intensive, error-prone, and weather-dependent
- **Late detection** of soil dryness, heat stress, and water shortages leads to crop failure
- **Water wastage** from inefficient irrigation without soil moisture data
- **Small-scale farmers** lack access to expensive precision agriculture technology

### How This System Solves It

| Problem | Solution |
|---------|----------|
| Missed watering | Automatic pump control based on soil moisture |
| Weather damage | Real-time temperature & humidity alerts |
| Water waste | Smart irrigation with moisture thresholds |
| Manual checking | 24/7 automated monitoring + dashboard |
| Late response | Instant alerts for critical conditions |

---

## 🔧 IoT Concepts Used

| Concept | Implementation |
|---------|---------------|
| **Perception Layer** | Sensors (soil moisture, DHT11, LDR, water level) |
| **Network Layer** | Serial/HTTP communication, Flask API |
| **Application Layer** | Web dashboard, alert system, data logging |
| **Edge Computing** | Local threshold processing and decisions |
| **Actuator Control** | Automated water pump ON/OFF |
| **Data Logging** | CSV time-series storage |
| **Real-time Visualization** | Chart.js live updating charts |
| **Alert System** | Multi-severity alerts with cooldown |

---

## ✨ Features

### 🌿 Core Features
- ✅ 5-sensor monitoring (soil moisture, temperature, humidity, light, water level)
- ✅ Configurable threshold-based alert system
- ✅ Automatic irrigation pump control with hysteresis
- ✅ CSV data logging with timestamps
- ✅ Console output with formatted readings

### 📊 Dashboard
- ✅ Real-time web dashboard (Flask + Chart.js)
- ✅ Live sensor gauge cards with animated progress bars
- ✅ Historical line charts (Sensor History + Temp/Humidity)
- ✅ Alert notification panel
- ✅ Pump status indicator with animations
- ✅ System status badge (Normal/Warning/Critical)
- ✅ Premium dark theme with glassmorphism design

### 🎬 Simulation
- ✅ 5 realistic scenarios (Normal, Drought, Heatwave, Low Water, Rainy)
- ✅ Auto-cycling between scenarios to demonstrate all conditions
- ✅ Gaussian noise for realistic sensor readings
- ✅ Arduino/Wokwi code for hardware simulation

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    SENSOR / INPUT LAYER                      │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────┐ ┌──────┐ │
│  │Soil Moist│ │Temp/Humid│ │  Light   │ │Water  │ │ Rain │ │
│  │  Sensor  │ │ DHT11/22 │ │  (LDR)   │ │Level  │ │Sensor│ │
│  └────┬─────┘ └────┬─────┘ └────┬─────┘ └───┬───┘ └──┬───┘ │
└───────┼────────────┼────────────┼────────────┼────────┼──────┘
        ▼            ▼            ▼            ▼        ▼
┌─────────────────────────────────────────────────────────────┐
│              PROCESSING / CONTROL LAYER                      │
│  • Read sensor values          • Compare thresholds          │
│  • Make irrigation decisions   • Generate alerts             │
│  • Log data to CSV             • Control pump ON/OFF         │
└──────────────────────────┬──────────────────────────────────┘
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                  APPLICATION / OUTPUT LAYER                   │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────────────┐  │
│  │ Web Dashboard │  │  CSV / Logs  │  │  Console Alerts   │  │
│  │ (Flask+Charts)│  │  (Data Export)│  │  (Terminal Output) │  │
│  └──────────────┘  └──────────────┘  └───────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Data Flow
```
Sensor Data → Simulator → Threshold Engine → Decision
                                                │
                    ┌───────────────────────────┤
                    ▼                           ▼
              Alert Manager              Pump Controller
                    │                           │
                    ▼                           ▼
              Dashboard ◄── Flask API ──► Data Logger (CSV)
```

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.8+ |
| **Web Framework** | Flask 3.0 |
| **Frontend** | HTML5, CSS3 (dark theme), JavaScript |
| **Charts** | Chart.js 4.x |
| **Data Storage** | CSV files |
| **Hardware Code** | Arduino C++ (Wokwi compatible) |
| **Font** | Inter (Google Fonts) |

---

## 📦 Hardware/Simulation Components

| Component | Real Hardware | Simulation Equivalent |
|-----------|--------------|----------------------|
| Microcontroller | Arduino UNO / ESP32 | Python script |
| Soil Moisture | Capacitive soil sensor | Random generator with scenarios |
| Temperature | DHT11 / DHT22 | Simulated Gaussian values |
| Humidity | DHT11 / DHT22 | Simulated Gaussian values |
| Light | LDR + resistor | Simulated lux values |
| Water Level | Float sensor | Simulated percentage |
| Pump | DC pump + relay module | Boolean ON/OFF state |
| Dashboard | LCD / OLED | Flask web dashboard |

---

## 📁 Folder Structure

```
IoT-Enabled-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/
│   └── smart_agriculture.ino       # Arduino/Wokwi sketch
│
├── python_simulation/
│   ├── __init__.py                 # Package marker
│   ├── config.py                   # Thresholds & settings
│   ├── sensor_simulator.py         # Virtual sensor engine
│   ├── threshold_engine.py         # Decision logic
│   ├── alert_manager.py            # Alert handling
│   └── data_logger.py              # CSV logging
│
├── dashboard/
│   ├── app.py                      # Flask web server
│   ├── templates/
│   │   └── index.html              # Dashboard UI
│   └── static/
│       ├── css/style.css           # Dark theme styling
│       └── js/dashboard.js         # Real-time chart logic
│
├── data/
│   └── sensor_data.csv             # Logged sensor readings
│
├── outputs/                        # Sample output files
├── images/                         # Screenshots
├── circuit_diagram/                # Wokwi/Tinkercad diagrams
│
├── docs/
│   ├── PROJECT_EXPLANATION.md      # Detailed project docs
│   ├── INTERVIEW_PREP.md           # Interview Q&A
│   └── SETUP_GUIDE.md             # Installation guide
│
├── README.md                       # This file
├── main.py                         # Main entry point
├── requirements.txt                # Python dependencies
├── .gitignore                      # Git ignore rules
└── .env.example                    # Environment template
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (for version control)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/IoT-Enabled-Smart-Agriculture-Monitoring-System.git
cd IoT-Enabled-Smart-Agriculture-Monitoring-System

# 2. Create virtual environment (recommended)
python -m venv venv

# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Option 1: Full System (Simulation + Dashboard)
```bash
python main.py
```
- Simulation runs in background, printing sensor data to console
- Dashboard opens at **http://localhost:5000**
- Press `Ctrl+C` to stop

### Option 2: Console Only (No Dashboard)
```bash
python main.py --console
```

### Option 3: Quick Demo (10 readings)
```bash
python main.py --demo
```

### Option 4: Custom Reading Count
```bash
python main.py --console --readings 20
```

### Expected Output (Console)
```
🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾
  🚀 IoT Smart Agriculture Monitoring System
  📡 Starting sensor simulation...
  📊 Data logging to: data/sensor_data.csv
🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾

============================================================
  📡 SENSOR READING #1
  🕐 Time: 2026-06-14 08:30:00
  🎬 Scenario: 🌿 Normal Conditions
============================================================
  🌱 Soil Moisture  :    55.2 %
  🌡️  Temperature    :    28.7 °C
  💨 Humidity       :    62.3 %
  ☀️  Light Intensity:   520.0 lux
  💧 Water Level    :    72.5 %
------------------------------------------------------------

  🟢 System Status: NORMAL
  ✅ No alerts — all values within normal range

  ⚫ Water Pump: OFF
     Reason: System starting — pump OFF
------------------------------------------------------------
```

---

## 📊 Dashboard

The web dashboard provides a **premium dark-themed interface** with:

| Feature | Description |
|---------|-------------|
| **Sensor Cards** | 5 cards with animated gauge bars and real-time values |
| **Pump Status** | Animated ON/OFF indicator with reason display |
| **System Status** | Color-coded badge (Green/Yellow/Red) |
| **Scenario Display** | Shows current simulation scenario |
| **Line Charts** | Soil moisture, water level, light history |
| **Temp/Humidity Chart** | Dual-axis temperature and humidity trends |
| **Alert Panel** | Scrollable list of recent alerts with timestamps |
| **Responsive Design** | Works on desktop, tablet, and mobile |

**Access:** Open `http://localhost:5000` after running `python main.py`

---

## 🔌 Arduino/Wokwi Simulation

### Using Wokwi Online Simulator

1. Go to [https://wokwi.com](https://wokwi.com)
2. Create a new **Arduino UNO** project
3. Copy the code from `arduino_code/smart_agriculture.ino`
4. Add components:
   - 3 Potentiometers (soil moisture, light, water level)
   - 3 LEDs (green, yellow, red) with 220Ω resistors
   - 1 LED for pump simulation
5. Connect as per pin definitions in the code
6. Run simulation and adjust potentiometers
7. Watch Serial Monitor for readings and alerts

### Pin Connections

| Component | Pin |
|-----------|-----|
| Soil Moisture (Pot) | A0 |
| LDR / Light (Pot) | A1 |
| Water Level (Pot) | A2 |
| Relay / Pump LED | 7 |
| Green LED (Normal) | 8 |
| Yellow LED (Warning) | 9 |
| Red LED (Critical) | 10 |

---

## 📋 Sample Output

### Sample Sensor Data (CSV)
```csv
timestamp,reading_number,soil_moisture,temperature,humidity,light_intensity,water_level,pump_status,system_status,alerts,scenario
2026-06-14 08:30:00,1,55.2,28.7,62.3,520.0,72.5,OFF,NORMAL,None,normal
2026-06-14 08:30:03,2,22.1,38.5,28.4,850.0,42.3,ON,WARNING,Low moisture!,drought
2026-06-14 08:30:06,3,15.8,43.2,22.1,920.0,35.7,ON,CRITICAL,Critical moisture!,drought
```

### Sample Alert Messages
```
⚠️ LOW SOIL MOISTURE: 22.1% (threshold: 30%)
🔥 HIGH TEMPERATURE: 43.2°C (threshold: 40°C) — Crop heat stress!
🚨 CRITICAL WATER LEVEL: 8.5% — Tank nearly empty! Refill immediately!
✅ Pump ON — Soil moisture LOW (22.1%). Irrigating until 65%
```

---

## 📸 Screenshots

> **Note:** Run the project and capture screenshots for the following:

1. **Project Folder Structure** — File explorer showing all folders
2. **Console Output** — Terminal with sensor readings and alerts
3. **Dashboard Overview** — Full dashboard with sensor cards and charts
4. **Alert State** — Dashboard during a drought/critical scenario
5. **Pump Active** — Dashboard showing pump ON with green glow
6. **CSV Data** — Open `data/sensor_data.csv` in a spreadsheet
7. **Wokwi Simulation** — Circuit with potentiometers and LEDs

Save screenshots to the `images/` folder and update this section.

---

## 📚 Learning Outcomes

After completing this project, you will understand:

- ✅ **IoT Architecture** — 3-layer IoT system design (Perception, Network, Application)
- ✅ **Sensor Integration** — Reading and interpreting environmental sensor data
- ✅ **Threshold Logic** — Implementing decision-making algorithms
- ✅ **Actuator Control** — Automated pump/relay control with safety checks
- ✅ **Data Logging** — Time-series CSV data storage and analysis
- ✅ **Web Dashboards** — Building real-time UIs with Flask and Chart.js
- ✅ **Alert Systems** — Multi-severity alerts with cooldown deduplication
- ✅ **Embedded Systems** — Arduino programming and hardware simulation
- ✅ **Python Modules** — Modular, object-oriented Python architecture
- ✅ **Git & GitHub** — Version control, branching, and project documentation

---

## 🎤 Interview Preparation

See [docs/INTERVIEW_PREP.md](docs/INTERVIEW_PREP.md) for:
- 10 common interview questions with strong answers
- "Explain your project" answer (HR + Technical versions)
- Technical deep-dive questions
- System design discussion points

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">

**Built with ❤️ for IoT learners and smart agriculture enthusiasts**

⭐ Star this repo if it helped you!

</div>
