import os
import shutil
from tqdm import tqdm
import kagglehub

# 1. Download SH17 dataset
print("Downloading SH17 dataset...")
dataset_path = kagglehub.dataset_download("mugheesahmad/sh17-dataset-for-ppe-detection")
print("Downloaded dataset at:", dataset_path)

# Paths inside the downloaded dataset
images_path = os.path.join(dataset_path, "images")
labels_path = os.path.join(dataset_path, "labels")

# Output filtered dataset folders
output_train_images = "dataset/train/images"
output_train_labels = "dataset/train/labels"

os.makedirs(output_train_images, exist_ok=True)
os.makedirs(output_train_labels, exist_ok=True)

# 2. Define the target PPE classes you want
TARGET_CLASSES = ["helmet", "gloves"]

# SH17 original class list
SH17_CLASSES = [
    "person", "head", "face", "glasses", "face-mask-medical",
    "face-guard", "ear", "earmuffs", "hands", "gloves", "foot",
    "shoes", "safety-vest", "tools", "helmet", "medical-suit", "safety-suit"
]

helmet_id = SH17_CLASSES.index("helmet")
gloves_id = SH17_CLASSES.index("gloves")

print("Helmet class ID:", helmet_id)
print("Gloves class ID:", gloves_id)

# 3. Filter dataset
print("Filtering dataset...")

for label_file in tqdm(os.listdir(labels_path)):
    if not label_file.endswith(".txt"):
        continue

    label_path = os.path.join(labels_path, label_file)

    contains_target = False

    with open(label_path, "r") as f:
        for line in f.readlines():
            class_id = int(line.split()[0])
            if class_id in [helmet_id, gloves_id]:
                contains_target = True
                break

    if not contains_target:
        continue

    # Copy label file
    shutil.copy(label_path, os.path.join(output_train_labels, label_file))

    # Copy matching image file
    image_name_jpg = label_file.replace(".txt", ".jpg")
    image_path = os.path.join(images_path, image_name_jpg)

    if os.path.exists(image_path):
        shutil.copy(image_path, os.path.join(output_train_images, image_name_jpg))

print("Filtering complete!")
print("Filtered images saved to dataset/train/images")
print("Filtered labels saved to dataset/train/labels")
