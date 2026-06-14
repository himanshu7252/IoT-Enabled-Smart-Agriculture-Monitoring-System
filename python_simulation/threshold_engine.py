"""
threshold_engine.py — Threshold Checking & Irrigation Decision Engine
=======================================================================
Compares sensor readings against configured thresholds and decides:
  - Whether to turn the water pump ON or OFF
  - Which alerts to trigger
  - System status classification (NORMAL / WARNING / CRITICAL)
"""

from python_simulation.config import THRESHOLDS, PUMP_CONFIG


class ThresholdEngine:
    """
    Core decision-making engine for the smart agriculture system.
    Checks every sensor reading and produces actionable decisions.
    """

    def __init__(self):
        """Initialize the threshold engine with pump OFF."""
        self.pump_status = False   # False = OFF, True = ON
        self.pump_reason = "System starting — pump OFF"

    def check_thresholds(self, sensor_data):
        """
        Evaluate all sensor values against thresholds.

        Args:
            sensor_data (dict): Sensor readings from SensorSimulator

        Returns:
            dict: Results containing alerts list, pump decision, and status
                {
                    "alerts": [
                        {"sensor": "soil_moisture", "type": "LOW", "message": "...", "severity": "WARNING"},
                        ...
                    ],
                    "pump_action": "ON" | "OFF" | "NO_CHANGE",
                    "pump_status": True | False,
                    "pump_reason": "...",
                    "system_status": "NORMAL" | "WARNING" | "CRITICAL"
                }
        """
        alerts = []
        max_severity = "NORMAL"

        # ── Soil Moisture Checks ──
        if sensor_data["soil_moisture"] < THRESHOLDS["soil_moisture_low"]:
            severity = "CRITICAL" if sensor_data["soil_moisture"] < 20 else "WARNING"
            alerts.append({
                "sensor": "soil_moisture",
                "type": "LOW",
                "value": sensor_data["soil_moisture"],
                "threshold": THRESHOLDS["soil_moisture_low"],
                "message": f"⚠️ LOW SOIL MOISTURE: {sensor_data['soil_moisture']}% "
                           f"(threshold: {THRESHOLDS['soil_moisture_low']}%)",
                "severity": severity,
            })
            max_severity = self._higher_severity(max_severity, severity)

        elif sensor_data["soil_moisture"] > THRESHOLDS["soil_moisture_high"]:
            alerts.append({
                "sensor": "soil_moisture",
                "type": "HIGH",
                "value": sensor_data["soil_moisture"],
                "threshold": THRESHOLDS["soil_moisture_high"],
                "message": f"💦 HIGH SOIL MOISTURE: {sensor_data['soil_moisture']}% "
                           f"(threshold: {THRESHOLDS['soil_moisture_high']}%) — Overwatering risk!",
                "severity": "WARNING",
            })
            max_severity = self._higher_severity(max_severity, "WARNING")

        # ── Temperature Checks ──
        if sensor_data["temperature"] > THRESHOLDS["temperature_high"]:
            severity = "CRITICAL" if sensor_data["temperature"] > 45 else "WARNING"
            alerts.append({
                "sensor": "temperature",
                "type": "HIGH",
                "value": sensor_data["temperature"],
                "threshold": THRESHOLDS["temperature_high"],
                "message": f"🔥 HIGH TEMPERATURE: {sensor_data['temperature']}°C "
                           f"(threshold: {THRESHOLDS['temperature_high']}°C) — Crop heat stress!",
                "severity": severity,
            })
            max_severity = self._higher_severity(max_severity, severity)

        elif sensor_data["temperature"] < THRESHOLDS["temperature_low"]:
            alerts.append({
                "sensor": "temperature",
                "type": "LOW",
                "value": sensor_data["temperature"],
                "threshold": THRESHOLDS["temperature_low"],
                "message": f"❄️ LOW TEMPERATURE: {sensor_data['temperature']}°C "
                           f"(threshold: {THRESHOLDS['temperature_low']}°C) — Cold stress!",
                "severity": "WARNING",
            })
            max_severity = self._higher_severity(max_severity, "WARNING")

        # ── Humidity Checks ──
        if sensor_data["humidity"] < THRESHOLDS["humidity_low"]:
            alerts.append({
                "sensor": "humidity",
                "type": "LOW",
                "value": sensor_data["humidity"],
                "threshold": THRESHOLDS["humidity_low"],
                "message": f"🌵 LOW HUMIDITY: {sensor_data['humidity']}% "
                           f"(threshold: {THRESHOLDS['humidity_low']}%)",
                "severity": "WARNING",
            })
            max_severity = self._higher_severity(max_severity, "WARNING")

        elif sensor_data["humidity"] > THRESHOLDS["humidity_high"]:
            alerts.append({
                "sensor": "humidity",
                "type": "HIGH",
                "value": sensor_data["humidity"],
                "threshold": THRESHOLDS["humidity_high"],
                "message": f"🍄 HIGH HUMIDITY: {sensor_data['humidity']}% "
                           f"(threshold: {THRESHOLDS['humidity_high']}%) — Fungal disease risk!",
                "severity": "WARNING",
            })
            max_severity = self._higher_severity(max_severity, "WARNING")

        # ── Light Intensity Check ──
        if sensor_data["light_intensity"] < THRESHOLDS["light_low"]:
            alerts.append({
                "sensor": "light_intensity",
                "type": "LOW",
                "value": sensor_data["light_intensity"],
                "threshold": THRESHOLDS["light_low"],
                "message": f"🌑 LOW LIGHT: {sensor_data['light_intensity']} lux "
                           f"(threshold: {THRESHOLDS['light_low']} lux) — Insufficient sunlight!",
                "severity": "WARNING",
            })
            max_severity = self._higher_severity(max_severity, "WARNING")

        # ── Water Level Checks ──
        if sensor_data["water_level"] < THRESHOLDS["water_level_critical"]:
            alerts.append({
                "sensor": "water_level",
                "type": "CRITICAL",
                "value": sensor_data["water_level"],
                "threshold": THRESHOLDS["water_level_critical"],
                "message": f"🚨 CRITICAL WATER LEVEL: {sensor_data['water_level']}% "
                           f"— Tank nearly empty! Refill immediately!",
                "severity": "CRITICAL",
            })
            max_severity = self._higher_severity(max_severity, "CRITICAL")

        elif sensor_data["water_level"] < THRESHOLDS["water_level_low"]:
            alerts.append({
                "sensor": "water_level",
                "type": "LOW",
                "value": sensor_data["water_level"],
                "threshold": THRESHOLDS["water_level_low"],
                "message": f"💧 LOW WATER LEVEL: {sensor_data['water_level']}% "
                           f"(threshold: {THRESHOLDS['water_level_low']}%) — Refill tank soon!",
                "severity": "WARNING",
            })
            max_severity = self._higher_severity(max_severity, "WARNING")

        # ── Pump Decision ──
        pump_action = self._decide_pump(sensor_data)

        return {
            "alerts": alerts,
            "pump_action": pump_action,
            "pump_status": self.pump_status,
            "pump_reason": self.pump_reason,
            "system_status": max_severity,
        }

    def _decide_pump(self, sensor_data):
        """
        Decide whether to turn the irrigation pump ON, OFF, or leave unchanged.

        Logic:
          - Turn ON  if soil moisture < threshold AND water tank has enough water
          - Turn OFF if soil moisture > threshold OR water tank is too low
          - Otherwise, no change

        Args:
            sensor_data (dict): Current sensor readings

        Returns:
            str: "ON", "OFF", or "NO_CHANGE"
        """
        soil = sensor_data["soil_moisture"]
        water = sensor_data["water_level"]

        # Safety: Don't pump if water tank is too low
        if water < PUMP_CONFIG["min_water_level_to_pump"]:
            if self.pump_status:
                self.pump_status = False
                self.pump_reason = (
                    f"🛑 Pump OFF — Water tank too low ({water}%). "
                    f"Minimum required: {PUMP_CONFIG['min_water_level_to_pump']}%"
                )
                return "OFF"
            return "NO_CHANGE"

        # Turn pump ON if soil is too dry
        if soil < PUMP_CONFIG["auto_on_moisture_below"] and not self.pump_status:
            self.pump_status = True
            self.pump_reason = (
                f"✅ Pump ON — Soil moisture LOW ({soil}%). "
                f"Irrigating until moisture reaches {PUMP_CONFIG['auto_off_moisture_above']}%"
            )
            return "ON"

        # Turn pump OFF if soil is wet enough
        if soil > PUMP_CONFIG["auto_off_moisture_above"] and self.pump_status:
            self.pump_status = False
            self.pump_reason = (
                f"⏹️ Pump OFF — Soil moisture adequate ({soil}%). "
                f"Target reached: {PUMP_CONFIG['auto_off_moisture_above']}%"
            )
            return "OFF"

        return "NO_CHANGE"

    @staticmethod
    def _higher_severity(current, new):
        """
        Return the higher severity level.

        Args:
            current (str): Current severity (NORMAL/WARNING/CRITICAL)
            new (str): New severity to compare

        Returns:
            str: The higher severity level
        """
        levels = {"NORMAL": 0, "WARNING": 1, "CRITICAL": 2}
        if levels.get(new, 0) > levels.get(current, 0):
            return new
        return current

    def display_results(self, results):
        """
        Print threshold check results to the console.

        Args:
            results (dict): Results from check_thresholds()
        """
        # System status
        status_icon = {
            "NORMAL": "🟢",
            "WARNING": "🟡",
            "CRITICAL": "🔴"
        }
        icon = status_icon.get(results["system_status"], "⚪")
        print(f"\n  {icon} System Status: {results['system_status']}")

        # Alerts
        if results["alerts"]:
            print(f"\n  ⚡ ALERTS ({len(results['alerts'])}):")
            for alert in results["alerts"]:
                print(f"     {alert['message']}")
        else:
            print("  ✅ No alerts — all values within normal range")

        # Pump status
        pump_icon = "🔵" if results["pump_status"] else "⚫"
        pump_text = "ON (irrigating)" if results["pump_status"] else "OFF"
        print(f"\n  {pump_icon} Water Pump: {pump_text}")
        print(f"     Reason: {results['pump_reason']}")
        print("-" * 60)


# ──────────────────────────────────────────────
# Standalone test
# ──────────────────────────────────────────────
if __name__ == "__main__":
    print("🧪 Testing Threshold Engine...")
    engine = ThresholdEngine()

    # Test with dry soil
    test_data = {
        "soil_moisture": 22.0,
        "temperature": 38.5,
        "humidity": 45.0,
        "light_intensity": 650.0,
        "water_level": 55.0,
    }
    results = engine.check_thresholds(test_data)
    engine.display_results(results)
    print("\n✅ Threshold engine working correctly!")
