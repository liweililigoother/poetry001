import json
import os
import re

author_dir = r'e:\1work\txt-xiexi\HUA018POET\003\001ci'
author_files = [f for f in os.listdir(author_dir) if f.endswith('.json')]

results = []

for f in author_files:
    path = os.path.join(author_dir, f)
    try:
        with open(path, 'r', encoding='utf-8') as jf:
            poems = json.load(jf)
            for p in poems:
                r = p.get('rhythmic', '')
                # 寻找包含 "调歌头" 的任何字符串
                if "调歌头" in r:
                    results.append({
                        'file': f,
                        'author': p.get('author'),
                        'rhythmic': r
                    })
    except Exception as e:
        pass

print(f"总共找到 {len(results)} 首包含 '调歌头' 的词")
# 统计不同的存储形式
variants = {}
for item in results:
    v = item['rhythmic']
    variants[v] = variants.get(v, 0) + 1

print("词牌名变体统计:")
for v, count in variants.items():
    print(f"  {v}: {count}")

# 特别看看辛弃疾
xin_results = [item for item in results if "辛弃疾" in item['author']]
print(f"辛弃疾的 '调歌头' 数量: {len(xin_results)}")
if xin_results:
    print(f"辛弃疾的词牌形式: {xin_results[0]['rhythmic']}")
