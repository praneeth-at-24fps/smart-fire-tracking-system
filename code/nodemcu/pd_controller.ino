/*
  Smart Fire Tracking System — NodeMCU PD Controller
  Pan-and-Tilt Servo Control via Proportional-Derivative (PD) Algorithm

  Author  : Y. Praneeth (211FA05100), B. Srinivas (211FA05087), D. Vardhan (211FA05138)
  Project : Indoor Fire Detection and Tracking — B.Tech Major Project
  College : VFSTR University, Guntur, Andhra Pradesh — May 2025

  Wiring:
    Pan  Servo  → D1
    Tilt Servo  → D2
    LED         → D6 (with 220Ω resistor)
    Power       → External 5V supply (common GND with NodeMCU)
*/

#include <Servo.h>

// ── Servo Objects ─────────────────────────────────────────────────────────────
Servo servoX;     // Pan  (horizontal)
Servo servoY;     // Tilt (vertical)

// ── PD Controller Parameters ──────────────────────────────────────────────────
int   targetX    = 320;   // Frame center X (for 640×480 resolution)
int   targetY    = 240;   // Frame center Y
float Kp         = 0.06;  // Proportional gain
float Kd         = 0.02;  // Derivative gain
float prevErrorX = 0;
float prevErrorY = 0;

// ── Servo State ───────────────────────────────────────────────────────────────
int posX = 90;    // Initial pan  position (center)
int posY = 90;    // Initial tilt position (center)

// ── Hardware ──────────────────────────────────────────────────────────────────
const int ledPin = D6;
String inputString = "";

// ── Setup ─────────────────────────────────────────────────────────────────────
void setup() {
  Serial.begin(9600);

  servoX.attach(D1);
  servoY.attach(D2);
  servoX.write(posX);
  servoY.write(posY);

  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, LOW);

  Serial.println("✅ NodeMCU ready — waiting for fire coordinates...");
}

// ── Main Loop ─────────────────────────────────────────────────────────────────
void loop() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();

    if (inChar == '\n') {
      inputString.trim();

      int commaIndex = inputString.indexOf(',');
      if (commaIndex > 0) {
        int detectedX = inputString.substring(0, commaIndex).toInt();
        int detectedY = inputString.substring(commaIndex + 1).toInt();

        // ── LED Alert ──────────────────────────────────────────────────────
        digitalWrite(ledPin, HIGH);
        delay(300);
        digitalWrite(ledPin, LOW);

        // ── PD Controller — X axis (Pan) ───────────────────────────────────
        float errorX      = targetX - detectedX;
        float derivativeX = errorX - prevErrorX;
        float outputX     = Kp * errorX + Kd * derivativeX;
        prevErrorX        = errorX;

        // ── PD Controller — Y axis (Tilt) ──────────────────────────────────
        float errorY      = detectedY - targetY;
        float derivativeY = errorY - prevErrorY;
        float outputY     = Kp * errorY + Kd * derivativeY;
        prevErrorY        = errorY;

        // ── Update Servo Angles ────────────────────────────────────────────
        posX += (int)outputX;
        posY += (int)outputY;

        posX = constrain(posX, 0, 180);   // Clamp within mechanical limits
        posY = constrain(posY, 0, 180);

        servoX.write(posX);
        servoY.write(posY);

        Serial.print("🔥 Tracking → Pan: ");
        Serial.print(posX);
        Serial.print("°  Tilt: ");
        Serial.print(posY);
        Serial.println("°");
      }

      inputString = "";
    } else {
      inputString += inChar;
    }
  }
}
