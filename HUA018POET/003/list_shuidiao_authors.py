import json
import os
import sys
sys.stdout.reconfigure(encoding='utf-8')

author_dir = r'e:\1work\txt-xiexi\HUA018POET\003\001ci'
author_files = [f for f in os.listdir(author_dir) if f.endswith('.json')]

shuidiao_authors = set()
for f in author_files:
    path = os.path.join(author_dir, f)
    try:
        with open(path, 'r', encoding='utf-8') as jf:
            poems = json.load(jf)
            for p in poems:
                if "调歌头" in p.get('rhythmic', ''):
                    shuidiao_authors.add(p.get('author', '未知'))
    except:
        pass

print(f"写过水调歌头的作者列表 ({len(shuidiao_authors)}人):")
print(sorted(list(shuidiao_authors)))
