import os

# Folders to convert
folders = [
    "dataset/train/labels",
    "dataset/valid/labels"
]

# Mapping: original class → new class
# Hardhat (helmet) -> 0
# Gloves -> 1
valid_classes = {
    3: 0,   # Hardhat
    1: 1    # Gloves
}

for folder in folders:
    for file in os.listdir(folder):
        if not file.endswith(".txt"):
            continue

        path = os.path.join(folder, file)

        new_lines = []

        with open(path, "r") as f:
            for line in f.readlines():
                parts = line.strip().split()
                cls = int(parts[0])

                if cls in valid_classes:
                    new_cls = valid_classes[cls]
                    parts[0] = str(new_cls)
                    new_lines.append(" ".join(parts))

        # If no helmet/gloves in the image → delete label file
        if len(new_lines) == 0:
            os.remove(path)
        else:
            with open(path, "w") as f:
                f.write("\n".join(new_lines))
