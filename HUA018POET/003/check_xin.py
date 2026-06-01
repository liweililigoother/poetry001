import json
import os

path = r'e:\1work\txt-xiexi\HUA018POET\003\001ci\1_辛弃疾.json'
with open(path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# 打印前 20 个不重复的词牌名
rhythmics = set([p['rhythmic'] for p in data])
print(f"辛弃疾的词牌名列表 (前20个): {list(rhythmics)[:20]}")

# 搜索包含 "调歌头" 的词牌
matches = [r for r in rhythmics if "调歌头" in r]
print(f"匹配 '调歌头' 的词牌: {matches}")
