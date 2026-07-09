"""
Smart Fire Tracking System — Jetson Nano
Fire Detection & Coordinate Transmission via Serial

Author  : Y. Praneeth (211FA05100), B. Srinivas (211FA05087), D. Vardhan (211FA05138)
Project : Indoor Fire Detection and Tracking — B.Tech Major Project
College : VFSTR University, Guntur, Andhra Pradesh — May 2025
"""

import serial
import time
import cv2
import torch
from ultralytics import YOLO

# ── Serial Configuration ──────────────────────────────────────────────────────
SERIAL_PORT = '/dev/ttyUSB0'   # Update based on your actual device
BAUD_RATE   = 9600

def initialize_serial():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)
        print(f"✅ Serial connection established on {SERIAL_PORT}.")
        return ser
    except Exception as e:
        print(f"❌ Serial connection failed on {SERIAL_PORT}: {e}")
        return None

# ── Model & Camera Setup ──────────────────────────────────────────────────────
ser        = initialize_serial()
model_path = "/home/pt/Desktop/SectionB/best.pt"   # Path to trained YOLOv5 weights
model      = YOLO(model_path)
device     = 'cuda' if torch.cuda.is_available() else 'cpu'
print(f"✅ YOLOv5 model loaded on {device.upper()}.")

cap = cv2.VideoCapture('/dev/video0', cv2.CAP_V4L2)
cap.set(cv2.CAP_PROP_FRAME_WIDTH,  320)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)

if not cap.isOpened():
    print("❌ Camera not detected.")
    if ser and ser.is_open:
        ser.close()
    exit()
else:
    print("✅ Camera initialized.")

# ── Main Detection Loop ───────────────────────────────────────────────────────
try:
    while True:
        start = time.time()
        ret, frame = cap.read()

        if not ret or frame is None:
            print("⚠ Camera returned an empty frame.")
            continue

        results        = model(frame, device=device, verbose=False)
        annotated_frame = results[0].plot()
        fire_detected  = False

        for result in results:
            for box in result.boxes:
                conf     = box.conf[0].item()
                class_id = int(box.cls[0].item())

                if conf < 0.5:
                    continue

                if class_id == 0:           # Fire class ID
                    fire_detected = True
                    x1, y1, x2, y2 = box.xyxy[0]

                    # Calculate bounding box center
                    cx = int((x1 + x2) / 2)
                    cy = int((y1 + y2) / 2)
                    print(f"📤 Fire @ center: ({cx}, {cy})")

                    message = f"{x1},{y1},{x2},{y2}\n"

                    if ser and ser.is_open:
                        try:
                            ser.write(message.encode())
                        except serial.SerialException as e:
                            print(f"⚠ Serial write failed: {e}")
                            ser.close()
                            ser = None
                    else:
                        print("🔌 Serial port unavailable. Trying to reconnect...")
                        ser = initialize_serial()

        print("🔥 Fire detected!" if fire_detected else "🚫 No fire detected.")

        fps = 1 / (time.time() - start)
        cv2.putText(annotated_frame, f"FPS: {fps:.2f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Fire Detection — Jetson Nano", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()
    if ser and ser.is_open:
        ser.close()
    print("🛑 System shutdown cleanly.")
