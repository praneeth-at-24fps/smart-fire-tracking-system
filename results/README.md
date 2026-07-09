# Model Results

## YOLOv5 Training Summary

| Metric | Value |
|---|---|
| **Precision** | ~0.91 (91%) |
| **Recall** | ~0.88 (88%) |
| **F1 Score** | ~0.89 (89%) |
| **mAP@0.5** | **~91.6%** |
| **Inference Time** | ~20ms / frame |
| Epochs | 50 |
| Image Size | 640×640 |
| Batch Size | 16 |
| Optimizer | SGD |

---

## Platform Comparison

| Parameter | Laptop / PC | Jetson Nano |
|---|---|---|
| FPS | ~25–30 | ~10–12 |
| Power Consumption | Higher | Lower |
| Detection Delay | Negligible | ~0.2s |
| Portability | Low | High |
| Cost | High | Low |

---

## PD Controller Parameters

| Parameter | Value |
|---|---|
| Frame Center | (320, 240) |
| Proportional Gain (Kp) | 0.06 |
| Derivative Gain (Kd) | 0.02 |
| Servo Range | 0° – 180° |
| Initial Position | (90°, 90°) |

---

## Observations

- ✅ Fire successfully detected and dynamically tracked in real-time
- ✅ Servo response smooth and stable with PD tuning
- ✅ LED indicator triggered correctly on every fire detection event
- ✅ Pan-and-tilt mechanism operated without jitter on external 5V supply
- ✅ Jetson Nano achieves ~10-12 FPS — sufficient for real-time tracking
- ✅ System tested with candle flame as fire source in controlled indoor environment

---

## Demo Videos

| Platform | Link |
|---|---|
| 💻 PC-Based Tracking | [Watch on YouTube](https://youtu.be/tlpzv_JUzzk?feature=shared) |
| 🤖 Jetson Nano Tracking | [Watch on YouTube](https://youtube.com/shorts/FQSGmaT9vws?feature=shared) |
| 🔧 Pan & Tilt Assembly | [Watch on YouTube](https://youtu.be/kbYUJC541yE?feature=shared) |
