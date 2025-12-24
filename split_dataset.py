import os
import random
import shutil

# Paths
image_folder = r"E:\I5\Image Processing\Project\stop sign\images"
label_folder = r"E:\I5\Image Processing\Project\stop sign\labels"
output_folder = r"E:\I5\Image Processing\Project\dataset"

# Create folders
for split in ["train", "val", "test"]:
    os.makedirs(os.path.join(output_folder, "images", split), exist_ok=True)
    os.makedirs(os.path.join(output_folder, "labels", split), exist_ok=True)

# Get all images
all_images = [f for f in os.listdir(image_folder) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
random.shuffle(all_images)  # shuffle for random split

# Split ratios
num_images = len(all_images)
train_end = int(0.7 * num_images)
val_end = int(0.85 * num_images)

train_images = all_images[:train_end]
val_images = all_images[train_end:val_end]
test_images = all_images[val_end:]

# Function to copy images and labels
def copy_split(images, split_name):
    for img in images:
        # Copy image
        shutil.copy(os.path.join(image_folder, img),
                    os.path.join(output_folder, "images", split_name, img))
        # Copy corresponding label
        label_file = os.path.join(label_folder, img.rsplit('.', 1)[0] + '.txt')
        if os.path.exists(label_file):
            shutil.copy(label_file,
                        os.path.join(output_folder, "labels", split_name, os.path.basename(label_file)))

# Copy to splits
copy_split(train_images, "train")
copy_split(val_images, "val")
copy_split(test_images, "test")

print("Dataset split completed!")
