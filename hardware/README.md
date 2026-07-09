# Hardware Setup

## Components List

| Component | Model | Quantity | Purpose |
|---|---|---|---|
| Edge AI Board | NVIDIA Jetson Nano 4GB | 1 | YOLOv5 inference |
| Webcam | Logitech C270 HD | 1 | Live video capture |
| Microcontroller | NodeMCU ESP8266 | 1 | PD controller + servo control |
| Servo Motor | SG90 9g | 2 | Pan & Tilt movement |
| LED | Red 5mm | 1 | Fire detection indicator |
| Resistor | 220Ω | 1 | LED current limiting |
| Power Supply | 5V DC regulated | 1 | Servo motor power |
| Cable | USB-A to Micro-USB | 1 | Jetson ↔ NodeMCU serial |

---

## Wiring Diagram

```
JETSON NANO
├── USB (video) ←── Logitech Webcam
└── USB (serial) ──→ NodeMCU (Micro-USB)

NODEMCU ESP8266
├── D1 ──→ Pan Servo  (signal wire)
├── D2 ──→ Tilt Servo (signal wire)
├── D6 ──→ 220Ω ──→ LED (+) ──→ GND
└── GND ──→ Common GND

EXTERNAL 5V SUPPLY
├── 5V ──→ Servo VCC (both servos)
└── GND ──→ Common GND (shared with NodeMCU)
```

---

## NodeMCU Pin Reference

| Pin | Connected To | Function |
|---|---|---|
| D1 | Pan Servo signal | Horizontal tracking |
| D2 | Tilt Servo signal | Vertical tracking |
| D6 | LED (via 220Ω) | Fire detection alert |
| GND | Common ground | Signal reference |

---

## Jetson Nano Specifications

| Spec | Value |
|---|---|
| GPU | 128-core NVIDIA Maxwell |
| CPU | Quad-core ARM A57 @ 1.43GHz |
| RAM | 4GB LPDDR4 |
| Power | 5W / 10W mode |
| OS | Ubuntu 18.04 (JetPack) |

---

## NodeMCU Specifications

| Spec | Value |
|---|---|
| MCU | Espressif ESP8266 |
| Clock Speed | 80 / 160 MHz |
| Flash Memory | 4MB |
| GPIO Pins | 11 digital |
| Interface | UART, SPI, I2C |
| Operating Voltage | 3.3V / 5V tolerant |
