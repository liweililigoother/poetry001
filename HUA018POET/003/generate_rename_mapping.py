import os
import json

# Paths
other_images_dir = r"E:\1work\txt-xiexi\HUA018POET\003\other_images"
authors_dir = r"E:\1work\txt-xiexi\HUA018POET\003\001ci"

# Get sorted list of other_images
other_images = sorted([f for f in os.listdir(other_images_dir) if f.endswith('.png')])

# Get sorted list of authors from 001ci
authors = []
for f in sorted(os.listdir(authors_dir)):
    if f.endswith('.json'):
        # Extract author name from filename
        # Filename format: "Number_AuthorName.json"
        parts = f.split('_')
        if len(parts) >= 2:
            author_name = '_'.join(parts[1:]).replace('.json', '')
            authors.append(author_name)

print(f"Found {len(other_images)} images and {len(authors)} authors.")
print("\nSuggested mapping (first 20):")
for i, img in enumerate(other_images[:20]):
    if i < len(authors):
        author = authors[i]
        print(f"{img} -> {author}.png")
    else:
        print(f"{img} -> (No author)")

# Save full mapping to a file for review
mapping_file = r"E:\1work\txt-xiexi\HUA018POET\003\rename_mapping.txt"
with open(mapping_file, 'w', encoding='utf-8') as f:
    for i, img in enumerate(other_images):
        if i < len(authors):
            author = authors[i]
            f.write(f"{img} -> {author}.png\n")
        else:
            f.write(f"{img} -> (No author)\n")

print(f"\nFull mapping saved to {mapping_file}")
