import numpy as np
import cv2
import os

# -----------------------------
# Set dataset base path
# -----------------------------
base_path = r"D:\I5\Image_processing\Image_project\Image_Processing\dataset\images"

def check_brightness_contrast(image_path):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    mean = np.mean(img)
    std = np.std(img)
    return mean, std

def check_dataset_quality(images_dir):
    for image_file in os.listdir(images_dir):
        path = os.path.join(images_dir, image_file)
        if not image_file.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        mean, std = check_brightness_contrast(path)
        if mean < 50 or mean > 200 or std < 20:
            print(f"Image may need adjustment: {path}, brightness={mean:.1f}, contrast={std:.1f}")

# Apply to all splits
for split in ["train", "val", "test"]:
    check_dataset_quality(os.path.join(base_path, split))
