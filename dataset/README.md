# Dataset

## Fire Detection Dataset

| Property | Details |
|---|---|
| **Source** | [Roboflow Universe](https://universe.roboflow.com/fire-ulbsk/fire-detection-ackkx) |
| **Format** | YOLOv5 (bounding box + class label) |
| **Classes** | `fire` |
| **Annotations** | Manually verified |

---

## Dataset Split

| Split | Percentage |
|---|---|
| Training Set | 80% |
| Validation Set | 10% |
| Test Set | 10% |

---

## Augmentations Applied

To improve model robustness, the following augmentations were applied during training:

- Random scaling
- Brightness shifts
- Horizontal flipping

---

## How to Download

```python
from roboflow import Roboflow

rf = Roboflow(api_key="YOUR_API_KEY")
project = rf.workspace("fire-ulbsk").project("fire-detection-ackkx")
version = project.version(1)
dataset = version.download("yolov5")
```

> **Note:** Replace `YOUR_API_KEY` with your Roboflow API key from [app.roboflow.com](https://app.roboflow.com)

---

## Training on Google Colab

```bash
# Clone YOLOv5
git clone https://github.com/ultralytics/yolov5
pip install -r requirements.txt

# Train
python train.py \
  --img 640 \
  --batch 16 \
  --epochs 50 \
  --data /content/yolov5/dataset/data.yaml \
  --weights yolov5s.pt \
  --name fire-detection-model
```
