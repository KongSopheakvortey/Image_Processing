import os
import cv2
import numpy as np

# -----------------------------
# Base path
# -----------------------------
base_path = r"D:\I5\Image_processing\Image_project\Image_Processing\dataset\images"

# -----------------------------
# Functions
# -----------------------------
def check_brightness_contrast(image_path):
    """Return mean brightness and standard deviation (contrast) of an image."""
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return None, None
    mean = np.mean(img)
    std = np.std(img)
    return mean, std

def adjust_brightness_contrast(img, target_brightness=128, target_contrast=64):
    """Automatically adjust brightness and contrast."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mean = np.mean(gray)
    std = np.std(gray)
    # Avoid division by zero
    alpha = target_contrast / (std + 1e-5)
    beta = target_brightness - alpha * mean
    adjusted = cv2.convertScaleAbs(img, alpha=alpha, beta=beta)
    return adjusted

def fix_brightness_contrast(images_dir):
    """Fix images that are too dark, too bright, or low contrast."""
    for image_file in os.listdir(images_dir):
        path = os.path.join(images_dir, image_file)
        if not image_file.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        mean, std = check_brightness_contrast(path)
        if mean is None:
            print(f"Cannot read image: {path}")
            continue
        if mean < 50 or mean > 200 or std < 20:
            img = cv2.imread(path)
            img = adjust_brightness_contrast(img)
            cv2.imwrite(path, img)
            print(f"Adjusted brightness/contrast: {path}")

# -----------------------------
# Apply to dataset splits
# -----------------------------
for split in ["train", "val", "test"]:
    split_path = os.path.join(base_path, split)
    fix_brightness_contrast(split_path)
