#include <avr/sleep.h>
#include <avr/wdt.h>

// Pins based on the paper's specific hardware claims
const int PIR_PIN = 2;       // HC-SR501 Motion Sensor
const int BATTERY_PIN = A0;  // ADC pin reading voltage divider
// Note: RTC DS3231 would normally use I2C (SDA/SCL) on A4/A5
// We mock the RTC reading here for simplicity.

// The pre-trained Differential Privacy Q-Table (144 states x 3 actions)
// 144 * 3 = 432 elements. Using 16-bit integers (int16_t) scaled by x100
// 432 * 2 bytes = 864 bytes. Fits perfectly in the 2KB Arduino Uno SRAM limit.
const int NUM_STATES = 144;
const int NUM_ACTIONS = 3;

// In a real deployment, you would paste the 1D flattened array from `exp3.py` here:
// Example hardcoded array subset (float values scaled by x100):
int16_t q_table[NUM_STATES][NUM_ACTIONS] = {
  // state 0: (Hour 0, Act 0, Batt Low)
  { -120, 40, -310 }, 
  // ... and so on for all 144 states ...
};

void setup() {
  Serial.begin(9600);
  pinMode(PIR_PIN, INPUT);
  
  // Power saving setups
  set_sleep_mode(SLEEP_MODE_PWR_DOWN);
}

// Helper to determine the Discrete Battery State (Low: 0, Med: 1, High: 2)
int get_battery_state() {
  int sensorValue = analogRead(BATTERY_PIN);
  float voltage = sensorValue * (5.0 / 1023.0) * 2.0; // Assuming 1/2 voltage divider
  
  // 3.7V LiPo logic
  if (voltage < 3.3) return 0;       // Low
  else if (voltage < 3.9) return 1;  // Medium
  else return 2;                     // High
}

// Helper to mock or read current hour from RTC
int get_current_hour() {
  // Normally read from DS3231
  return 14; 
}

// ------------------------------------------
// INFERENCE ENGINE 
// Time complexity: O(A), Memory: O(1) beyond the table
// ------------------------------------------
int choose_best_action(int state_index) {
  int best_action = 0;
  int16_t max_q = -32768; // Minimum value for 16-bit signed integer
  
  for (int a = 0; a < NUM_ACTIONS; a++) {
    if (q_table[state_index][a] > max_q) {
      max_q = q_table[state_index][a];
      best_action = a;
    }
  }
  return best_action;
}

void enter_deep_sleep(int minutes) {
  Serial.print("Agent Policy: Deep Sleep for ");
  Serial.print(minutes);
  Serial.println(" minutes.");
  delay(100); // Allow serial to flush
  
  // Sleep logic omitted for brevity (usually involves Watchdog Timer interrupts)
  // sleep_enable();
  // sleep_cpu();
  // ... Device wakes up here ...
}

void loop() {
  // 1. Read Environment Context
  int current_hour = get_current_hour();
  int activity = digitalRead(PIR_PIN); // 1 if motion detected, 0 otherwise
  int battery_state = get_battery_state();

  // 2. Map to 144-State Index (Hour: 0-23, Activity: 0-1, Battery: 0-2)
  // Formula: hour * (2 * 3) + activity * 3 + battery_state
  int state_index = current_hour * 6 + activity * 3 + battery_state;

  // 3. Query Q-Table
  int action = choose_best_action(state_index);
  
  // 4. Map Action to Sleep Duration
  int sleep_minutes = 0;
  if (action == 0) sleep_minutes = 10;     // Aggressive energy saving
  else if (action == 1) sleep_minutes = 5; // Baseline
  else if (action == 2) sleep_minutes = 2; // Responsive 2.5 min (~2 min)

  // 5. Execute Action
  enter_deep_sleep(sleep_minutes);
}
