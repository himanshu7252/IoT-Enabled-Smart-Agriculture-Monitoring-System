/**
 * dashboard.js — Real-time Dashboard Controller
 * ================================================
 * Fetches sensor data from Flask API every 3 seconds
 * and updates gauge cards, charts, and alerts.
 */

// ═══════════════════════════════════════════
// CONFIGURATION
// ═══════════════════════════════════════════
const CONFIG = {
    updateIntervalMs: 3000,  // Fetch data every 3 seconds
    maxChartPoints: 50,      // Max points on chart X-axis
    apiBase: '',             // Same origin
};

// Sensor thresholds (mirror of Python config for UI coloring)
const THRESHOLDS = {
    soil_moisture: { low: 30, high: 80 },
    temperature:   { low: 18, high: 40 },
    humidity:      { low: 25, high: 85 },
    light_intensity: { low: 200, high: 1000 },
    water_level:   { low: 20, critical: 10 },
};


// ═══════════════════════════════════════════
// CHART SETUP
// ═══════════════════════════════════════════

// Chart.js global configuration for dark theme
Chart.defaults.color = '#94a3b8';
Chart.defaults.borderColor = 'rgba(255, 255, 255, 0.06)';
Chart.defaults.font.family = "'Inter', sans-serif";

/**
 * Create the main sensor history chart (Soil Moisture + Water Level)
 */
const sensorChartCtx = document.getElementById('sensor-chart').getContext('2d');
const sensorChart = new Chart(sensorChartCtx, {
    type: 'line',
    data: {
        labels: [],
        datasets: [
            {
                label: 'Soil Moisture (%)',
                data: [],
                borderColor: '#4ade80',
                backgroundColor: 'rgba(74, 222, 128, 0.1)',
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 0,
                pointHoverRadius: 5,
            },
            {
                label: 'Water Level (%)',
                data: [],
                borderColor: '#60a5fa',
                backgroundColor: 'rgba(96, 165, 250, 0.08)',
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 0,
                pointHoverRadius: 5,
            },
            {
                label: 'Light (lux ÷ 10)',
                data: [],
                borderColor: '#fbbf24',
                backgroundColor: 'rgba(251, 191, 36, 0.05)',
                borderWidth: 1.5,
                tension: 0.4,
                fill: false,
                pointRadius: 0,
                pointHoverRadius: 4,
                borderDash: [5, 3],
            },
        ],
    },
    options: {
        responsive: true,
        maintainAspectRatio: true,
        interaction: { mode: 'index', intersect: false },
        plugins: {
            legend: {
                position: 'top',
                labels: { usePointStyle: true, padding: 16, font: { size: 11 } },
            },
            tooltip: {
                backgroundColor: 'rgba(15, 23, 42, 0.95)',
                titleColor: '#f1f5f9',
                bodyColor: '#94a3b8',
                borderColor: 'rgba(255,255,255,0.1)',
                borderWidth: 1,
                padding: 12,
                cornerRadius: 8,
            },
        },
        scales: {
            x: {
                grid: { display: false },
                ticks: { maxTicksLimit: 8, font: { size: 10 } },
            },
            y: {
                min: 0,
                max: 100,
                grid: { color: 'rgba(255,255,255,0.04)' },
                ticks: { font: { size: 10 } },
            },
        },
    },
});

/**
 * Create the temperature & humidity chart
 */
const tempChartCtx = document.getElementById('temp-humidity-chart').getContext('2d');
const tempChart = new Chart(tempChartCtx, {
    type: 'line',
    data: {
        labels: [],
        datasets: [
            {
                label: 'Temperature (°C)',
                data: [],
                borderColor: '#f87171',
                backgroundColor: 'rgba(248, 113, 113, 0.1)',
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 0,
                pointHoverRadius: 5,
                yAxisID: 'y',
            },
            {
                label: 'Humidity (%)',
                data: [],
                borderColor: '#22d3ee',
                backgroundColor: 'rgba(34, 211, 238, 0.08)',
                borderWidth: 2,
                tension: 0.4,
                fill: true,
                pointRadius: 0,
                pointHoverRadius: 5,
                yAxisID: 'y1',
            },
        ],
    },
    options: {
        responsive: true,
        maintainAspectRatio: true,
        interaction: { mode: 'index', intersect: false },
        plugins: {
            legend: {
                position: 'top',
                labels: { usePointStyle: true, padding: 16, font: { size: 11 } },
            },
            tooltip: {
                backgroundColor: 'rgba(15, 23, 42, 0.95)',
                titleColor: '#f1f5f9',
                bodyColor: '#94a3b8',
                borderColor: 'rgba(255,255,255,0.1)',
                borderWidth: 1,
                padding: 12,
                cornerRadius: 8,
            },
        },
        scales: {
            x: {
                grid: { display: false },
                ticks: { maxTicksLimit: 8, font: { size: 10 } },
            },
            y: {
                type: 'linear',
                position: 'left',
                min: 10,
                max: 55,
                title: { display: true, text: 'Temp (°C)', font: { size: 10 } },
                grid: { color: 'rgba(255,255,255,0.04)' },
            },
            y1: {
                type: 'linear',
                position: 'right',
                min: 0,
                max: 100,
                title: { display: true, text: 'Humidity (%)', font: { size: 10 } },
                grid: { drawOnChartArea: false },
            },
        },
    },
});


// ═══════════════════════════════════════════
// DATA FETCHING & UPDATES
// ═══════════════════════════════════════════

/**
 * Fetch latest sensor data from the API and update the UI.
 */
async function fetchLatestData() {
    try {
        const response = await fetch(`${CONFIG.apiBase}/api/latest`);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        updateSensorCards(data);
        updatePumpCard(data);
        updateSystemStatus(data);
        updateScenario(data);
    } catch (err) {
        console.warn('Failed to fetch latest data:', err.message);
    }
}

/**
 * Fetch historical data and update charts.
 */
async function fetchHistory() {
    try {
        const response = await fetch(`${CONFIG.apiBase}/api/history`);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        updateCharts(data.history);
    } catch (err) {
        console.warn('Failed to fetch history:', err.message);
    }
}

/**
 * Fetch alerts and update the alerts panel.
 */
async function fetchAlerts() {
    try {
        const response = await fetch(`${CONFIG.apiBase}/api/alerts`);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const data = await response.json();
        updateAlerts(data.alerts, data.summary);
    } catch (err) {
        console.warn('Failed to fetch alerts:', err.message);
    }
}


// ═══════════════════════════════════════════
// UI UPDATE FUNCTIONS
// ═══════════════════════════════════════════

/**
 * Update sensor card values and gauges.
 */
function updateSensorCards(data) {
    if (!data.sensor) return;

    const sensors = [
        { key: 'soil_moisture', maxVal: 100 },
        { key: 'temperature', maxVal: 50 },
        { key: 'humidity', maxVal: 100 },
        { key: 'light_intensity', maxVal: 1000 },
        { key: 'water_level', maxVal: 100 },
    ];

    sensors.forEach(({ key, maxVal }) => {
        const value = data.sensor[key];
        if (value === undefined) return;

        // Update value display
        const valEl = document.getElementById(`val-${key.replace(/_/g, '-')}`);
        if (valEl) {
            valEl.textContent = value.toFixed(1);
            valEl.classList.add('value-update');
            setTimeout(() => valEl.classList.remove('value-update'), 500);
        }

        // Update gauge bar
        const gaugeEl = document.getElementById(`gauge-${key.replace(/_/g, '-')}`);
        if (gaugeEl) {
            const pct = Math.min(100, Math.max(0, (value / maxVal) * 100));
            gaugeEl.style.width = `${pct}%`;
        }

        // Update status text
        const statusEl = document.getElementById(`status-${key.replace(/_/g, '-')}`);
        if (statusEl) {
            statusEl.textContent = getSensorStatusText(key, value);
        }

        // Update card alert state
        const cardEl = document.getElementById(`card-${key.replace(/_/g, '-')}`);
        if (cardEl) {
            cardEl.classList.remove('alert-warning', 'alert-critical');
            const alertLevel = getSensorAlertLevel(key, value);
            if (alertLevel) cardEl.classList.add(`alert-${alertLevel}`);
        }
    });

    // Update reading counter
    const counterEl = document.getElementById('reading-count');
    if (counterEl && data.reading_count) {
        counterEl.textContent = data.reading_count;
    }
}

/**
 * Get a human-readable status text for a sensor value.
 */
function getSensorStatusText(sensor, value) {
    const t = THRESHOLDS[sensor];
    if (!t) return `Current: ${value}`;

    switch (sensor) {
        case 'soil_moisture':
            if (value < t.low) return `⚠️ Too dry — irrigation needed (< ${t.low}%)`;
            if (value > t.high) return `💦 Overwatering risk (> ${t.high}%)`;
            return `✅ Optimal moisture level`;
        case 'temperature':
            if (value > t.high) return `🔥 Heat stress — crops at risk (> ${t.high}°C)`;
            if (value < t.low) return `❄️ Cold stress (< ${t.low}°C)`;
            return `✅ Comfortable temperature`;
        case 'humidity':
            if (value < t.low) return `🌵 Air too dry (< ${t.low}%)`;
            if (value > t.high) return `🍄 Fungal risk — high humidity (> ${t.high}%)`;
            return `✅ Normal humidity`;
        case 'light_intensity':
            if (value < t.low) return `🌑 Low light — cloudy/shaded (< ${t.low} lux)`;
            return `☀️ Good light conditions`;
        case 'water_level':
            if (value < t.critical) return `🚨 CRITICAL — Tank nearly empty!`;
            if (value < t.low) return `⚠️ Low — refill tank soon (< ${t.low}%)`;
            return `✅ Sufficient water`;
        default:
            return `Current: ${value}`;
    }
}

/**
 * Determine alert level for a sensor value.
 * Returns 'warning', 'critical', or null.
 */
function getSensorAlertLevel(sensor, value) {
    const t = THRESHOLDS[sensor];
    if (!t) return null;

    switch (sensor) {
        case 'soil_moisture':
            if (value < 20) return 'critical';
            if (value < t.low || value > t.high) return 'warning';
            return null;
        case 'temperature':
            if (value > 45) return 'critical';
            if (value > t.high || value < t.low) return 'warning';
            return null;
        case 'humidity':
            if (value < t.low || value > t.high) return 'warning';
            return null;
        case 'light_intensity':
            if (value < t.low) return 'warning';
            return null;
        case 'water_level':
            if (value < t.critical) return 'critical';
            if (value < t.low) return 'warning';
            return null;
        default:
            return null;
    }
}

/**
 * Update the pump status card.
 */
function updatePumpCard(data) {
    const indicator = document.getElementById('pump-indicator');
    const textEl = document.getElementById('pump-text');
    const reasonEl = document.getElementById('pump-reason');

    if (!indicator) return;

    if (data.pump_status) {
        indicator.classList.add('active');
        textEl.textContent = 'ON';
    } else {
        indicator.classList.remove('active');
        textEl.textContent = 'OFF';
    }

    if (reasonEl && data.pump_reason) {
        reasonEl.textContent = data.pump_reason;
    }
}

/**
 * Update the system status badge in the header.
 */
function updateSystemStatus(data) {
    const badge = document.getElementById('system-status-badge');
    const textEl = badge?.querySelector('.status-text');
    if (!badge || !textEl) return;

    badge.classList.remove('warning', 'critical');
    const status = data.system_status || 'NORMAL';

    if (status === 'WARNING') badge.classList.add('warning');
    else if (status === 'CRITICAL') badge.classList.add('critical');

    textEl.textContent = status;
}

/**
 * Update the scenario bar.
 */
function updateScenario(data) {
    const el = document.getElementById('scenario-name');
    if (el && data.scenario) {
        el.textContent = data.scenario;
    }
}

/**
 * Update both charts with historical data.
 */
function updateCharts(history) {
    if (!history || history.length === 0) return;

    const labels = history.map(d => {
        const parts = d.timestamp.split(' ');
        return parts.length > 1 ? parts[1] : d.timestamp;
    });

    // Main chart: Soil Moisture, Water Level, Light
    sensorChart.data.labels = labels;
    sensorChart.data.datasets[0].data = history.map(d => d.soil_moisture);
    sensorChart.data.datasets[1].data = history.map(d => d.water_level);
    sensorChart.data.datasets[2].data = history.map(d => d.light_intensity / 10);
    sensorChart.update('none');  // 'none' disables animation for performance

    // Temp/Humidity chart
    tempChart.data.labels = labels;
    tempChart.data.datasets[0].data = history.map(d => d.temperature);
    tempChart.data.datasets[1].data = history.map(d => d.humidity);
    tempChart.update('none');
}

/**
 * Update the alerts list and summary stats.
 */
function updateAlerts(alerts, summary) {
    const listEl = document.getElementById('alerts-list');
    const critEl = document.getElementById('stat-critical');
    const warnEl = document.getElementById('stat-warning');

    // Update stats
    if (critEl && summary) {
        critEl.textContent = `${summary.critical_count || 0} Critical`;
    }
    if (warnEl && summary) {
        warnEl.textContent = `${summary.warning_count || 0} Warning`;
    }

    // Update alert list
    if (!listEl || !alerts || alerts.length === 0) return;

    listEl.innerHTML = '';
    alerts.forEach(alert => {
        const div = document.createElement('div');
        const severity = alert.severity === 'CRITICAL' ? 'critical-alert' : 'warning-alert';
        div.className = `alert-item ${severity}`;

        const time = alert.fired_at ? alert.fired_at.split(' ')[1] || '' : '';

        div.innerHTML = `
            <span class="alert-time">${time}</span>
            <span class="alert-message">${escapeHtml(alert.message || '')}</span>
        `;
        listEl.appendChild(div);
    });
}

/**
 * Escape HTML to prevent XSS in alert messages.
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}


// ═══════════════════════════════════════════
// INITIALIZATION
// ═══════════════════════════════════════════

/**
 * Start the dashboard update loop.
 */
function startDashboard() {
    console.log('🌾 Smart Agriculture Dashboard starting...');

    // Initial fetch
    fetchLatestData();
    fetchHistory();
    fetchAlerts();

    // Periodic updates
    setInterval(() => {
        fetchLatestData();
        fetchHistory();
        fetchAlerts();
    }, CONFIG.updateIntervalMs);
}

// Start when DOM is ready
document.addEventListener('DOMContentLoaded', startDashboard);
