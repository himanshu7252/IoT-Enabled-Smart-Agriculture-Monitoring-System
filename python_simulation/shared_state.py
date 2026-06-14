"""
shared_state.py — Thread-safe shared state between simulation and dashboard
=============================================================================
This module exists to solve the Python __main__ vs module import issue.
Both main.py and dashboard/app.py import from here, ensuring they share
the SAME data objects.
"""

import threading

# ──────────────────────────────────────────────
# Global state shared between simulation and dashboard
# ──────────────────────────────────────────────
latest_data = {
    "sensor": {},
    "results": {},
    "alerts": [],
    "history": [],
    "alert_summary": {},
    "stats": {},
    "pump_status": False,
    "system_status": "NORMAL",
    "scenario": "Starting...",
    "reading_count": 0,
}

data_lock = threading.Lock()
