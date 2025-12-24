from PIL import Image
import imagehash
import os

folder = "stop sign/images"
hashes = {}

for filename in os.listdir(folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        path = os.path.join(folder, filename)
        try:
            img = Image.open(path)
            img_hash = imagehash.phash(img)

            if img_hash in hashes:
                # duplicate found
                os.remove(path)
            else:
                hashes[img_hash] = filename

        except Exception as e:
            print(f"Error with {filename}: {e}")
