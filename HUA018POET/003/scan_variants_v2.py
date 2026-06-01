import json
import os
import sys

# 设置输出编码为 utf-8
sys.stdout.reconfigure(encoding='utf-8')

author_dir = r'e:\1work\txt-xiexi\HUA018POET\003\001ci'
author_files = [f for f in os.listdir(author_dir) if f.endswith('.json')]

results = []
all_authors = set()

for f in author_files:
    path = os.path.join(author_dir, f)
    try:
        with open(path, 'r', encoding='utf-8') as jf:
            poems = json.load(jf)
            for p in poems:
                r = p.get('rhythmic', '')
                a = p.get('author', '')
                all_authors.add(a)
                if "调歌头" in r:
                    results.append({'author': a, 'rhythmic': r})
    except:
        pass

print(f"总数: {len(results)}")
variants = {}
for item in results:
    v = item['rhythmic']
    variants[v] = variants.get(v, 0) + 1

for v, count in variants.items():
    print(f"词牌变体: {v} -> {count}")

# 检查作者名是否有重复字
author_variants = [a for a in all_authors if len(a) > 2 and a[0] == a[1]]
if author_variants:
    print(f"可能的作者名错误: {author_variants[:10]}")

# 搜索辛弃疾
xin_names = [a for a in all_authors if "辛弃疾" in a]
print(f"找到的辛弃疾称呼: {xin_names}")
