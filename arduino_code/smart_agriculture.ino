/*
 * ═══════════════════════════════════════════════════════════════
 * smart_agriculture.ino
 * IoT Smart Agriculture Monitoring System — Arduino/ESP32 Code
 * ═══════════════════════════════════════════════════════════════
 * 
 * This sketch reads sensors and controls an irrigation pump:
 *   - DHT11/DHT22: Temperature & Humidity
 *   - Soil Moisture Sensor (analog)
 *   - LDR: Light Intensity (analog)
 *   - Water Level Sensor (analog)
 *   - Relay: Water Pump control (digital output)
 *   - LEDs: Status indicators
 * 
 * Compatible with: Arduino UNO, ESP32, or Wokwi simulator
 * 
 * Wokwi Simulation: https://wokwi.com/projects/new/arduino-uno
 * Copy this code into the Wokwi editor and connect components.
 * 
 * Pin Connections:
 *   DHT11 Data   → Pin 2
 *   Soil Moisture → A0
 *   LDR          → A1
 *   Water Level  → A2
 *   Relay/Pump   → Pin 7
 *   Green LED    → Pin 8  (Normal status)
 *   Yellow LED   → Pin 9  (Warning)
 *   Red LED      → Pin 10 (Critical alert)
 * ═══════════════════════════════════════════════════════════════
 */

// ─────────────────────────────────────────────
// LIBRARY INCLUDES
// ─────────────────────────────────────────────
// If using real DHT sensor, uncomment the library include:
// #include <DHT.h>

// ─────────────────────────────────────────────
// PIN DEFINITIONS
// ─────────────────────────────────────────────
#define DHT_PIN         2     // DHT11/DHT22 data pin
#define SOIL_MOISTURE_PIN  A0 // Soil moisture analog input
#define LDR_PIN         A1    // Light sensor analog input
#define WATER_LEVEL_PIN A2    // Water level analog input

#define RELAY_PIN       7     // Water pump relay control
#define LED_GREEN       8     // Normal status LED
#define LED_YELLOW      9     // Warning LED
#define LED_RED         10    // Critical alert LED

// ─────────────────────────────────────────────
// THRESHOLD SETTINGS (adjust for your crops)
// ─────────────────────────────────────────────
#define SOIL_MOISTURE_LOW     30    // Below this → soil too dry (%)
#define SOIL_MOISTURE_HIGH    80    // Above this → overwatering (%)
#define TEMP_HIGH             40    // Above this → heat stress (°C)
#define TEMP_LOW              18    // Below this → cold stress (°C)
#define HUMIDITY_LOW          25    // Below this → air too dry (%)
#define HUMIDITY_HIGH         85    // Above this → fungal risk (%)
#define LIGHT_LOW             200   // Below this → low light (lux approx)
#define WATER_LEVEL_LOW       20    // Below this → refill tank (%)
#define WATER_LEVEL_CRITICAL  10    // Below this → tank critical (%)

// Pump control thresholds
#define PUMP_ON_BELOW         30    // Turn pump ON when moisture below this
#define PUMP_OFF_ABOVE        65    // Turn pump OFF when moisture above this
#define MIN_WATER_TO_PUMP     15    // Don't pump if water below this %

// ─────────────────────────────────────────────
// DHT SENSOR SETUP
// ─────────────────────────────────────────────
// Uncomment for real DHT sensor:
// #define DHT_TYPE DHT11
// DHT dht(DHT_PIN, DHT_TYPE);

// ─────────────────────────────────────────────
// GLOBAL VARIABLES
// ─────────────────────────────────────────────
bool pumpStatus = false;
int readingCount = 0;
unsigned long lastReadTime = 0;
const unsigned long READ_INTERVAL = 3000; // Read every 3 seconds

// Sensor values
float soilMoisture = 0;
float temperature = 0;
float humidity = 0;
float lightIntensity = 0;
float waterLevel = 0;

// ═══════════════════════════════════════════
// SETUP
// ═══════════════════════════════════════════
void setup() {
    // Initialize serial monitor
    Serial.begin(9600);
    
    // Wait for serial (useful for some boards)
    while (!Serial) { ; }
    
    // Configure pins
    pinMode(RELAY_PIN, OUTPUT);
    pinMode(LED_GREEN, OUTPUT);
    pinMode(LED_YELLOW, OUTPUT);
    pinMode(LED_RED, OUTPUT);
    
    // Start with pump OFF, green LED ON
    digitalWrite(RELAY_PIN, LOW);
    digitalWrite(LED_GREEN, HIGH);
    digitalWrite(LED_YELLOW, LOW);
    digitalWrite(LED_RED, LOW);
    
    // Uncomment for real DHT sensor:
    // dht.begin();
    
    // Startup message
    Serial.println("═══════════════════════════════════════════");
    Serial.println("  🌾 IoT Smart Agriculture Monitor");
    Serial.println("  📡 System Starting...");
    Serial.println("═══════════════════════════════════════════");
    Serial.println();
    
    delay(2000); // Allow sensors to stabilize
    
    Serial.println("✅ System ready! Monitoring started.");
    Serial.println();
}

// ═══════════════════════════════════════════
// MAIN LOOP
// ═══════════════════════════════════════════
void loop() {
    unsigned long currentTime = millis();
    
    // Only read at specified intervals
    if (currentTime - lastReadTime < READ_INTERVAL) {
        return;
    }
    lastReadTime = currentTime;
    readingCount++;
    
    // ── Step 1: Read all sensors ──
    readSensors();
    
    // ── Step 2: Display sensor values ──
    displayReadings();
    
    // ── Step 3: Check thresholds and generate alerts ──
    checkThresholds();
    
    // ── Step 4: Make pump decision ──
    controlPump();
    
    // ── Step 5: Update LEDs ──
    updateLEDs();
    
    Serial.println(); // Blank line between readings
}

// ═══════════════════════════════════════════
// SENSOR READING FUNCTIONS
// ═══════════════════════════════════════════

/**
 * Read all sensors.
 * For Wokwi simulation without real sensors, we use simulated values.
 * Replace with real sensor reads when using actual hardware.
 */
void readSensors() {
    // ── Soil Moisture ──
    // Real: int rawSoil = analogRead(SOIL_MOISTURE_PIN);
    //       soilMoisture = map(rawSoil, 1023, 0, 0, 100);
    // Simulated:
    int rawSoil = analogRead(SOIL_MOISTURE_PIN);
    soilMoisture = map(rawSoil, 0, 1023, 0, 100);
    
    // ── Temperature & Humidity ──
    // Real DHT: temperature = dht.readTemperature();
    //           humidity = dht.readHumidity();
    // Simulated (using potentiometer or fixed values):
    temperature = 25.0 + (analogRead(A3) / 1023.0) * 25.0; // 25-50°C range
    humidity = 30.0 + (analogRead(A4) / 1023.0) * 60.0;    // 30-90% range
    
    // If no A3/A4 connected, use random simulation:
    if (temperature < 1) {
        temperature = random(200, 450) / 10.0; // 20.0 - 45.0°C
        humidity = random(200, 900) / 10.0;    // 20.0 - 90.0%
    }
    
    // ── Light Intensity (LDR) ──
    int rawLight = analogRead(LDR_PIN);
    lightIntensity = map(rawLight, 0, 1023, 0, 1000);
    
    // ── Water Level ──
    int rawWater = analogRead(WATER_LEVEL_PIN);
    waterLevel = map(rawWater, 0, 1023, 0, 100);
}

// ═══════════════════════════════════════════
// DISPLAY FUNCTIONS
// ═══════════════════════════════════════════

/**
 * Print formatted sensor readings to serial monitor.
 */
void displayReadings() {
    Serial.println("════════════════════════════════════════");
    Serial.print("  📡 READING #");
    Serial.println(readingCount);
    Serial.println("════════════════════════════════════════");
    
    Serial.print("  🌱 Soil Moisture  : ");
    Serial.print(soilMoisture, 1);
    Serial.println(" %");
    
    Serial.print("  🌡️ Temperature    : ");
    Serial.print(temperature, 1);
    Serial.println(" °C");
    
    Serial.print("  💨 Humidity       : ");
    Serial.print(humidity, 1);
    Serial.println(" %");
    
    Serial.print("  ☀️ Light Intensity: ");
    Serial.print(lightIntensity, 1);
    Serial.println(" lux");
    
    Serial.print("  💧 Water Level    : ");
    Serial.print(waterLevel, 1);
    Serial.println(" %");
    
    Serial.println("────────────────────────────────────────");
}

// ═══════════════════════════════════════════
// THRESHOLD & ALERT LOGIC
// ═══════════════════════════════════════════

/**
 * Check all sensor values against thresholds and print alerts.
 */
void checkThresholds() {
    bool hasWarning = false;
    bool hasCritical = false;
    
    // Soil Moisture
    if (soilMoisture < SOIL_MOISTURE_LOW) {
        Serial.println("  ⚠️ ALERT: Low soil moisture — irrigation needed!");
        if (soilMoisture < 20) {
            Serial.println("  🚨 CRITICAL: Soil extremely dry!");
            hasCritical = true;
        } else {
            hasWarning = true;
        }
    } else if (soilMoisture > SOIL_MOISTURE_HIGH) {
        Serial.println("  💦 WARNING: Soil moisture too high — overwatering!");
        hasWarning = true;
    }
    
    // Temperature
    if (temperature > TEMP_HIGH) {
        Serial.println("  🔥 ALERT: High temperature — crop heat stress!");
        if (temperature > 45) {
            hasCritical = true;
        } else {
            hasWarning = true;
        }
    } else if (temperature < TEMP_LOW) {
        Serial.println("  ❄️ ALERT: Low temperature — cold stress!");
        hasWarning = true;
    }
    
    // Humidity
    if (humidity < HUMIDITY_LOW) {
        Serial.println("  🌵 ALERT: Low humidity!");
        hasWarning = true;
    } else if (humidity > HUMIDITY_HIGH) {
        Serial.println("  🍄 ALERT: High humidity — fungal disease risk!");
        hasWarning = true;
    }
    
    // Light
    if (lightIntensity < LIGHT_LOW) {
        Serial.println("  🌑 ALERT: Low light intensity!");
        hasWarning = true;
    }
    
    // Water Level
    if (waterLevel < WATER_LEVEL_CRITICAL) {
        Serial.println("  🚨 CRITICAL: Water tank nearly empty!");
        hasCritical = true;
    } else if (waterLevel < WATER_LEVEL_LOW) {
        Serial.println("  💧 ALERT: Low water level — refill soon!");
        hasWarning = true;
    }
    
    // Status summary
    if (hasCritical) {
        Serial.println("  🔴 SYSTEM STATUS: CRITICAL");
    } else if (hasWarning) {
        Serial.println("  🟡 SYSTEM STATUS: WARNING");
    } else {
        Serial.println("  🟢 SYSTEM STATUS: NORMAL — All values OK");
    }
}

// ═══════════════════════════════════════════
// PUMP / RELAY CONTROL
// ═══════════════════════════════════════════

/**
 * Control the water pump based on soil moisture and water level.
 */
void controlPump() {
    // Safety check: don't pump if water is too low
    if (waterLevel < MIN_WATER_TO_PUMP) {
        if (pumpStatus) {
            pumpStatus = false;
            digitalWrite(RELAY_PIN, LOW);
            Serial.println("  🛑 PUMP OFF — Water tank too low!");
        }
        return;
    }
    
    // Turn ON if soil is dry
    if (soilMoisture < PUMP_ON_BELOW && !pumpStatus) {
        pumpStatus = true;
        digitalWrite(RELAY_PIN, HIGH);
        Serial.println("  ✅ PUMP ON — Irrigating dry soil");
    }
    
    // Turn OFF if soil is wet enough
    if (soilMoisture > PUMP_OFF_ABOVE && pumpStatus) {
        pumpStatus = false;
        digitalWrite(RELAY_PIN, LOW);
        Serial.println("  ⏹️ PUMP OFF — Soil moisture adequate");
    }
    
    // Display current pump status
    Serial.print("  ⚙️ Pump Status: ");
    Serial.println(pumpStatus ? "ON 💧" : "OFF ⚫");
}

// ═══════════════════════════════════════════
// LED STATUS INDICATORS
// ═══════════════════════════════════════════

/**
 * Update LED indicators based on system status.
 */
void updateLEDs() {
    bool hasCritical = (soilMoisture < 20 || temperature > 45 || waterLevel < WATER_LEVEL_CRITICAL);
    bool hasWarning = (soilMoisture < SOIL_MOISTURE_LOW || temperature > TEMP_HIGH || 
                       waterLevel < WATER_LEVEL_LOW);
    
    if (hasCritical) {
        // Red LED on, others off
        digitalWrite(LED_GREEN, LOW);
        digitalWrite(LED_YELLOW, LOW);
        digitalWrite(LED_RED, HIGH);
    } else if (hasWarning) {
        // Yellow LED on, others off
        digitalWrite(LED_GREEN, LOW);
        digitalWrite(LED_YELLOW, HIGH);
        digitalWrite(LED_RED, LOW);
    } else {
        // Green LED on, others off
        digitalWrite(LED_GREEN, HIGH);
        digitalWrite(LED_YELLOW, LOW);
        digitalWrite(LED_RED, LOW);
    }
}

/*
 * ═══════════════════════════════════════════════════════════════
 * WOKWI SIMULATION NOTES:
 * ═══════════════════════════════════════════════════════════════
 * 
 * To simulate in Wokwi (https://wokwi.com):
 * 
 * 1. Create a new Arduino UNO project
 * 2. Add components:
 *    - 3 Potentiometers (for soil moisture, light, water level)
 *    - 3 LEDs (green, yellow, red) with 220Ω resistors
 *    - 1 Relay module or LED (for pump simulation)
 * 
 * 3. Connections:
 *    - Pot1 wiper → A0 (soil moisture)
 *    - Pot2 wiper → A1 (light/LDR)
 *    - Pot3 wiper → A2 (water level)
 *    - Green LED  → Pin 8 (with resistor)
 *    - Yellow LED → Pin 9 (with resistor)
 *    - Red LED    → Pin 10 (with resistor)
 *    - Relay/LED  → Pin 7
 * 
 * 4. Run simulation and adjust potentiometers
 * 5. Watch Serial Monitor for readings and alerts
 * 
 * diagram.json for Wokwi:
 * {
 *   "version": 1,
 *   "author": "Smart Agriculture",
 *   "editor": "wokwi",
 *   "parts": [
 *     { "type": "wokwi-arduino-uno", "id": "uno", "top": 0, "left": 0 },
 *     { "type": "wokwi-potentiometer", "id": "pot1", "top": -120, "left": 30 },
 *     { "type": "wokwi-potentiometer", "id": "pot2", "top": -120, "left": 130 },
 *     { "type": "wokwi-potentiometer", "id": "pot3", "top": -120, "left": 230 },
 *     { "type": "wokwi-led", "id": "led1", "top": 250, "left": 50, "attrs": { "color": "green" } },
 *     { "type": "wokwi-led", "id": "led2", "top": 250, "left": 100, "attrs": { "color": "yellow" } },
 *     { "type": "wokwi-led", "id": "led3", "top": 250, "left": 150, "attrs": { "color": "red" } },
 *     { "type": "wokwi-led", "id": "pump", "top": 250, "left": 220, "attrs": { "color": "blue" } }
 *   ]
 * }
 * ═══════════════════════════════════════════════════════════════
 */
