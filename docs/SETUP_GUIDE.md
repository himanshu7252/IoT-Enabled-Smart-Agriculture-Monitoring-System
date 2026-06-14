# 🛠️ Setup Guide — IoT Smart Agriculture Monitoring System

Complete installation and setup instructions for all platforms.

---

## Table of Contents
- [Python Setup (Primary)](#-python-setup-primary)
- [Arduino IDE Setup](#-arduino-ide-setup)
- [Wokwi Simulation Setup](#-wokwi-online-simulation)
- [Tinkercad Simulation Setup](#-tinkercad-simulation)
- [Dashboard Platform Setup](#-dashboard-platform-setup)
- [ThingSpeak Setup (Optional)](#-thingspeak-setup-optional)
- [Troubleshooting](#-troubleshooting)

---

## 🐍 Python Setup (Primary)

### Step 1: Install Python

**Windows:**
1. Download from [python.org/downloads](https://www.python.org/downloads/)
2. **IMPORTANT**: Check ✅ "Add Python to PATH" during installation
3. Verify: Open Command Prompt and run:
   ```cmd
   python --version
   pip --version
   ```

**macOS:**
```bash
# Using Homebrew
brew install python3

# Verify
python3 --version
pip3 --version
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv

# Verify
python3 --version
pip3 --version
```

### Step 2: Clone the Project

```bash
git clone https://github.com/YOUR_USERNAME/IoT-Enabled-Smart-Agriculture-Monitoring-System.git
cd IoT-Enabled-Smart-Agriculture-Monitoring-System
```

### Step 3: Create Virtual Environment

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**Required packages:**
| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.0+ | Web dashboard server |
| requests | 2.31+ | HTTP requests (optional cloud) |

### Step 5: Run the Project

```bash
# Full system with dashboard
python main.py

# Console only
python main.py --console

# Quick demo (10 readings)
python main.py --demo
```

---

## 🔌 Arduino IDE Setup

### Step 1: Download Arduino IDE

1. Go to [arduino.cc/en/software](https://www.arduino.cc/en/software)
2. Download for your OS (Windows/Mac/Linux)
3. Install and open

### Step 2: Board Setup

**For Arduino UNO:**
- Board is built-in, no extra setup needed
- Go to: `Tools → Board → Arduino AVR Boards → Arduino UNO`

**For ESP32:**
1. Go to: `File → Preferences`
2. In "Additional Board Manager URLs", add:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
3. Go to: `Tools → Board → Board Manager`
4. Search "ESP32" → Install `esp32 by Espressif Systems`
5. Select: `Tools → Board → ESP32 Dev Module`

### Step 3: Install Libraries (if using real sensors)

Go to: `Sketch → Include Library → Manage Libraries`

| Library | What For |
|---------|----------|
| DHT sensor library (by Adafruit) | Temperature & humidity |
| Adafruit Unified Sensor | Required by DHT library |

### Step 4: Upload Code

1. Open `arduino_code/smart_agriculture.ino` in Arduino IDE
2. Select the correct board and port
3. Click the Upload button (→)
4. Open `Tools → Serial Monitor` (baud rate: 9600)

---

## 🌐 Wokwi Online Simulation

Wokwi lets you simulate Arduino/ESP32 circuits in your browser — **no hardware needed!**

### Step 1: Create Account
1. Go to [wokwi.com](https://wokwi.com)
2. Sign up (free account)

### Step 2: Create Project
1. Click **"New Project"**
2. Select **"Arduino UNO"**

### Step 3: Add Components
Click the **"+"** button to add:

| Component | Simulates |
|-----------|-----------|
| Potentiometer × 3 | Soil moisture, light, water level |
| LED (Green) × 1 | Normal status indicator |
| LED (Yellow) × 1 | Warning indicator |
| LED (Red) × 1 | Critical alert indicator |
| LED (Blue) × 1 | Water pump |
| Resistor (220Ω) × 4 | LED current limiting |

### Step 4: Wire Connections
| From | To |
|------|-----|
| Potentiometer 1 (wiper) | A0 |
| Potentiometer 2 (wiper) | A1 |
| Potentiometer 3 (wiper) | A2 |
| Green LED (+) → Resistor → | Pin 8 |
| Yellow LED (+) → Resistor → | Pin 9 |
| Red LED (+) → Resistor → | Pin 10 |
| Blue LED (+) → Resistor → | Pin 7 |
| All LED (-) and Pot ends | GND |
| All Pot VCC | 5V |

### Step 5: Paste Code
1. Copy everything from `arduino_code/smart_agriculture.ino`
2. Paste into the Wokwi code editor
3. Click **▶ Start Simulation**

### Step 6: Test
- **Turn potentiometer 1 low** → Watch soil moisture drop → Pump LED turns on
- **Watch Serial Monitor** for readings and alerts
- **Take screenshots** for your GitHub repo!

---

## 🔧 Tinkercad Simulation

### Step 1: Setup
1. Go to [tinkercad.com](https://www.tinkercad.com/)
2. Create account → Go to **Circuits** section
3. Click **"Create New Circuit"**

### Step 2: Build
- Drag an **Arduino UNO** onto the breadboard
- Add potentiometers, LEDs, and resistors
- Wire as per pin connections above
- Paste code into the code editor
- Click **"Start Simulation"**

---

## 📊 Dashboard Platform Setup

### Local Flask Dashboard (Default)
The dashboard runs automatically when you start the project:
```bash
python main.py
# Open: http://localhost:5000
```

No additional setup required — Flask and Chart.js handle everything.

---

## ☁️ ThingSpeak Setup (Optional)

ThingSpeak is a free IoT cloud platform for storing and visualizing data.

### Step 1: Create Account
1. Go to [thingspeak.com](https://thingspeak.com/)
2. Sign up with MathWorks account (free)

### Step 2: Create Channel
1. Click **"New Channel"**
2. Configure fields:
   - Field 1: Soil Moisture
   - Field 2: Temperature
   - Field 3: Humidity
   - Field 4: Light Intensity
   - Field 5: Water Level
   - Field 6: Pump Status
3. Save channel

### Step 3: Get API Key
1. Go to your channel → **API Keys** tab
2. Copy the **Write API Key**
3. Add to your `.env` file:
   ```
   THINGSPEAK_API_KEY=your_key_here
   THINGSPEAK_CHANNEL_ID=your_channel_id
   ```

### Step 4: Enable in Config
In `python_simulation/config.py`, set:
```python
THINGSPEAK = {
    "enabled": True,
    "api_key": "your_key_here",
    ...
}
```

---

## ❓ Troubleshooting

| Problem | Solution |
|---------|----------|
| `python` not found | Use `python3` on Mac/Linux, or reinstall with PATH |
| `ModuleNotFoundError: flask` | Run `pip install -r requirements.txt` |
| Port 5000 in use | Change port in `python_simulation/config.py` |
| Dashboard not loading | Wait 3 seconds after starting, then refresh |
| CSV not created | Check `data/` folder exists (auto-created on first run) |
| Arduino compile error | Remove `#include <DHT.h>` if not using real DHT sensor |
| Wokwi serial not showing | Click on Serial Monitor at bottom of Wokwi |

---

## 📋 System Requirements

| Requirement | Minimum |
|------------|---------|
| Python | 3.8+ |
| RAM | 512 MB |
| Disk Space | 50 MB |
| Browser | Chrome/Firefox/Edge (modern) |
| OS | Windows 10+, macOS 10.15+, Ubuntu 20.04+ |
