import os
import shutil

from glob import glob

# Root folder where the 18 datasets are stored
source_root = r"C:\Users\Zenous\Downloads\Final Dataset"
merged_root = r"E:\New Model"
merged_images_dir = os.path.join(merged_root, "images")
merged_labels_dir = os.path.join(merged_root, "labels")
os.makedirs(merged_images_dir, exist_ok=True)
os.makedirs(merged_labels_dir, exist_ok=True)

global_class_list = []
class_map = {}  # (dataset_index, old_class_id) -> new_class_id

# Step 1: First pass — build global class list and ID map
for i, dataset in enumerate(sorted(os.listdir(source_root))):
    dataset_path = os.path.join(source_root, dataset)
    classes_file = os.path.join(dataset_path, "classes.txt")

    if not os.path.isfile(classes_file):
        print(f"⚠️ Skipping {dataset} — no classes.txt found")
        continue

    with open(classes_file, "r") as f:
        local_classes = [line.strip() for line in f if line.strip()]

    for local_id, class_name in enumerate(local_classes):
        if class_name not in global_class_list:
            global_class_list.append(class_name)

        global_id = global_class_list.index(class_name)
        class_map[(i, local_id)] = global_id

print(f"✅ Total unique classes: {len(global_class_list)}")

# Step 2: Second pass — copy images, remap labels
img_counter = 0
for i, dataset in enumerate(sorted(os.listdir(source_root))):
    dataset_path = os.path.join(source_root, dataset)
    images_dir = os.path.join(dataset_path, "images")
    labels_dir = os.path.join(dataset_path, "labels")

    if not os.path.isdir(images_dir) or not os.path.isdir(labels_dir):
        continue

    for img_file in glob(os.path.join(images_dir, "*.*")):
        base = os.path.splitext(os.path.basename(img_file))[0]
        label_file = os.path.join(labels_dir, base + ".txt")

        # New filenames to avoid name collisions
        new_base = f"{img_counter:06d}"
        new_img_file = os.path.join(merged_images_dir, new_base + os.path.splitext(img_file)[1])
        new_label_file = os.path.join(merged_labels_dir, new_base + ".txt")

        # Copy image
        shutil.copy(img_file, new_img_file)

        # Convert and copy label
        if os.path.exists(label_file):
            with open(label_file, "r") as lf_in, open(new_label_file, "w") as lf_out:
                for line in lf_in:
                    parts = line.strip().split()
                    if len(parts) < 5:
                        continue
                    old_class_id = int(parts[0])
                    new_class_id = class_map.get((i, old_class_id))
                    lf_out.write(" ".join([str(new_class_id)] + parts[1:]) + "\n")

        img_counter += 1

print(f"✅ Merged {img_counter} images with remapped labels.")

# Step 3: Create data.yaml
with open(os.path.join(merged_root, "data.yaml"), "w") as f:
    f.write(f"train: images\n")
    f.write(f"val: images  # You can split later\n")
    f.write(f"nc: {len(global_class_list)}\n")
    f.write(f"names: {global_class_list}\n")

print("✅ Merged dataset ready at:", merged_root)
