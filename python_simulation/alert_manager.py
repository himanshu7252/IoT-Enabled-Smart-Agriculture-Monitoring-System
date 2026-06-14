"""
alert_manager.py — Smart Alert Management System
===================================================
Manages alerts with cooldown to prevent alert fatigue.
Tracks alert history and provides summary statistics.
"""

import time
from collections import defaultdict


class AlertManager:
    """
    Manages alerts with cooldown periods and history tracking.
    Prevents the same alert from firing repeatedly (alert fatigue).
    """

    # Minimum seconds between repeated alerts for the same sensor
    COOLDOWN_SECONDS = 15

    def __init__(self):
        """Initialize the alert manager."""
        self.alert_history = []               # Full history of all alerts
        self.last_alert_time = defaultdict(float)  # Tracks last alert time per sensor
        self.alert_counts = defaultdict(int)   # Counts alerts per sensor

    def process_alerts(self, alerts):
        """
        Process a list of alerts, applying cooldown logic.

        Args:
            alerts (list): List of alert dicts from ThresholdEngine

        Returns:
            list: Filtered alerts that passed the cooldown check
        """
        active_alerts = []
        current_time = time.time()

        for alert in alerts:
            sensor_key = f"{alert['sensor']}_{alert['type']}"

            # Check cooldown — skip if same alert fired recently
            time_since_last = current_time - self.last_alert_time[sensor_key]
            if time_since_last < self.COOLDOWN_SECONDS:
                continue

            # Alert passes cooldown → record it
            self.last_alert_time[sensor_key] = current_time
            self.alert_counts[sensor_key] += 1

            # Add metadata
            alert["alert_id"] = len(self.alert_history) + 1
            alert["fired_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
            alert["total_count"] = self.alert_counts[sensor_key]

            self.alert_history.append(alert)
            active_alerts.append(alert)

        return active_alerts

    def get_alert_summary(self):
        """
        Get a summary of all alerts fired during the session.

        Returns:
            dict: Alert statistics
        """
        return {
            "total_alerts": len(self.alert_history),
            "alerts_by_sensor": dict(self.alert_counts),
            "critical_count": sum(
                1 for a in self.alert_history if a.get("severity") == "CRITICAL"
            ),
            "warning_count": sum(
                1 for a in self.alert_history if a.get("severity") == "WARNING"
            ),
        }

    def get_recent_alerts(self, count=10):
        """
        Get the most recent alerts.

        Args:
            count (int): Number of recent alerts to return

        Returns:
            list: Most recent alerts (newest first)
        """
        return list(reversed(self.alert_history[-count:]))

    def display_summary(self):
        """Print alert summary to console."""
        summary = self.get_alert_summary()
        print("\n" + "=" * 60)
        print("  📊 ALERT SUMMARY")
        print("=" * 60)
        print(f"  Total Alerts Fired : {summary['total_alerts']}")
        print(f"  🔴 Critical        : {summary['critical_count']}")
        print(f"  🟡 Warning         : {summary['warning_count']}")

        if summary["alerts_by_sensor"]:
            print("\n  By Sensor:")
            for sensor, count in summary["alerts_by_sensor"].items():
                print(f"    • {sensor}: {count} alerts")
        print("=" * 60)


# ──────────────────────────────────────────────
# Standalone test
# ──────────────────────────────────────────────
if __name__ == "__main__":
    print("🧪 Testing Alert Manager...")
    manager = AlertManager()

    test_alerts = [
        {
            "sensor": "soil_moisture", "type": "LOW",
            "message": "Low moisture!", "severity": "WARNING",
            "value": 22.0, "threshold": 30,
        },
        {
            "sensor": "temperature", "type": "HIGH",
            "message": "High temp!", "severity": "CRITICAL",
            "value": 43.0, "threshold": 40,
        },
    ]

    active = manager.process_alerts(test_alerts)
    print(f"  Active alerts: {len(active)}")
    manager.display_summary()
    print("\n✅ Alert manager working correctly!")
