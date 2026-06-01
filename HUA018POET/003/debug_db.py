import json
import os

db_path = r'e:\1work\txt-xiexi\HUA018POET\003\poetry_db.json'
with open(db_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

search_key = "水调歌头"
count = 0
examples = []

for p in data['poems']:
    if p.get('rhythmic') == search_key:
        count += 1
        if len(examples) < 3:
            examples.append(p)

print(f"搜索词牌: {search_key}")
print(f"找到数量: {count}")
if examples:
    print("样例数据:")
    print(json.dumps(examples[0], ensure_ascii=False, indent=2))
else:
    print("未找到匹配项。")

# 检查分类列表
if search_key in data['rhythmics']:
    print(f"'{search_key}' 在 rhythmics 列表中，索引为: {data['rhythmics'].index(search_key)}")
else:
    print(f"'{search_key}' 不在 rhythmics 列表中。")
