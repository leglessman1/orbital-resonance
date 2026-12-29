// Orbital Resonance station timer.
//
// Three sensors, one per pendulum station. A slow sector triggers a short
// assist pulse if the storage capacitor is above the reserve floor.
// Serial output is for bench measurement. Sleep current on an Uno is not
// the design budget; see firmware/README.md.

const uint8_t STATION_PINS[3] = {2, 3, 4};
const uint8_t ASSIST_PINS[3] = {5, 6, 7};
const uint8_t VCAP_PIN = A0;

// One sector of a 2 m path at 0.5 m/s is about 4.2 s. Replace with a
// measured value on the machine you actually built.
const unsigned long TARGET_DT_MS = 4200;
const float SLOW_FRACTION = 0.08f;
const unsigned long PULSE_MS = 80;
const unsigned long STALL_PULSE_MS = 200;
const unsigned long STALL_MS = 20000;

// Divider: Vcap = adc_volts * VDIV_SCALE. Set this from the resistors.
const float VDIV_SCALE = 4.0f;
const float ADC_REF_V = 5.0f;
const float V_RESERVE_V = 3.2f;
const float V_MIN_V = 2.6f;

const unsigned long AVERAGE_WINDOW = 8;

volatile unsigned long g_last_edge_ms[3] = {0, 0, 0};
volatile uint8_t g_edge[3] = {0, 0, 0};

unsigned long g_last_dt_ms = TARGET_DT_MS;
unsigned long g_average_ms = TARGET_DT_MS;
unsigned long g_dts[8];
uint8_t g_dt_count = 0;
uint8_t g_dt_index = 0;
unsigned long g_last_station_ms = 0;
bool g_stall_used = false;

void note_edge(uint8_t station) {
  unsigned long now = millis();
  if (now - g_last_edge_ms[station] < 30) {
    return;
  }
  g_last_edge_ms[station] = now;
  g_edge[station] = 1;
}

void isr0() { note_edge(0); }
void isr1() { note_edge(1); }
void isr2() { note_edge(2); }

float read_vcap() {
  int raw = analogRead(VCAP_PIN);
  float pin_v = (raw / 1023.0f) * ADC_REF_V;
  return pin_v * VDIV_SCALE;
}

void pulse_assist(uint8_t station, unsigned long ms) {
  digitalWrite(ASSIST_PINS[station], HIGH);
  delay(ms);
  digitalWrite(ASSIST_PINS[station], LOW);
}

void remember_dt(unsigned long dt) {
  g_dts[g_dt_index] = dt;
  g_dt_index = (g_dt_index + 1) % AVERAGE_WINDOW;
  if (g_dt_count < AVERAGE_WINDOW) {
    g_dt_count++;
  }
  unsigned long sum = 0;
  for (uint8_t i = 0; i < g_dt_count; i++) {
    sum += g_dts[i];
  }
  g_average_ms = sum / g_dt_count;
}

void setup() {
  Serial.begin(115200);
  pinMode(VCAP_PIN, INPUT);
  for (uint8_t i = 0; i < 3; i++) {
    pinMode(STATION_PINS[i], INPUT_PULLUP);
    pinMode(ASSIST_PINS[i], OUTPUT);
    digitalWrite(ASSIST_PINS[i], LOW);
    g_dts[i] = TARGET_DT_MS;
  }
  attachInterrupt(digitalPinToInterrupt(STATION_PINS[0]), isr0, FALLING);
  attachInterrupt(digitalPinToInterrupt(STATION_PINS[1]), isr1, FALLING);
  attachInterrupt(digitalPinToInterrupt(STATION_PINS[2]), isr2, FALLING);
  g_last_station_ms = millis();
  Serial.println("orbital resonance timing");
}

void loop() {
  unsigned long now = millis();
  float vcap = read_vcap();

  for (uint8_t i = 0; i < 3; i++) {
    if (!g_edge[i]) {
      continue;
    }
    noInterrupts();
    g_edge[i] = 0;
    interrupts();

    unsigned long dt = now - g_last_station_ms;
    g_last_station_ms = now;
    g_stall_used = false;
    if (dt > 0 && dt < STALL_MS) {
      g_last_dt_ms = dt;
      remember_dt(dt);
    }

    bool slow = dt > (unsigned long)(g_average_ms * (1.0f + SLOW_FRACTION));
    bool can_pulse = vcap > V_RESERVE_V;
    if (slow && can_pulse) {
      pulse_assist(i, PULSE_MS);
    }

    Serial.print("station ");
    Serial.print(i);
    Serial.print(" dt_ms ");
    Serial.print(dt);
    Serial.print(" avg_ms ");
    Serial.print(g_average_ms);
    Serial.print(" vcap ");
    Serial.print(vcap, 2);
    Serial.print(" pulsed ");
    Serial.println(slow && can_pulse ? 1 : 0);
  }

  if (now - g_last_station_ms > STALL_MS) {
    if (!g_stall_used && vcap > V_RESERVE_V) {
      pulse_assist(0, STALL_PULSE_MS);
      g_stall_used = true;
      Serial.print("stall pulse vcap ");
      Serial.println(vcap, 2);
    } else if (vcap < V_MIN_V) {
      Serial.print("reserve low vcap ");
      Serial.println(vcap, 2);
    }
    g_last_station_ms = now;
  }
}
