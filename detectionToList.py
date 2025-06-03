from ultralytics import YOLO

model = YOLO(r"C:\Users\Zenous\Downloads\train_detect\runs\detect\train\weights\best.pt")

results = model(r"C:\Users\Zenous\Downloads\Final Dataset\veg.jpeg")

detected_classes = []

for box in results[0].boxes:
    class_id = int(box.cls)
    class_name = model.names[class_id]
    detected_classes.append(class_name)

print(detected_classes)
