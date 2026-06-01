import docx
import os

doc_path = r"E:\1work\txt-xiexi\HUA018POET\003\宋词三百首.docx"
doc = docx.Document(doc_path)

# We want to find images and their associated author names.
# Let's iterate through all paragraphs and inline shapes.
# We'll collect a list of (image_index, text_context).

image_count = 0
results = []

for para in doc.paragraphs:
    # Check for inline shapes (images)
    if para.inline_shapes:
        for shape in para.inline_shapes:
            image_count += 1
            # Get text from the paragraph containing the image
            # Usually the author name is nearby.
            # Let's capture the paragraph text.
            text = para.text.strip()
            results.append({
                'index': image_count,
                'text': text
            })
            print(f"Image {image_count}: '{text}'")

print(f"\nTotal images found: {image_count}")
