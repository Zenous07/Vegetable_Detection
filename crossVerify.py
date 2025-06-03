import cv2
import os

# Directories for images and labels
img_dir = r"E:\New Model\final_dataset2\images\train"
lbl_dir = r"E:\New Model\final_dataset2\labels\train"

# Class names corresponding to YOLO label indices
class_names = ['soybeans', 'peas', 'onion', 'potato', 'raddish', 'tomato', 'cabbage', 'carrot', 'Cauliflower',
               'chilli', 'corn', 'cucumber', 'eggplant', 'garlic', 'lemon', 'lettuce', 'beetroot', 'bell_pepper',
               'Spinach', 'sweet potato', 'turnip']

# Show first 10 images for verification
for fname in os.listdir(img_dir)[:10]:  # Modify this range as needed
    path = os.path.join(img_dir, fname)
    label_path = os.path.join(lbl_dir, os.path.splitext(fname)[0] + ".txt")

    # Read the image
    img = cv2.imread(path)
    h, w = img.shape[:2]

    # Check if the label file exists for the image
    if os.path.exists(label_path):
        with open(label_path) as f:
            for line in f:
                # Parse the label file - class ID (cls), and bounding box info
                cls, cx, cy, bw, bh = map(float, line.strip().split())

                # Convert YOLO format (cx, cy, bw, bh) to (x1, y1, x2, y2)
                x1 = int((cx - bw / 2) * w)
                y1 = int((cy - bh / 2) * h)
                x2 = int((cx + bw / 2) * w)
                y2 = int((cy + bh / 2) * h)

                # Draw rectangle around the object
                cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

                # Use class index to get the class name
                class_name = class_names[int(cls)]

                # Put the class name text on the image
                cv2.putText(img, class_name, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # Show the labeled image
    cv2.imshow("Labeled Image", img)
    cv2.waitKey(0)  # Wait for a key press to show next image

# Close all OpenCV windows
cv2.destroyAllWindows()
