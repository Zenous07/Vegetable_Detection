import os
import xml.etree.ElementTree as ET

# Set your paths
annotations_dir = r"C:\Users\Zenous\Downloads\Tomato Dataset\annotations"  # folder with .xml files
images_dir = r"C:\Users\Zenous\Downloads\Tomato Dataset\images"  # folder with .png files
output_labels_dir = r"C:\Users\Zenous\Downloads\Tomato Dataset\text"  # where YOLO .txt files will go

# Create output folder if it doesn't exist
os.makedirs(output_labels_dir, exist_ok=True)

# Class name list — index is the class ID
classes = ['tomato']


def convert(size, box):
    dw = 1. / size[0]
    dh = 1. / size[1]
    x = (box[0] + box[1]) / 2.0
    y = (box[2] + box[3]) / 2.0
    w = box[1] - box[0]
    h = box[3] - box[2]
    return (x * dw, y * dh, w * dw, h * dh)


for filename in os.listdir(annotations_dir):
    if not filename.endswith('.xml'):
        continue

    xml_path = os.path.join(annotations_dir, filename)
    tree = ET.parse(xml_path)
    root = tree.getroot()

    image_filename = root.find('filename').text
    img_path = os.path.join(images_dir, image_filename)

    size = root.find('size')
    width = int(size.find('width').text)
    height = int(size.find('height').text)

    yolo_output = []

    for obj in root.iter('object'):
        cls_name = obj.find('name').text
        if cls_name not in classes:
            continue
        cls_id = classes.index(cls_name)

        xmlbox = obj.find('bndbox')
        box = (
            float(xmlbox.find('xmin').text),
            float(xmlbox.find('xmax').text),
            float(xmlbox.find('ymin').text),
            float(xmlbox.find('ymax').text)
        )

        bbox = convert((width, height), box)
        yolo_output.append(f"{cls_id} {' '.join([f'{a:.6f}' for a in bbox])}")

    txt_filename = os.path.splitext(filename)[0] + '.txt'
    txt_path = os.path.join(output_labels_dir, txt_filename)

    with open(txt_path, 'w') as f:
        f.write('\n'.join(yolo_output))
