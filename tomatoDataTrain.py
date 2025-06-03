from ultralytics import YOLO

model = YOLO("yolo11n.yaml").load("yolo11n.pt")

results = model.train(data="data.yaml", epochs=10, imgsz=640)

print(results)
