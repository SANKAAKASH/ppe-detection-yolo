import cv2
from ultralytics import YOLO

# Load your trained model
model = YOLO("best.pt")  # Make sure best.pt is in the same folder

# Start webcam
cap = cv2.VideoCapture(0)  # default camera

if not cap.isOpened():
    print("Error: Cannot access camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to capture frame")
        break

    # Run YOLO on each frame
    results = model(frame)[0]

    # Draw bounding boxes
    annotated = results.plot()

    # Show the video
    cv2.imshow("Live PPE Detection (Helmet + Gloves)", annotated)

    # Exit on Q key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
