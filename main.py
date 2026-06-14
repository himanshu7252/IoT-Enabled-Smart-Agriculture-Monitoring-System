"""
main.py — IoT Smart Agriculture Monitoring System
====================================================
Main entry point that runs the complete system:
  1. Starts sensor simulation (background thread)
  2. Launches Flask web dashboard
  3. Logs all data to CSV
  4. Displays console output

Usage:
  python main.py              → Run simulation + dashboard
  python main.py --console    → Console only (no dashboard)
  python main.py --demo       → Quick 10-reading demo
"""

import argparse
import io
import os
import sys
import threading
import time

# ── Fix Windows console encoding for emoji/Unicode ──
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout = io.TextIOWrapper(
        sys.stdout.buffer, encoding="utf-8", errors="replace"
    )
    sys.stderr = io.TextIOWrapper(
        sys.stderr.buffer, encoding="utf-8", errors="replace"
    )

from python_simulation.sensor_simulator import SensorSimulator
from python_simulation.threshold_engine import ThresholdEngine
from python_simulation.alert_manager import AlertManager
from python_simulation.data_logger import DataLogger
from python_simulation.config import SIMULATION, DASHBOARD
from python_simulation.shared_state import latest_data, data_lock


def run_simulation(max_readings=0, console_output=True):
    """
    Run the sensor simulation loop.

    Args:
        max_readings (int): Number of readings before stopping (0 = infinite)
        console_output (bool): Whether to print readings to console
    """
    global latest_data

    # Initialize all components
    simulator = SensorSimulator()
    engine = ThresholdEngine()
    alert_manager = AlertManager()
    logger = DataLogger()

    # Clear old data for a fresh start
    logger.clear_data()

    print("\n" + "🌾" * 30)
    print("  🚀 IoT Smart Agriculture Monitoring System")
    print("  📡 Starting sensor simulation...")
    print("  📊 Data logging to: data/sensor_data.csv")
    print("🌾" * 30)

    reading_num = 0
    try:
        while True:
            reading_num += 1

            # Check if we've reached max readings
            if max_readings > 0 and reading_num > max_readings:
                break

            # Step 1: Read sensors
            sensor_data = simulator.read_sensors()

            # Step 2: Check thresholds and make decisions
            results = engine.check_thresholds(sensor_data)

            # Step 3: Process alerts (with cooldown)
            active_alerts = alert_manager.process_alerts(results["alerts"])

            # Step 4: Log data to CSV
            logger.log_reading(sensor_data, results)

            # Step 5: Update pump status on simulator
            simulator.set_pump_status(results["pump_status"])

            # Step 6: Update global state for dashboard
            with data_lock:
                latest_data["sensor"] = sensor_data
                latest_data["results"] = results
                latest_data["alerts"] = alert_manager.get_recent_alerts(20)
                latest_data["alert_summary"] = alert_manager.get_alert_summary()
                latest_data["pump_status"] = results["pump_status"]
                latest_data["system_status"] = results["system_status"]
                latest_data["scenario"] = sensor_data.get("scenario_name", "Unknown")
                latest_data["reading_count"] = reading_num

                # Maintain history for charts (last 50 readings)
                latest_data["history"].append({
                    "timestamp": sensor_data["timestamp"],
                    "soil_moisture": sensor_data["soil_moisture"],
                    "temperature": sensor_data["temperature"],
                    "humidity": sensor_data["humidity"],
                    "light_intensity": sensor_data["light_intensity"],
                    "water_level": sensor_data["water_level"],
                    "pump": results["pump_status"],
                    "status": results["system_status"],
                })
                if len(latest_data["history"]) > DASHBOARD["max_chart_points"]:
                    latest_data["history"] = latest_data["history"][-DASHBOARD["max_chart_points"]:]

            # Step 7: Console output
            if console_output:
                simulator.display_reading(sensor_data)
                engine.display_results(results)

                if active_alerts:
                    print(f"\n  🔔 NEW ALERTS: {len(active_alerts)}")
                    for a in active_alerts:
                        print(f"     [{a['severity']}] {a['message']}")

            # Wait before next reading
            time.sleep(SIMULATION["reading_interval_seconds"])

    except KeyboardInterrupt:
        print("\n\n⏹️  Simulation stopped by user.")

    # Final summary
    print("\n")
    alert_manager.display_summary()
    logger.display_stats()
    print("\n✅ Simulation complete. Data saved to data/sensor_data.csv")


def run_with_dashboard():
    """
    Run simulation in a background thread and Flask dashboard in the main thread.
    """
    # Import dashboard app here to avoid circular imports
    from dashboard.app import create_app

    # Start simulation in background thread
    sim_thread = threading.Thread(
        target=run_simulation,
        kwargs={"max_readings": 0, "console_output": True},
        daemon=True,
    )
    sim_thread.start()

    # Give simulation a moment to generate first reading
    time.sleep(2)

    # Start Flask dashboard (this blocks)
    print("\n" + "=" * 60)
    print("  🌐 Dashboard starting at: http://localhost:5000")
    print("  📡 Open in your browser to see live sensor data!")
    print("  ⏹️  Press Ctrl+C to stop")
    print("=" * 60 + "\n")

    app = create_app()
    app.run(
        host=DASHBOARD["host"],
        port=DASHBOARD["port"],
        debug=False,  # Debug=False when running with threads
        use_reloader=False,
    )


def main():
    """Parse arguments and run the appropriate mode."""
    parser = argparse.ArgumentParser(
        description="🌾 IoT Smart Agriculture Monitoring System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py              Run simulation + web dashboard
  python main.py --console    Console-only mode (no dashboard)
  python main.py --demo       Quick 10-reading demo
        """
    )
    parser.add_argument(
        "--console", action="store_true",
        help="Run in console-only mode without the web dashboard"
    )
    parser.add_argument(
        "--demo", action="store_true",
        help="Run a quick demo with 10 readings and exit"
    )
    parser.add_argument(
        "--readings", type=int, default=0,
        help="Number of readings before stopping (0 = infinite)"
    )

    args = parser.parse_args()

    if args.demo:
        print("🎬 Running quick demo (10 readings)...")
        run_simulation(max_readings=10, console_output=True)
    elif args.console:
        run_simulation(max_readings=args.readings, console_output=True)
    else:
        run_with_dashboard()


if __name__ == "__main__":
    main()
