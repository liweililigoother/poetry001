import os
import json
import re
from collections import defaultdict

base_dir = r'E:\1work\txt-xiexi\HUA018POET\003'
author_dir = os.path.join(base_dir, '001ci')
rhythmic_dir = os.path.join(base_dir, '002ci')

def fix_duplicate_chars(name):
    """修复重叠字"""
    if len(name) < 2:
        return name
    
    # 首字重复: AA... -> A...
    if name[0] == name[1]:
        return name[1:]
    
    # 尾字重复: ...BB -> ...B
    if name[-1] == name[-2]:
        return name[:-1]
    
    # 中间任意位置重复: ...CC... -> ...C...
    for i in range(len(name) - 1):
        if name[i] == name[i+1]:
            return name[:i] + name[i+1:]
    
    return name

# 收集所有文件内容
author_files_content = {}
for f in os.listdir(author_dir):
    if not f.endswith('.json') or '_' not in f:
        continue
    
    filepath = os.path.join(author_dir, f)
    try:
        with open(filepath, 'r', encoding='utf-8') as jf:
            author_files_content[f] = json.load(jf)
    except Exception as e:
        print(f'Error reading {f}: {e}')

# 修复诗词数据中的作者名和词牌名
for filename, poems in author_files_content.items():
    for p in poems:
        if 'author' in p:
            p['author'] = fix_duplicate_chars(p['author'])
        if 'rhythmic' in p:
            p['rhythmic'] = fix_duplicate_chars(p['rhythmic'])

# 按修复后的作者名分组
grouped_authors = defaultdict(list)
for filename, poems in author_files_content.items():
    # 从文件名提取作者名
    orig_name = filename.split('_', 1)[1].replace('.json', '')
    fixed_name = fix_duplicate_chars(orig_name)
    grouped_authors[fixed_name].extend(poems)

# 删除所有旧文件
for f in os.listdir(author_dir):
    if f.endswith('.json') and '_' in f:
        os.remove(os.path.join(author_dir, f))

# 保存修复后的文件
for i, (author_name, poems) in enumerate(sorted(grouped_authors.items())):
    filename = f'{i}_{author_name}.json'
    filepath = os.path.join(author_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as jf:
        json.dump(poems, jf, ensure_ascii=False, indent=2)

print(f'修复完成，共生成 {len(grouped_authors)} 个作者文件')

# 同样处理词牌名
rhythmic_files_content = {}
for f in os.listdir(rhythmic_dir):
    if not f.endswith('.json') or '-' not in f:
        continue
    
    filepath = os.path.join(rhythmic_dir, f)
    try:
        with open(filepath, 'r', encoding='utf-8') as jf:
            rhythmic_files_content[f] = json.load(jf)
    except Exception as e:
        print(f'Error reading {f}: {e}')

# 修复词牌名
for filename, poems in rhythmic_files_content.items():
    for p in poems:
        if 'rhythmic' in p:
            p['rhythmic'] = fix_duplicate_chars(p['rhythmic'])

# 按修复后的词牌名分组
grouped_rhythmics = defaultdict(list)
for filename, poems in rhythmic_files_content.items():
    orig_name = filename.split('-', 1)[1].replace('.json', '')
    fixed_name = fix_duplicate_chars(orig_name)
    grouped_rhythmics[fixed_name].extend(poems)

# 删除所有旧词牌文件
for f in os.listdir(rhythmic_dir):
    if f.endswith('.json') and '-' in f:
        os.remove(os.path.join(rhythmic_dir, f))

# 保存修复后的词牌文件
for i, (rhythmic_name, poems) in enumerate(sorted(grouped_rhythmics.items())):
    filename = f'{i}-{rhythmic_name}.json'
    filepath = os.path.join(rhythmic_dir, filename)
    with open(filepath, 'w', encoding='utf-8') as jf:
        json.dump(poems, jf, ensure_ascii=False, indent=2)

print(f'修复完成，共生成 {len(grouped_rhythmics)} 个词牌文件')
