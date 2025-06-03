import os
import random
import shutil

merged_images = r"E:\New Model\dataset\images"
merged_labels = r"E:\New Model\dataset\labels"

# Output structure
output_base = "final_dataset2"
train_img_dir = os.path.join(output_base, "images/train")
val_img_dir = os.path.join(output_base, "images/val")
train_lbl_dir = os.path.join(output_base, "labels/train")
val_lbl_dir = os.path.join(output_base, "labels/val")

# Create directories
os.makedirs(train_img_dir, exist_ok=True)
os.makedirs(val_img_dir, exist_ok=True)
os.makedirs(train_lbl_dir, exist_ok=True)
os.makedirs(val_lbl_dir, exist_ok=True)

# Split ratio
split_ratio = 0.8

image_files = [f for f in os.listdir(merged_images) if f.endswith(('.jpg', '.png', '.jpeg'))]
random.shuffle(image_files)

split_point = int(len(image_files) * split_ratio)
train_files = image_files[:split_point]
val_files = image_files[split_point:]

def copy_pair(files, src_img_dir, src_lbl_dir, dst_img_dir, dst_lbl_dir):
    for fname in files:
        base = os.path.splitext(fname)[0]
        img_src = os.path.join(src_img_dir, fname)
        lbl_src = os.path.join(src_lbl_dir, base + ".txt")
        shutil.copy(img_src, os.path.join(dst_img_dir, fname))
        if os.path.exists(lbl_src):
            shutil.copy(lbl_src, os.path.join(dst_lbl_dir, base + ".txt"))

copy_pair(train_files, merged_images, merged_labels, train_img_dir, train_lbl_dir)
copy_pair(val_files, merged_images, merged_labels, val_img_dir, val_lbl_dir)

print(f"✅ Split complete: {len(train_files)} train and {len(val_files)} val images.")
