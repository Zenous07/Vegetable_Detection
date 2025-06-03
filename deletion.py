import os
import random
import shutil

# Modify these paths
images_dir = r"C:\Users\Zenous\Downloads\Tomato Dataset - Copy\images"
labels_dir = r"C:\Users\Zenous\Downloads\Tomato Dataset - Copy\labels"
keep_count = 100  # Number of images/labels to keep

# Get all image files (you can extend extensions if needed)
image_extensions = ('.jpg', '.jpeg', '.png')
image_files = [f for f in os.listdir(images_dir) if f.lower().endswith(image_extensions)]

# Check there are enough files
if len(image_files) <= keep_count:
    print("Dataset has fewer or equal to 100 images. No need to remove anything.")
    exit()

# Randomly select 100 image files to keep
selected_images = set(random.sample(image_files, keep_count))

# Delete unselected images and their corresponding labels
for img_file in image_files:
    if img_file not in selected_images:
        img_path = os.path.join(images_dir, img_file)
        label_name = os.path.splitext(img_file)[0] + ".txt"
        label_path = os.path.join(labels_dir, label_name)

        # Delete image
        if os.path.exists(img_path):
            os.remove(img_path)

        # Delete label
        if os.path.exists(label_path):
            os.remove(label_path)

print(f"Dataset pruned to {keep_count} image-label pairs.")
