"""
app.py — Flask Web Dashboard for Smart Agriculture System
=============================================================
Serves a real-time web dashboard with:
  - Live sensor gauges and charts
  - Alert notifications
  - Pump status indicator
  - Historical data charts (Chart.js)
  - REST API endpoints for AJAX updates
"""

import os
import sys
from flask import Flask, render_template, jsonify

# Add project root to path so we can import shared state
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from python_simulation.shared_state import latest_data, data_lock


def create_app():
    """
    Create and configure the Flask application.

    Returns:
        Flask: Configured Flask app instance
    """
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )

    # ── API: Get latest sensor data ──
    @app.route("/")
    def index():
        """Serve the main dashboard page."""
        return render_template("index.html")

    @app.route("/api/latest")
    def api_latest():
        """
        Return the latest sensor reading and system status.
        Called by the dashboard via AJAX every few seconds.
        """
        with data_lock:
            return jsonify({
                "sensor": latest_data.get("sensor", {}),
                "pump_status": latest_data.get("pump_status", False),
                "system_status": latest_data.get("system_status", "NORMAL"),
                "scenario": latest_data.get("scenario", "Starting..."),
                "reading_count": latest_data.get("reading_count", 0),
                "pump_reason": latest_data.get("results", {}).get("pump_reason", ""),
            })

    @app.route("/api/history")
    def api_history():
        """Return historical sensor data for charts."""
        with data_lock:
            return jsonify({
                "history": latest_data.get("history", []),
            })

    @app.route("/api/alerts")
    def api_alerts():
        """Return recent alerts and alert summary."""
        with data_lock:
            return jsonify({
                "alerts": latest_data.get("alerts", []),
                "summary": latest_data.get("alert_summary", {}),
            })

    return app


# ──────────────────────────────────────────────
# Standalone run (for development/testing)
# ──────────────────────────────────────────────
if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)
