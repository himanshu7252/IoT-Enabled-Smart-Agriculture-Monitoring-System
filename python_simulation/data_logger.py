"""
data_logger.py — CSV Data Logging Module
==========================================
Logs all sensor readings, pump status, and alerts to a CSV file.
Supports reading logged data back for dashboard display.
"""

import csv
import os
import time
from python_simulation.config import DATA_LOG


class DataLogger:
    """
    Logs sensor readings to a CSV file with timestamps.
    Creates the file with headers if it doesn't exist.
    """

    # CSV column headers
    HEADERS = [
        "timestamp",
        "reading_number",
        "soil_moisture",
        "temperature",
        "humidity",
        "light_intensity",
        "water_level",
        "pump_status",
        "system_status",
        "alerts",
        "scenario",
    ]

    def __init__(self, file_path=None):
        """
        Initialize the data logger.

        Args:
            file_path (str): Path to CSV file. Uses config default if None.
        """
        self.file_path = file_path or DATA_LOG["csv_file_path"]
        self.enabled = DATA_LOG["enable_logging"]
        self.rows_written = 0

        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)

        # Create CSV file with headers if it doesn't exist
        if not os.path.exists(self.file_path):
            self._write_headers()

    def _write_headers(self):
        """Write CSV header row to a new file."""
        with open(self.file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(self.HEADERS)

    def log_reading(self, sensor_data, threshold_results):
        """
        Log a single sensor reading with its threshold results.

        Args:
            sensor_data (dict): Sensor readings from SensorSimulator
            threshold_results (dict): Results from ThresholdEngine
        """
        if not self.enabled:
            return

        # Format alerts as a readable string
        alert_messages = "; ".join(
            a["message"] for a in threshold_results.get("alerts", [])
        )
        if not alert_messages:
            alert_messages = "None"

        row = [
            sensor_data.get("timestamp", time.strftime("%Y-%m-%d %H:%M:%S")),
            sensor_data.get("reading_number", 0),
            sensor_data.get("soil_moisture", 0),
            sensor_data.get("temperature", 0),
            sensor_data.get("humidity", 0),
            sensor_data.get("light_intensity", 0),
            sensor_data.get("water_level", 0),
            "ON" if threshold_results.get("pump_status", False) else "OFF",
            threshold_results.get("system_status", "UNKNOWN"),
            alert_messages,
            sensor_data.get("scenario", "unknown"),
        ]

        with open(self.file_path, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row)

        self.rows_written += 1

    def read_all_data(self):
        """
        Read all logged data from the CSV file.

        Returns:
            list: List of dictionaries, one per row
        """
        if not os.path.exists(self.file_path):
            return []

        data = []
        with open(self.file_path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Convert numeric fields
                for field in ["soil_moisture", "temperature", "humidity",
                              "light_intensity", "water_level", "reading_number"]:
                    try:
                        row[field] = float(row[field])
                    except (ValueError, KeyError):
                        row[field] = 0.0
                data.append(row)
        return data

    def read_recent_data(self, count=50):
        """
        Read the most recent N readings.

        Args:
            count (int): Number of recent readings to return

        Returns:
            list: Most recent readings (oldest first for charting)
        """
        all_data = self.read_all_data()
        return all_data[-count:]

    def get_stats(self):
        """
        Calculate summary statistics from logged data.

        Returns:
            dict: Min, max, average for each sensor
        """
        data = self.read_all_data()
        if not data:
            return {}

        sensors = ["soil_moisture", "temperature", "humidity",
                    "light_intensity", "water_level"]
        stats = {}

        for sensor in sensors:
            values = [row[sensor] for row in data if row[sensor] > 0]
            if values:
                stats[sensor] = {
                    "min": round(min(values), 1),
                    "max": round(max(values), 1),
                    "avg": round(sum(values) / len(values), 1),
                    "count": len(values),
                }
        return stats

    def clear_data(self):
        """Clear all logged data and re-create the file with headers."""
        self._write_headers()
        self.rows_written = 0

    def display_stats(self):
        """Print data logging statistics to console."""
        print(f"\n  📁 Data logged to: {self.file_path}")
        print(f"  📝 Total rows written this session: {self.rows_written}")

        stats = self.get_stats()
        if stats:
            print("\n  📊 Data Statistics:")
            for sensor, s in stats.items():
                print(f"    {sensor}: min={s['min']}, max={s['max']}, "
                      f"avg={s['avg']} ({s['count']} readings)")


# ──────────────────────────────────────────────
# Standalone test
# ──────────────────────────────────────────────
if __name__ == "__main__":
    print("🧪 Testing Data Logger...")
    logger = DataLogger(file_path="data/test_sensor_data.csv")
    logger.clear_data()

    # Log a test reading
    test_sensor = {
        "timestamp": "2026-06-14 08:30:00",
        "reading_number": 1,
        "soil_moisture": 25.5,
        "temperature": 35.2,
        "humidity": 45.0,
        "light_intensity": 600.0,
        "water_level": 72.0,
        "scenario": "drought",
    }
    test_results = {
        "pump_status": True,
        "system_status": "WARNING",
        "alerts": [{"message": "Low moisture!"}],
    }

    logger.log_reading(test_sensor, test_results)
    logger.display_stats()

    # Cleanup test file
    os.remove("data/test_sensor_data.csv")
    print("\n✅ Data logger working correctly!")
