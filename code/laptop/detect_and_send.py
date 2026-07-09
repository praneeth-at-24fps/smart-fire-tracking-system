"""
Smart Fire Tracking System — Laptop / PC
Fire Detection & Coordinate Transmission via Serial

Author  : Y. Praneeth (211FA05100), B. Srinivas (211FA05087), D. Vardhan (211FA05138)
Project : Indoor Fire Detection and Tracking — B.Tech Major Project
College : VFSTR University, Guntur, Andhra Pradesh — May 2025
"""

import serial
import time
import cv2
from ultralytics import YOLO

# ── Serial Configuration ──────────────────────────────────────────────────────
SERIAL_PORT = 'COM16'          # Update to your NodeMCU COM port (e.g. COM3, COM16)
BAUD_RATE   = 9600

ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
time.sleep(2)                  # Wait for NodeMCU to reset

# ── Model & Camera Setup ──────────────────────────────────────────────────────
model = YOLO('best84.pt')      # Path to your trained YOLOv5 weights
cap   = cv2.VideoCapture(0)    # 0 = default webcam

print("✅ System ready. Press Q to quit.")

# ── Main Detection Loop ───────────────────────────────────────────────────────
while True:
    ret, frame = cap.read()
    if not ret:
        break

    results        = model(frame)
    annotated_frame = results[0].plot()

    for box in results[0].boxes:
        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()

        # Calculate bounding box center
        center_x = int((x1 + x2) / 2)
        center_y = int((y1 + y2) / 2)

        message = f"{center_x},{center_y}\n"
        print(f"📤 Sending: {message.strip()}")
        ser.write(message.encode())

    cv2.imshow("Fire Detection — PC", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ── Cleanup ───────────────────────────────────────────────────────────────────
cap.release()
cv2.destroyAllWindows()
ser.close()
print("🛑 System shutdown cleanly.")
