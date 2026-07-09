<h1 align="center">🔥 Smart Indoor Fire Detection & Tracking System</h1>

<p align="center">
  <img src="https://img.shields.io/badge/YOLOv5-Deep%20Learning-red?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/Jetson%20Nano-Edge%20AI-76b900?style=for-the-badge&logo=nvidia" />
  <img src="https://img.shields.io/badge/NodeMCU-ESP8266-blue?style=for-the-badge&logo=arduino" />
  <img src="https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv" />
  <img src="https://img.shields.io/badge/PyTorch-Framework-EE4C2C?style=for-the-badge&logo=pytorch" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/mAP%400.5-91.6%25-brightgreen?style=flat-square" />
  <img src="https://img.shields.io/badge/Precision-91%25-green?style=flat-square" />
  <img src="https://img.shields.io/badge/Recall-88%25-green?style=flat-square" />
  <img src="https://img.shields.io/badge/FPS%20(Jetson)-10--12-orange?style=flat-square" />
  <img src="https://img.shields.io/badge/License-Academic-lightgrey?style=flat-square" />
</p>

<p align="center">
  <b>B.Tech Major Project | Electronics and Communication Engineering</b><br>
  Vignan's Foundation for Science, Technology & Research (VFSTR) | May 2025
</p>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Demo Videos](#-demo-videos)
- [System Architecture](#-system-architecture)
- [Hardware](#-hardware)
- [AI Model — YOLOv5](#-ai-model--yolov5)
- [PD Controller](#-pd-controller)
- [Results](#-results)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Dataset](#-dataset)
- [Limitations](#-limitations)
- [Future Enhancements](#-future-enhancements)
- [Team](#-team)
- [References](#-references)

---

## 🎯 Overview

A **real-time AI-powered indoor fire detection and tracking system** that detects fire using a **YOLOv5** deep learning model on an **NVIDIA Jetson Nano**, extracts fire coordinates, and dynamically controls a **pan-and-tilt camera** via a **PD controller** on a **NodeMCU ESP8266** to follow the fire — all running at the edge with no cloud dependency.

> 💡 **Motivation:** India's densely populated urban areas have narrow streets where fire trucks can't reach in time. This system provides an affordable, compact, intelligent indoor fire monitoring solution deployable directly inside homes and buildings.

### Key Features
- 🔥 **Real-time fire detection** at ~10-12 FPS on Jetson Nano
- 🎯 **91.6% mAP@0.5** — highly accurate YOLOv5s model
- 🤖 **Autonomous pan-and-tilt tracking** using PD controller
- 💡 **LED visual alert** on fire detection
- ⚡ **Fully edge-based** — no internet or cloud required
- 💰 **Cost-effective** — built with affordable off-the-shelf hardware

---

## 🎥 Demo Videos

| Platform | Demo |
|---|---|
| 💻 PC-Based Fire Tracking | [![PC Demo](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://youtu.be/tlpzv_JUzzk?feature=shared) |
| 🤖 Jetson Nano Tracking | [![Jetson Demo](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://youtube.com/shorts/FQSGmaT9vws?feature=shared) |
| 🔧 Pan & Tilt Assembly | [![Pan-Tilt Demo](https://img.shields.io/badge/YouTube-Watch-red?logo=youtube)](https://youtu.be/kbYUJC541yE?feature=shared) |

---

## 🏗 System Architecture

```
┌─────────────┐     USB Video     ┌──────────────────────────┐
│   Webcam    │ ────────────────► │     NVIDIA Jetson Nano    │
│  Logitech   │                   │   YOLOv5 Fire Detection   │
│    C270     │                   │  Extracts (X, Y) coords   │
└─────────────┘                   └────────────┬─────────────┘
                                               │
                                         Serial (UART)
                                               │
                                  ┌────────────▼─────────────┐
                                  │     NodeMCU ESP8266       │
                                  │   PD Controller Logic     │
                                  └───┬──────────┬───────────┘
                                      │          │
                              ┌───────▼──┐  ┌────▼──────┐
                              │ Pan Servo│  │Tilt Servo │
                              │  (D1)    │  │   (D2)    │
                              └──────────┘  └───────────┘
                                                │
                                           ┌────▼────┐
                                           │   LED   │
                                           │  Alert  │
                                           └─────────┘
```

---

## 🔧 Hardware

| Component | Model | Purpose |
|---|---|---|
| Edge AI Board | NVIDIA Jetson Nano 4GB | YOLOv5 real-time inference |
| Camera | Logitech C270 HD Webcam | Live video capture |
| Microcontroller | NodeMCU ESP8266 | PD control + servo driving |
| Servo x2 | SG90 9g | Pan & tilt movement |
| LED | Red 5mm | Visual fire alert |
| Resistor | 220Ω | LED current limiting |
| Power Supply | 5V DC Regulated | Servo power |
| Cable | USB-A to Micro-USB | Jetson ↔ NodeMCU UART |

> 📁 See [`hardware/README.md`](hardware/README.md) for full wiring diagram and pin reference.

---

## 🤖 AI Model — YOLOv5

### Architecture
```
Input (640×640) → Backbone (CSPDarknet53) → Neck (PANet) → Head → Detections
```

| Stage | Component | Role |
|---|---|---|
| **Backbone** | CSPDarknet53 | Feature extraction |
| **Neck** | PANet (FPN) | Multi-scale feature fusion |
| **Head** | YOLO Detection Head | Bounding boxes + confidence |

### Training Configuration

| Parameter | Value |
|---|---|
| Model | YOLOv5s |
| Image Size | 640×640 |
| Batch Size | 16 |
| Epochs | 50 |
| Optimizer | SGD |
| Framework | PyTorch (Ultralytics) |

### Performance

| Metric | Value |
|---|---|
| **mAP@0.5** | **~91.6%** ✅ |
| Precision | ~91% |
| Recall | ~88% |
| F1 Score | ~89% |
| Inference Time | ~20ms/frame |

> 📁 See [`dataset/README.md`](dataset/README.md) for dataset details and training instructions.

---

## ⚙️ PD Controller

The **NodeMCU** runs a Proportional-Derivative (PD) controller to align the camera with the fire center:

**Error:**
```
eₓ = x_frame_center − x_fire
eᵧ = y_fire − y_frame_center
```

**Control Output:**
```
Output_x = Kp × eₓ + Kd × (eₓ − eₓ_prev)
Output_y = Kp × eᵧ + Kd × (eᵧ − eᵧ_prev)
```

**Parameters:**

| Parameter | Value |
|---|---|
| Frame Center | (320, 240) |
| Kp (Proportional Gain) | 0.06 |
| Kd (Derivative Gain) | 0.02 |
| Servo Range | 0° – 180° |
| Initial Position | (90°, 90°) |

---

## 📊 Results

### Platform Comparison

| Parameter | Laptop / PC | Jetson Nano |
|---|---|---|
| FPS | ~25–30 | ~10–12 |
| Power | Higher | Lower |
| Detection Delay | Negligible | ~0.2s |
| Portability | Low | High ✅ |

### Key Observations
- ✅ Accurate dynamic fire tracking via pan-and-tilt
- ✅ Smooth, stable servo response with PD tuning
- ✅ LED triggers correctly on every fire detection
- ✅ No jitter with external 5V servo power supply
- ✅ Tested with candle flame in controlled indoor environment

> 📁 See [`results/README.md`](results/README.md) for full performance breakdown.

---

## 📁 Project Structure

```
smart-fire-tracking-system/
│
├── code/
│   ├── jetson_nano/
│   │   └── detect_and_send.py      # YOLOv5 detection on Jetson Nano + serial TX
│   ├── laptop/
│   │   └── detect_and_send.py      # YOLOv5 detection on PC + serial TX
│   └── nodemcu/
│       └── pd_controller.ino       # Arduino PD controller for servo tracking
│
├── docs/
│   └── thesis_final.pdf            # Complete B.Tech major project report
│
├── hardware/
│   └── README.md                   # Wiring diagram, components, pin reference
│
├── results/
│   └── README.md                   # Performance metrics and observations
│
├── dataset/
│   └── README.md                   # Dataset info and training instructions
│
├── requirements.txt                # Python dependencies
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- NVIDIA Jetson Nano (JetPack 4.6) **or** a PC with Python
- NodeMCU ESP8266 + Arduino IDE
- Logitech C270 webcam (or any USB webcam)

### 1. Clone the Repository
```bash
git clone https://github.com/praneeth-at-24fps/smart-fire-tracking-system.git
cd smart-fire-tracking-system
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 3. Flash NodeMCU
- Open `code/nodemcu/pd_controller.ino` in **Arduino IDE**
- Install library: `Servo.h` (built-in)
- Select board: **NodeMCU 1.0 (ESP-12E Module)**
- Upload to your NodeMCU

### 4. Run Fire Detection

**On PC/Laptop:**
```bash
# Edit COM port in the script first (default: COM16)
python code/laptop/detect_and_send.py
```

**On Jetson Nano:**
```bash
# Edit serial port in the script first (default: /dev/ttyUSB0)
python code/jetson_nano/detect_and_send.py
```

### 5. Place the Trained Model
Download `best.pt` (trained YOLOv5 weights) and place it in the project root, or update the model path in the scripts.

---

## 📦 Dataset

- **Source:** [Roboflow Fire Detection Dataset](https://universe.roboflow.com/fire-ulbsk/fire-detection-ackkx)
- **Format:** YOLOv5 (YOLO format bounding boxes)
- **Split:** 80% Train / 10% Val / 10% Test

> 📁 See [`dataset/README.md`](dataset/README.md) for full details and download instructions.

---

## ⚠️ Limitations

- 🏠 **Static deployment** — cannot track fire beyond camera range
- 🌫️ **Environmental sensitivity** — smoke/reflections may reduce accuracy
- 🔌 **No autonomous suppression** — detects and tracks only, no sprinkler control
- 🎯 **Single fire tracking** — designed for one fire source at a time
- 🔋 **External power required** — not battery-operated

---

## 🚀 Future Enhancements

| Enhancement | Description |
|---|---|
| 🤖 Mobile Robot Integration | Mount on a robot for wider area coverage |
| 🔥 Multi-Fire Detection | Detect and classify multiple fire sources |
| 🌡️ Thermal Camera Fusion | Improve detection in smoke/low-light |
| 📱 IoT Alert System | SMS/email/siren on fire detection |
| 💧 Fire Suppression | Connect to sprinklers/extinguishers |
| ☁️ Cloud Dashboard | Remote monitoring from anywhere |
| 🏠 Smart Home Integration | Alexa, Google Home, Zigbee compatibility |

---

## 👥 Team

| Name | Roll Number | Contribution |
|---|---|---|
| **Y. Praneeth** | 211FA05100 | System integration, PD controller, testing |
| B. Srinivas | 211FA05087 | Hardware setup, servo assembly |
| D. Vardhan | 211FA05138 | YOLOv5 training, dataset preparation |

**Supervisor:** Dr. G. S. R. Satyanarayana, Associate Professor, Dept. of ECE, VFSTR

---

## 📚 References

1. R. N. de Vasconcelos et al., *"Fire Detection with Deep Learning – A Comprehensive Review,"* Land, MDPI, 2024.
2. J. Pincott et al., *"Indoor Fire Detection Utilizing Computer Vision-Based Strategies,"* J. Building Engineering, Elsevier, 2022.
3. K. Muhammad et al., *"Efficient Deep CNN-Based Fire Detection and Localization in Video Surveillance,"* IEEE Trans. Systems, Man, Cybernetics, 2019.
4. A. Ojha et al., *"Intelligent Indoor Emergency Evacuation System Using IoT-Enabled WSNs,"* IEEE IoT Journal, 2024.
5. V. Spurny et al., *"Autonomous Firefighting Inside Buildings by an UAV,"* IEEE Access, 2021.
6. Ultralytics YOLOv5 — https://github.com/ultralytics/yolov5
7. Roboflow Fire Dataset — https://universe.roboflow.com/fire-ulbsk/fire-detection-ackkx

---

<p align="center">
  Made with ❤️ at <b>VFSTR University</b>, Guntur, Andhra Pradesh — May 2025
</p>
