import hashlib
import os
from pathlib import Path

def get_image_hash(filepath):
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

# Paths
other_images_dir = r"E:\1work\txt-xiexi\HUA018POET\003\other_images"
docx_images_dir = r"C:\Users\lins\AppData\Local\Temp\docx_images\word\media"

# Load hashes for other_images
other_hashes = {}
for f in Path(other_images_dir).glob('*.png'):
    h = get_image_hash(f)
    other_hashes[h] = f.name

# Load hashes for docx_images
docx_hashes = {}
for f in Path(docx_images_dir).glob('*'):
    if f.is_file():
        h = get_image_hash(f)
        docx_hashes[h] = f.name

# Find matches
matches = []
for h, other_name in other_hashes.items():
    if h in docx_hashes:
        matches.append((other_name, docx_hashes[h]))

print(f"Found {len(matches)} matches.")
for other, docx in sorted(matches, key=lambda x: int(x[0].split('_')[1].split('.')[0])):
    print(f"{other} -> {docx}")
