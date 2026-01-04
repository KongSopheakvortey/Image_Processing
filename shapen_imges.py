import os
import cv2
import numpy as np

# -----------------------------
# Base path to your dataset
# -----------------------------
base_path = r"D:\I5\Image_processing\Image_project\Image_Processing\dataset\images"

# -----------------------------
# Sharpening function
# -----------------------------
def sharpen_image(img):
    """Sharpen the image using a kernel."""
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    return cv2.filter2D(img, -1, kernel)

def sharpen_dataset(images_dir):
    """Sharpen all images in a directory."""
    for image_file in os.listdir(images_dir):
        path = os.path.join(images_dir, image_file)
        if not image_file.lower().endswith((".jpg", ".jpeg", ".png")):
            continue
        img = cv2.imread(path)
        if img is None:
            print(f"Cannot read image: {path}")
            continue
        img = sharpen_image(img)
        cv2.imwrite(path, img)
        print(f"Sharpened image: {path}")

# -----------------------------
# Apply sharpening to all splits
# -----------------------------
for split in ["train", "val", "test"]:
    split_path = os.path.join(base_path, split)
    print(f"\nSharpening images in split: {split}")
    sharpen_dataset(split_path)

print("\n✅ Image sharpening completed!")
