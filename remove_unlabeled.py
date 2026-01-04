import os
import cv2

# 🔥 dataset is INSIDE Image_Processing
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset", "images")

def remove_invalid_images(images_dir):
    removed = 0

    if not os.path.exists(images_dir):
        print(f"[SKIP] Folder not found: {images_dir}")
        return

    for img_name in os.listdir(images_dir):
        img_path = os.path.join(images_dir, img_name)

        if not img_name.lower().endswith(('.jpg', '.jpeg', '.png')):
            continue

        img = cv2.imread(img_path)
        if img is None:
            os.remove(img_path)
            removed += 1

    print(f"Removed {removed} invalid images from {images_dir}")

for split in ["train", "val", "test"]:
    images_path = os.path.join(DATASET_DIR, split)
    remove_invalid_images(images_path)
