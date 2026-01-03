

# 🦺 PPE Detection System using YOLO

### Helmet • Gloves • Safety Vest Detection (Computer Vision)

An **end-to-end Computer Vision project** that detects **Personal Protective Equipment (PPE)**—**helmets, gloves, and safety vests**—from images, videos, and live camera feeds to ensure **industrial safety compliance**.

This system is designed for **real-world deployment scenarios** such as construction sites, factories, and warehouses using **YOLO, OpenCV, and PyTorch**.

---

## 📌 Problem Statement

Industrial accidents often occur due to **non-compliance with safety equipment usage**. Manual monitoring is error-prone, slow, and not scalable.

This project solves that problem by:

* Automatically detecting PPE from visual data
* Supporting **real-time monitoring**
* Enabling **scalable and automated safety enforcement**

---

## 🎯 Key Features

* ✅ Helmet, gloves, and safety vest detection
* ✅ Image, video, and live camera inference
* ✅ Real-time bounding box visualization
* ✅ YOLO-based high-speed detection
* ✅ Modular & deployment-ready architecture

---

## 🧠 Tech Stack

* **Programming Language:** Python
* **Computer Vision:** OpenCV
* **Deep Learning:** PyTorch
* **Object Detection:** YOLO (Ultralytics)
* **Inference Types:** Image, Video, Live Camera / RTSP
* **Version Control:** Git & GitHub

---

## 🏗️ System Architecture (High-Level)

```
┌──────────────┐
│ Image / Video│
│ Camera Feed  │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Preprocessing│
│ Resize, Norm │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ YOLO Model   │
│ (PPE Classes)│
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Postprocess  │
│ Bounding Box │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│ Visualization│
│ / Alerts     │
└──────────────┘
```

---

## 🔄 End-to-End Pipeline

```
Data Collection
      ↓
Image / Video Annotation
      ↓
Dataset Preparation (YOLO format)
      ↓
Model Training (YOLO + PyTorch)
      ↓
Model Evaluation
      ↓
Inference (Image / Video / Live Feed)
      ↓
Deployment-Ready CV System
```

---

## 📂 Project Structure

```
ppe-detection-yolo/
│
├── data/
│   ├── images/
│   │   ├── train/
│   │   └── val/
│   ├── labels/
│   │   ├── train/
│   │   └── val/
│   └── data.yaml
│
├── models/
│   └── best.pt
│
├── src/
│   ├── detect_image.py
│   ├── detect_video.py
│   ├── detect_rtsp.py
│   └── utils.py
│
├── notebooks/
│   └── training.ipynb
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🏷️ Classes Detected

| Class ID | PPE Item    |
| -------- | ----------- |
| 0        | Helmet      |
| 1        | Gloves      |
| 2        | Safety Vest |

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/<your-username>/ppe-detection-yolo.git
cd ppe-detection-yolo
pip install -r requirements.txt
```

---

## ▶️ How to Run Inference

### 🔹 Image Detection

```bash
python src/detect_image.py --img data/sample.jpg
```

### 🔹 Video Detection

```bash
python src/detect_video.py --video sample.mp4
```

### 🔹 Live Camera / RTSP Stream

```bash
python src/detect_rtsp.py --source 0
# or
python src/detect_rtsp.py --source rtsp://<camera_url>
```

---

## 🧪 Model Training (Overview)

* Custom PPE dataset prepared in **YOLO annotation format**
* Data split into **train / validation**
* Trained using **YOLO architecture**
* Optimized for **real-time inference**
* Evaluated using detection confidence and visual accuracy

---

## 📊 Sample Output (Conceptual)

```
[Helmet]       ✔ Detected
[Gloves]       ✔ Detected
[Safety Vest]  ❌ Not Detected
```

Bounding boxes are drawn in real time with class labels and confidence scores.

---

## 🚀 Use Cases

* 🏭 Manufacturing plant safety monitoring
* 🚧 Construction site PPE compliance
* 🏗️ Warehouse & logistics safety automation
* 📹 CCTV-based industrial surveillance

---

## 🔮 Future Enhancements

* RTSP-based multi-camera support
* Edge deployment (ONNX / TensorRT)
* PPE violation alerts (email / dashboard)
* Analytics dashboard for compliance tracking
* Integration with cloud services (Azure / AWS)

---

## 🧠 Learning Outcomes

* Hands-on experience with **YOLO & OpenCV**
* Real-time computer vision pipelines
* Dataset preparation & annotation
* Production-minded CV system design
* Industrial AI use-case exposure

---

## 👤 Author

**Sanka Akash**
📧 [ursakash9@gmail.com](mailto:ursakash9@gmail.com)
🔗 GitHub: [https://github.com/SANKAAKASH](https://github.com/SANKAAKASH)
🔗 LinkedIn: [https://www.linkedin.com/in/sankaakash/](https://www.linkedin.com/in/sankaakash/)

---


