import os
import xml.etree.ElementTree as ET

# Paths (adjust if needed)
IMAGE_DIR = "Stop sign/images"
XML_DIR = "Stop sign/pascal"
YOLO_LABEL_DIR = "Stop sign/labels"

os.makedirs(YOLO_LABEL_DIR, exist_ok=True)

CLASS_NAME = "stop sign"
CLASS_ID = 0  # single class

for xml_file in os.listdir(XML_DIR):
    if not xml_file.endswith(".xml"):
        continue

    xml_path = os.path.join(XML_DIR, xml_file)
    tree = ET.parse(xml_path)
    root = tree.getroot()

    # Image size
    size = root.find("size")
    img_width = int(size.find("width").text)
    img_height = int(size.find("height").text)

    yolo_lines = []

    for obj in root.findall("object"):
        name = obj.find("name").text.lower()
        if name != CLASS_NAME:
            continue

        bndbox = obj.find("bndbox")
        xmin = float(bndbox.find("xmin").text)
        ymin = float(bndbox.find("ymin").text)
        xmax = float(bndbox.find("xmax").text)
        ymax = float(bndbox.find("ymax").text)

        x_center = ((xmin + xmax) / 2) / img_width
        y_center = ((ymin + ymax) / 2) / img_height
        width = (xmax - xmin) / img_width
        height = (ymax - ymin) / img_height

        yolo_lines.append(
            f"{CLASS_ID} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}"
        )

    # Save YOLO label
    txt_filename = xml_file.replace(".xml", ".txt")
    txt_path = os.path.join(YOLO_LABEL_DIR, txt_filename)

    with open(txt_path, "w") as f:
        f.write("\n".join(yolo_lines))

print("Conversion completed.")
