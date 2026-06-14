"""
sensor_simulator.py — Virtual Sensor Data Generator
=====================================================
Simulates realistic sensor readings for:
  - Soil Moisture (%)
  - Temperature (°C)
  - Humidity (%)
  - Light Intensity (lux)
  - Water Level (%)

Cycles through realistic agricultural scenarios:
  1. Normal conditions
  2. Dry soil (drought)
  3. High temperature (heatwave)
  4. Low water level
  5. Wet/rainy conditions
"""

import random
import time
from python_simulation.config import SENSOR_RANGES, SIMULATION


class SensorSimulator:
    """
    Generates virtual sensor data that mimics real agricultural sensors.
    Uses scenarios to demonstrate different farming conditions.
    """

    # Define realistic scenarios for farming simulation
    SCENARIOS = {
        "normal": {
            "name": "🌿 Normal Conditions",
            "soil_moisture": (45, 65),
            "temperature": (25, 32),
            "humidity": (50, 70),
            "light_intensity": (400, 700),
            "water_level": (60, 85),
        },
        "drought": {
            "name": "🏜️ Drought / Dry Soil",
            "soil_moisture": (10, 28),     # Very low moisture
            "temperature": (35, 45),       # High temperature
            "humidity": (20, 35),          # Low humidity
            "light_intensity": (700, 950), # Bright sun
            "water_level": (30, 50),
        },
        "heatwave": {
            "name": "🔥 Heatwave",
            "soil_moisture": (25, 40),
            "temperature": (40, 48),       # Dangerously hot
            "humidity": (15, 30),
            "light_intensity": (800, 1000),
            "water_level": (20, 40),
        },
        "low_water": {
            "name": "💧 Low Water Level",
            "soil_moisture": (30, 50),
            "temperature": (28, 35),
            "humidity": (40, 55),
            "light_intensity": (300, 600),
            "water_level": (5, 18),        # Tank nearly empty
        },
        "rainy": {
            "name": "🌧️ Wet / Rainy",
            "soil_moisture": (70, 95),     # Very wet soil
            "temperature": (18, 25),       # Cool
            "humidity": (75, 95),          # Very humid
            "light_intensity": (50, 250),  # Cloudy
            "water_level": (80, 100),      # Tank full
        },
    }

    # Order in which scenarios cycle
    SCENARIO_ORDER = ["normal", "drought", "heatwave", "low_water", "rainy"]

    def __init__(self):
        """Initialize the sensor simulator."""
        self.reading_count = 0
        self.current_scenario_index = 0
        self.current_scenario = self.SCENARIO_ORDER[0]
        self.scenario_readings = 0
        self.pump_status = False  # Track pump state for water level simulation

    def get_current_scenario_name(self):
        """Return the display name of the current scenario."""
        return self.SCENARIOS[self.current_scenario]["name"]

    def _advance_scenario(self):
        """
        Move to the next scenario after a set number of readings.
        This cycles through all scenarios to demonstrate different conditions.
        """
        if not SIMULATION["enable_scenarios"]:
            return

        self.scenario_readings += 1
        if self.scenario_readings >= SIMULATION["scenario_duration_readings"]:
            self.scenario_readings = 0
            self.current_scenario_index = (
                (self.current_scenario_index + 1) % len(self.SCENARIO_ORDER)
            )
            self.current_scenario = self.SCENARIO_ORDER[self.current_scenario_index]

    def _generate_value(self, sensor_name):
        """
        Generate a realistic sensor value within the current scenario's range.
        Adds small random noise for realism.

        Args:
            sensor_name (str): Name of the sensor (e.g., 'soil_moisture')

        Returns:
            float: Simulated sensor reading, rounded to 1 decimal place
        """
        scenario = self.SCENARIOS[self.current_scenario]
        low, high = scenario[sensor_name]

        # Generate base value with Gaussian distribution for realism
        mid = (low + high) / 2
        spread = (high - low) / 4  # ~95% of values within range
        value = random.gauss(mid, spread)

        # Clamp to absolute sensor limits
        sensor_min = SENSOR_RANGES[sensor_name]["min"]
        sensor_max = SENSOR_RANGES[sensor_name]["max"]
        value = max(sensor_min, min(sensor_max, value))

        return round(value, 1)

    def read_sensors(self):
        """
        Generate a complete set of sensor readings.

        Returns:
            dict: Dictionary with all sensor values and metadata
                {
                    "soil_moisture": 45.2,
                    "temperature": 28.7,
                    "humidity": 55.3,
                    "light_intensity": 520.0,
                    "water_level": 72.5,
                    "scenario": "normal",
                    "scenario_name": "🌿 Normal Conditions",
                    "reading_number": 1,
                    "timestamp": "2026-06-14 08:30:00"
                }
        """
        self.reading_count += 1

        # Generate all sensor values
        data = {
            "soil_moisture": self._generate_value("soil_moisture"),
            "temperature": self._generate_value("temperature"),
            "humidity": self._generate_value("humidity"),
            "light_intensity": self._generate_value("light_intensity"),
            "water_level": self._generate_value("water_level"),
            "scenario": self.current_scenario,
            "scenario_name": self.get_current_scenario_name(),
            "reading_number": self.reading_count,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        }

        # Advance to next scenario if enough readings have been taken
        self._advance_scenario()

        return data

    def set_pump_status(self, status):
        """
        Update pump status (used for water level simulation feedback).

        Args:
            status (bool): True if pump is ON, False if OFF
        """
        self.pump_status = status

    def display_reading(self, data):
        """
        Print a formatted sensor reading to the console.

        Args:
            data (dict): Sensor reading dictionary from read_sensors()
        """
        print("\n" + "=" * 60)
        print(f"  📡 SENSOR READING #{data['reading_number']}")
        print(f"  🕐 Time: {data['timestamp']}")
        print(f"  🎬 Scenario: {data['scenario_name']}")
        print("=" * 60)
        print(f"  🌱 Soil Moisture  : {data['soil_moisture']:>7.1f} %")
        print(f"  🌡️  Temperature    : {data['temperature']:>7.1f} °C")
        print(f"  💨 Humidity       : {data['humidity']:>7.1f} %")
        print(f"  ☀️  Light Intensity: {data['light_intensity']:>7.1f} lux")
        print(f"  💧 Water Level    : {data['water_level']:>7.1f} %")
        print("-" * 60)


# ──────────────────────────────────────────────
# Standalone test
# ──────────────────────────────────────────────
if __name__ == "__main__":
    print("🧪 Testing Sensor Simulator...")
    sim = SensorSimulator()
    for i in range(5):
        reading = sim.read_sensors()
        sim.display_reading(reading)
        time.sleep(1)
    print("\n✅ Sensor simulator working correctly!")
