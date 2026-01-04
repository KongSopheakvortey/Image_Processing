from ultralytics import YOLO
import os

# Paths
train_images = r"D:\I5\Image_processing\Image_project\Image_Processing\dataset\images\train"
output_dir = r"D:\I5\Image_processing\Image_project\Image_Processing\dataset\images_with_boxes"
os.makedirs(output_dir, exist_ok=True)

# Load YOLOv8 model
model = YOLO("yolov8n.pt")

# Detect only stop signs (class index = 11 in COCO)
results = model.predict(
    source=f"{train_images}/*.jpg",
    classes=[11],  # only detect class 11 (stop sign)
    save=True,
    save_txt=True,
    project=output_dir,
    name="traffic_signs"
)
