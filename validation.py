from ultralytics import YOLO

model = YOLO(r"E:\Detection\runs\detect\train\weights\best.pt")  # Load your trained model
metrics = model.val(data="data.yaml", imgsz=640)
