import zipfile
import xml.etree.ElementTree as ET
import os

doc_path = r"E:\1work\txt-xiexi\HUA018POET\003\宋词三百首.docx"

# Open docx as zip
with zipfile.ZipFile(doc_path, 'r') as z:
    # Read document.xml
    with z.open('word/document.xml') as f:
        tree = ET.parse(f)
        root = tree.getroot()

    # Define namespaces
    ns = {
        'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
        'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
        'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
        'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
    }

    # Find all paragraphs
    paragraphs = root.findall('.//w:p', ns)
    
    image_count = 0
    for para in paragraphs:
        # Check for drawings (images)
        drawings = para.findall('.//wp:inline', ns) + para.findall('.//wp:anchor', ns)
        if drawings:
            for drawing in drawings:
                image_count += 1
                # Get text from the paragraph
                texts = para.findall('.//w:t', ns)
                para_text = ''.join([t.text for t in texts if t.text])
                print(f"Image {image_count}: '{para_text}'")

    print(f"\nTotal images found: {image_count}")
