import os

image_files = {f.rsplit('.', 1)[0] for f in os.listdir("stop sign/images")}
label_files = {f.rsplit('.', 1)[0] for f in os.listdir("stop sign/labels")}

# Images without labels
missing_labels = image_files - label_files
print(f"Images without labels: {missing_labels}")

# Labels without images
missing_images = label_files - image_files
print(f"Labels without images: {missing_images}")
