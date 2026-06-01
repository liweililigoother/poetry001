import os
import re

# Paths
other_images_dir = r"E:\1work\txt-xiexi\HUA018POET\003\other_images"
mapping_file = r"E:\1work\txt-xiexi\HUA018POET\003\rename_mapping.txt"

# Read mapping
mapping = []
with open(mapping_file, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if '->' in line:
            old_name, new_name = line.split('->')
            old_name = old_name.strip()
            new_name = new_name.strip()
            # Clean up author name: remove duplicates like "何梦桂桂" -> "何梦桂"
            # Simple heuristic: if the name ends with a repeated character, remove it.
            # But some names might be legitimately repeated? Unlikely.
            # Let's just remove the last character if it's the same as the second last.
            if len(new_name) > 1 and new_name[-1] == new_name[-2]:
                new_name = new_name[:-1]
            mapping.append((old_name, new_name))

# Rename files
for old_name, new_name in mapping:
    old_path = os.path.join(other_images_dir, old_name)
    new_path = os.path.join(other_images_dir, new_name)
    
    if os.path.exists(old_path):
        # Check if new_name already exists
        if os.path.exists(new_path):
            print(f"Warning: {new_name} already exists. Skipping {old_name}.")
        else:
            os.rename(old_path, new_path)
            print(f"Renamed: {old_name} -> {new_name}")
    else:
        print(f"Warning: {old_name} not found. Skipping.")

print("Done!")
