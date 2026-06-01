import os
import json
import re

base_dir = r'E:\1work\txt-xiexi\HUA018POET\003'
author_dir = os.path.join(base_dir, '001ci')
rhythmic_dir = os.path.join(base_dir, '002ci')

def fix_duplicate_chars(name):
    """修复重叠字：首字重复、尾字重复、中间重复"""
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

# 收集所有有效的作者名和词牌名（用于验证修复后的名字是否存在）
valid_authors = set()
valid_rhythmics = set()

for f in os.listdir(author_dir):
    if f.endswith('.json') and '_' in f:
        name = f.split('_', 1)[1].replace('.json', '')
        valid_authors.add(name)

for f in os.listdir(rhythmic_dir):
    if f.endswith('.json') and '-' in f:
        name = f.split('-', 1)[1].replace('.json', '')
        valid_rhythmics.add(name)

# 统计修复情况
fixed_authors = {}
fixed_rhythmics = {}

# 遍历所有作者文件，修复作者名
for f in os.listdir(author_dir):
    if not f.endswith('.json') or '_' not in f:
        continue
    
    filepath = os.path.join(author_dir, f)
    try:
        with open(filepath, 'r', encoding='utf-8') as jf:
            poems = json.load(jf)
        
        for p in poems:
            if 'author' in p:
                orig = p['author']
                fixed = fix_duplicate_chars(orig)
                if orig != fixed:
                    fixed_authors[orig] = fixed
                    p['author'] = fixed
            
            if 'rhythmic' in p:
                orig = p['rhythmic']
                fixed = fix_duplicate_chars(orig)
                if orig != fixed:
                    fixed_rhythmics[orig] = fixed
                    p['rhythmic'] = fixed
        
        # 保存修复后的文件
        with open(filepath, 'w', encoding='utf-8') as jf:
            json.dump(poems, jf, ensure_ascii=False, indent=2)
            
    except Exception as e:
        print(f'Error processing {f}: {e}')

# 重命名作者文件
for f in os.listdir(author_dir):
    if not f.endswith('.json') or '_' not in f:
        continue
    
    name = f.split('_', 1)[1].replace('.json', '')
    fixed_name = fix_duplicate_chars(name)
    
    if name != fixed_name:
        prefix = f.split('_')[0]
        new_filename = f'{prefix}_{fixed_name}.json'
        old_path = os.path.join(author_dir, f)
        new_path = os.path.join(author_dir, new_filename)
        
        # 如果目标文件已存在，需要合并内容
        if os.path.exists(new_path):
            try:
                with open(old_path, 'r', encoding='utf-8') as jf:
                    old_poems = json.load(jf)
                with open(new_path, 'r', encoding='utf-8') as jf:
                    new_poems = json.load(jf)
                merged = new_poems + old_poems
                with open(new_path, 'w', encoding='utf-8') as jf:
                    json.dump(merged, jf, ensure_ascii=False, indent=2)
                os.remove(old_path)
            except Exception as e:
                print(f'Error merging {f}: {e}')
        else:
            os.rename(old_path, new_path)

# 重命名词牌文件
for f in os.listdir(rhythmic_dir):
    if not f.endswith('.json') or '-' not in f:
        continue
    
    name = f.split('-', 1)[1].replace('.json', '')
    fixed_name = fix_duplicate_chars(name)
    
    if name != fixed_name:
        prefix = f.split('-')[0]
        new_filename = f'{prefix}-{fixed_name}.json'
        old_path = os.path.join(rhythmic_dir, f)
        new_path = os.path.join(rhythmic_dir, new_filename)
        
        if os.path.exists(new_path):
            try:
                with open(old_path, 'r', encoding='utf-8') as jf:
                    old_poems = json.load(jf)
                with open(new_path, 'r', encoding='utf-8') as jf:
                    new_poems = json.load(jf)
                merged = new_poems + old_poems
                with open(new_path, 'w', encoding='utf-8') as jf:
                    json.dump(merged, jf, ensure_ascii=False, indent=2)
                os.remove(old_path)
            except Exception as e:
                print(f'Error merging {f}: {e}')
        else:
            os.rename(old_path, new_path)

# 输出修复统计
print(f'修复作者名: {len(fixed_authors)} 个')
for orig, fixed in sorted(fixed_authors.items())[:30]:
    print(f'  {orig} -> {fixed}')
if len(fixed_authors) > 30:
    print(f'  ... 还有 {len(fixed_authors) - 30} 个')

print(f'\n修复词牌名: {len(fixed_rhythmics)} 个')
for orig, fixed in sorted(fixed_rhythmics.items())[:30]:
    print(f'  {orig} -> {fixed}')
if len(fixed_rhythmics) > 30:
    print(f'  ... 还有 {len(fixed_rhythmics) - 30} 个')
