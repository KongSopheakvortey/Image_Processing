import os

image_folder = "stop sign/images"
label_folder = "stop sign/labels"

# Loop through all label files
for label_file in os.listdir(label_folder):
    # Construct the expected image path
    image_file = os.path.join(image_folder, label_file.rsplit('.', 1)[0] + '.jpg')  # adjust extension if needed

    # If the image doesn't exist, remove the label
    if not os.path.exists(image_file):
        os.remove(os.path.join(label_folder, label_file))
        print(f"Deleted label: {label_file}")
