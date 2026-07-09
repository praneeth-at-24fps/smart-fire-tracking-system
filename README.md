# 🔥 Smart Indoor Fire Detection and Tracking System

> B.Tech Major Project | Electronics and Communication Engineering  
> Vignan's Foundation for Science, Technology and Research (VFSTR) | May 2025

---

## 👥 Team

| Name | Roll Number |
|---|---|
| B. Srinivas | 211FA05087 |
| Y. Praneeth | 211FA05100 |
| D. Vardhan | 211FA05138 |

**Supervisor:** Dr. G. S. R. Satyanarayana, Dept. of ECE, VFSTR

---

## 📌 Project Overview

This project presents a **real-time AI-based indoor fire detection and tracking system** that:
- Detects fire using a **YOLOv5** deep learning model running on **NVIDIA Jetson Nano**
- Extracts fire coordinates and sends them via **serial (UART)** to a **NodeMCU ESP8266**
- Uses a **PD Controller** to control **pan-and-tilt servo motors** to track the fire
- Triggers an **LED alert** upon fire detection

---

## 🏗️ System Architecture

```
USB Webcam → Jetson Nano (YOLOv5) → Serial → NodeMCU → Servo Motors (Pan/Tilt)
                                                      → LED Indicator
```

---

## 🛠️ Hardware Components

| Component | Purpose |
|---|---|
| NVIDIA Jetson Nano | Edge AI inference (YOLOv5) |
| Logitech USB Webcam | Captures live video |
| NodeMCU ESP8266 | PD controller + servo control |
| 2x SG90 Servo Motors | Pan & tilt movement |
| LED + 220Ω Resistor | Visual fire alert |
| 5V External Power Supply | Powers servo motors |

---

## 🤖 AI Model — YOLOv5

- **Model:** YOLOv5s (Ultralytics)
- **Dataset:** [Roboflow Fire Detection Dataset](https://universe.roboflow.com/fire-ulbsk/fire-detection-ackkx)
- **Training:** 50 epochs, 640×640, Batch 16, SGD optimizer

### Performance Results

| Metric | Value |
|---|---|
| Precision | ~91% |
| Recall | ~88% |
| F1 Score | ~89% |
| **mAP@0.5** | **~91.6%** |
| Inference Time | ~20ms/frame |

---

## ⚙️ PD Controller

The NodeMCU uses a Proportional-Derivative (PD) controller to align the camera with the fire center:

```
Output_x = Kp * e_x + Kd * (e_x - e_x_prev)
Output_y = Kp * e_y + Kd * (e_y - e_y_prev)
```

| Parameter | Value |
|---|---|
| Kp (Proportional Gain) | 0.06 |
| Kd (Derivative Gain) | 0.02 |
| Frame Center | (320, 240) |
| Servo Range | 0° – 180° |

---

## 📊 Results

| Parameter | Laptop | Jetson Nano |
|---|---|---|
| FPS | ~25–30 | ~10–12 |
| Power Consumption | Higher | Lower |
| Detection Delay | Negligible | ~0.2s |
| Portability | Low | High |

---

## 🎥 Demo Videos

- 🎬 [PC-Based Fire Tracking](https://youtu.be/tlpzv_JUzzk?feature=shared)
- 🎬 [Jetson Nano Fire Tracking](https://youtube.com/shorts/FQSGmaT9vws?feature=shared)
- 🎬 [Pan & Tilt Assembly Testing](https://youtu.be/kbYUJC541yE?feature=shared)

---

## 🛠️ Tech Stack

- **YOLOv5** — Real-time object detection
- **OpenCV** — Image processing & camera interfacing
- **PyTorch** — Deep learning framework
- **Python** — Detection & coordinate transmission
- **Arduino (C++)** — NodeMCU PD controller firmware
- **Google Colab** — Model training

---

## 📁 Repository Contents

| File | Description |
|---|---|
| `thesis_final.pdf` | Complete B.Tech major project report |

---

## 🚀 Future Enhancements

- Mobile robot integration for wider coverage
- Multi-fire detection and classification
- Thermal camera fusion for smoky environments
- Automated IoT alert system (SMS/email)
- Fire suppression control (sprinklers)
- Cloud dashboard for remote monitoring

---

## 📄 License

This project is submitted as an academic major project at VFSTR University, May 2025.
