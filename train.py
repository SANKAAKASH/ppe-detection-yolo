from ultralytics import YOLO

# Load YOLOv8 nano model (fast)
model = YOLO("yolov8n.pt")

# Train
model.train(
    data="data.yaml",
    epochs=30,
    imgsz=640,
    batch=8
)
