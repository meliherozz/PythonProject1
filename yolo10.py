import cv2
import supervision as sv
from ultralytics import YOLO

model = YOLO("best.pt")   # 🔥 DOĞRUSU BU

cap = cv2.VideoCapture(0)

box_annotator = sv.BoxAnnotator()
label_annotator = sv.LabelAnnotator()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.25)[0]
    detections = sv.Detections.from_ultralytics(results)

    print(detections)  # 👈 debug için

    annotated = box_annotator.annotate(frame, detections)
    annotated = label_annotator.annotate(annotated, detections)

    cv2.imshow("Webcam", annotated)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
