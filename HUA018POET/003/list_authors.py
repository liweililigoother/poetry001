import docx
import os

doc_path = r"E:\1work\txt-xiexi\HUA018POET\003\宋词三百首.docx"
doc = docx.Document(doc_path)

# Matched images from previous step
matched_docx_images = [
    'image10.png', 'image1005.png', 'image1033.png', 'image1037.png', 'image1045.png',
    'image1050.png', 'image1060.png', 'image1080.png', 'image1097.png', 'image11.png',
    'image1108.png', 'image1120.png', 'image1145.png', 'image1165.png', 'image1177.png',
    'image1189.png', 'image12.png', 'image1204.png', 'image1208.png', 'image1216.png',
    'image1228.png', 'image1248.png', 'image126.png', 'image1277.png', 'image1285.png',
    'image1297.png', 'image13.png', 'image130.png', 'image1347.png', 'image1365.png',
    'image138.png', 'image1380.png', 'image1388.png', 'image14.png', 'image1414.png',
    'image1423.png', 'image1436.png', 'image1440.png', 'image1450.png', 'image1468.png',
    'image1478.png', 'image15.png', 'image1502.png', 'image1506.png', 'image1515.png',
    'image152.png', 'image1535.png', 'image1552.png', 'image1556.png', 'image1561.png',
    'image1562.png', 'image1563.png', 'image1565.png', 'image1566.png', 'image1567.png',
    'image1568.png', 'image1569.png', 'image1570.png', 'image1571.png', 'image1572.png',
    'image1573.png', 'image1574.png', 'image1576.png', 'image1578.png', 'image1579.png',
    'image1580.png', 'image1581.png', 'image1582.png', 'image1583.png', 'image1584.png',
    'image1585.png', 'image1586.png', 'image1589.png', 'image1590.png', 'image1592.png',
    'image1593.png', 'image1594.png', 'image1596.png', 'image1597.png', 'image1598.png',
    'image1599.png', 'image16.png', 'image1600.png', 'image1602.png', 'image1603.png',
    'image1604.png', 'image1605.png', 'image1606.png', 'image1607.png', 'image1608.png',
    'image1609.png', 'image1611.png', 'image1612.png', 'image1616.png', 'image1617.png',
    'image1619.png', 'image1620.png', 'image1621.png', 'image1624.png', 'image1625.png',
    'image1626.png', 'image1627.png', 'image17.png', 'image185.png', 'image19.png',
    'image193.png', 'image2.png', 'image201.png', 'image209.png', 'image22.png',
    'image226.png', 'image23.png', 'image24.png', 'image242.png', 'image25.png',
    'image26.png', 'image265.png', 'image27.png', 'image28.png', 'image288.png',
    'image29.png', 'image3.jpeg', 'image307.png', 'image31.png', 'image317.png',
    'image32.png', 'image33.png', 'image34.png', 'image342.png', 'image35.png',
    'image36.png', 'image37.png', 'image38.png', 'image380.png', 'image384.png',
    'image39.png', 'image4.png', 'image40.png', 'image408.png', 'image41.png',
    'image413.png', 'image417.png', 'image42.png', 'image435.png', 'image44.png',
    'image45.png', 'image46.png', 'image47.png', 'image49.png', 'image497.png',
    'image5.png', 'image50.png', 'image506.png', 'image51.png', 'image514.png',
    'image52.png', 'image53.png', 'image532.png', 'image54.png', 'image55.png',
    'image56.png', 'image57.png', 'image572.png', 'image586.png', 'image594.png',
    'image6.png', 'image612.png', 'image628.png', 'image669.png', 'image677.png',
    'image689.png', 'image7.png', 'image701.png', 'image730.png', 'image756.png',
    'image773.png', 'image8.png', 'image804.png', 'image816.png', 'image830.png',
    'image841.png', 'image851.png', 'image855.png', 'image87.png', 'image878.png',
    'image889.png', 'image9.png', 'image909.png', 'image917.png', 'image930.png',
    'image943.png', 'image956.png', 'image971.png', 'image985.png'
]

# We need to map image filename to rId
# This requires parsing the document.xml relationships
# But python-docx doesn't expose this easily.
# Let's try to iterate through all inline shapes and print their rId and surrounding text.
# This is complex.

# Alternative: Use the fact that the images are likely in order.
# Let's just print the text of all paragraphs that contain images, and hope we can match them manually.
# But we already tried that and it was garbled.

# Let's try to use the 001ci folder to get author names.
# The 001ci folder has files like 1_辛弃疾.json, 2_苏轼.json, etc.
# Maybe the images correspond to these authors in order.
# Let's list the authors from 001ci.

authors_dir = r"E:\1work\txt-xiexi\HUA018POET\003\001ci"
authors = []
for f in sorted(os.listdir(authors_dir)):
    if f.endswith('.json'):
        # Extract author name from filename, e.g., "1_辛弃疾.json" -> "辛弃疾"
        name = f.split('_')[1].replace('.json', '')
        authors.append(name)

print(f"Found {len(authors)} authors in 001ci.")
for i, author in enumerate(authors[:20]):
    print(f"{i+1}: {author}")
