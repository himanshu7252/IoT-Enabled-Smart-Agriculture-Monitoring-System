"""
config.py — Central Configuration for Smart Agriculture System
================================================================
All sensor thresholds, ranges, and system settings are defined here.
Modify these values to tune the system for different crops or climates.
"""

# ──────────────────────────────────────────────
# SENSOR VALUE RANGES (for simulation)
# These define realistic min/max for each sensor
# ──────────────────────────────────────────────

SENSOR_RANGES = {
    "soil_moisture": {
        "min": 10,      # Very dry soil (%)
        "max": 95,      # Saturated soil (%)
        "unit": "%"
    },
    "temperature": {
        "min": 15,      # Cool night (°C)
        "max": 48,      # Hot afternoon (°C)
        "unit": "°C"
    },
    "humidity": {
        "min": 20,      # Dry air (%)
        "max": 95,      # Very humid (%)
        "unit": "%"
    },
    "light_intensity": {
        "min": 50,      # Cloudy/night (lux)
        "max": 1000,    # Bright sunlight (lux)
        "unit": "lux"
    },
    "water_level": {
        "min": 5,       # Nearly empty tank (%)
        "max": 100,     # Full tank (%)
        "unit": "%"
    }
}

# ──────────────────────────────────────────────
# ALERT THRESHOLDS
# When a sensor crosses these values, an alert fires
# ──────────────────────────────────────────────

THRESHOLDS = {
    "soil_moisture_low": 30,       # Below 30% → soil is too dry
    "soil_moisture_high": 80,      # Above 80% → soil is too wet (overwatering)
    "temperature_high": 40,        # Above 40°C → heat stress for crops
    "temperature_low": 18,         # Below 18°C → cold stress
    "humidity_low": 25,            # Below 25% → air too dry
    "humidity_high": 85,           # Above 85% → fungal risk
    "light_low": 200,              # Below 200 lux → insufficient light
    "water_level_low": 20,         # Below 20% → refill tank soon
    "water_level_critical": 10,    # Below 10% → tank nearly empty!
}

# ──────────────────────────────────────────────
# IRRIGATION (PUMP) CONTROL
# ──────────────────────────────────────────────

PUMP_CONFIG = {
    "auto_on_moisture_below": 30,   # Turn pump ON when soil moisture < 30%
    "auto_off_moisture_above": 65,  # Turn pump OFF when soil moisture > 65%
    "min_water_level_to_pump": 15,  # Don't pump if tank below 15%
}

# ──────────────────────────────────────────────
# SIMULATION SETTINGS
# ──────────────────────────────────────────────

SIMULATION = {
    "reading_interval_seconds": 3,   # Time between sensor readings
    "total_readings": 0,             # 0 = run indefinitely
    "enable_scenarios": True,        # Cycle through dry/wet/hot scenarios
    "scenario_duration_readings": 8, # Readings per scenario before switching
}

# ──────────────────────────────────────────────
# DATA LOGGING
# ──────────────────────────────────────────────

DATA_LOG = {
    "csv_file_path": "data/sensor_data.csv",
    "enable_logging": True,
}

# ──────────────────────────────────────────────
# DASHBOARD SETTINGS
# ──────────────────────────────────────────────

DASHBOARD = {
    "host": "0.0.0.0",
    "port": 5000,
    "debug": False,
    "max_chart_points": 50,  # Max data points shown on charts
}

# ──────────────────────────────────────────────
# OPTIONAL: THINGSPEAK CLOUD
# ──────────────────────────────────────────────

THINGSPEAK = {
    "enabled": False,
    "api_key": "",           # Set via .env file
    "channel_id": "",
    "base_url": "https://api.thingspeak.com/update",
}
