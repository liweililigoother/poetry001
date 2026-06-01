import os
import json
import re
import csv

def get_sorted_files(directory, pattern):
    files = os.listdir(directory)
    # 提取文件名开头的数字进行排序
    def extract_number(filename):
        match = re.match(r'(\d+)', filename)
        return int(match.group(1)) if match else 9999
    
    sorted_files = sorted([f for f in files if f.endswith('.json') and re.match(pattern, f)], key=extract_number)
    return sorted_files

def load_csv_heat(filepath, name_col=1, count_col=2):
    """从 CSV 文件加载热度数据，返回 {名称: 热度} 字典"""
    heat_map = {}
    if not os.path.exists(filepath):
        print(f"警告：找不到文件 {filepath}")
        return heat_map
    
    with open(filepath, 'r', encoding='utf-8-sig') as f:
        reader = csv.reader(f)
        next(reader)  # 跳过表头
        for row in reader:
            if len(row) > count_col:
                name = row[name_col].strip()
                count = int(row[count_col].strip())
                heat_map[name] = count
    return heat_map

def process_data():
    base_dir = r'e:\1work\txt-xiexi\HUA018POET\003'
    author_dir = os.path.join(base_dir, '001ci')
    rhythmic_dir = os.path.join(base_dir, '002ci')
    
    # 加载热度数据
    author_heat = load_csv_heat(os.path.join(base_dir, 'ci_author_topK.csv'))
    rhythmic_heat = load_csv_heat(os.path.join(base_dir, 'ci_rhythmic_topK.csv'))
    print(f"加载作者热度数据: {len(author_heat)} 个")
    print(f"加载词牌热度数据: {len(rhythmic_heat)} 个")
    
    author_files = get_sorted_files(author_dir, r'\d+_')
    rhythmic_files = get_sorted_files(rhythmic_dir, r'\d+-')
    
    authors = []
    author_map = {} # 姓名 -> 索引
    for i, f in enumerate(author_files):
        name = f.split('_', 1)[1].replace('.json', '')
        authors.append(name)
        author_map[name] = i
        
    rhythmics = []
    rhythmic_map = {} # 词牌 -> 索引
    for i, f in enumerate(rhythmic_files):
        name = f.split('-', 1)[1].replace('.json', '')
        rhythmics.append(name)
        rhythmic_map[name] = i
        
    all_poems = []
    
    def clean_name(name, valid_map):
        if name in valid_map:
            return name
        # 处理首字重复: 水调歌头 -> 水水调歌头
        if len(name) > 2 and name[0] == name[1] and name[1:] in valid_map:
            return name[1:]
        # 处理尾部重复或中间重复 (针对统计中出现的 姜夔夔, 葛立方方 等)
        # 这种模式比较多样，我们尝试去掉任何一个重复的字符
        for i in range(len(name) - 1):
            if name[i] == name[i+1]:
                test_name = name[:i] + name[i+1:]
                if test_name in valid_map:
                    return test_name
        return name

    # 从作者目录读取所有词，因为 001ci 包含了完整的词数据
    for f in author_files:
        path = os.path.join(author_dir, f)
        with open(path, 'r', encoding='utf-8') as jf:
            poems = json.load(jf)
            for p in poems:
                # 清洗名字
                p['author'] = clean_name(p.get('author', ''), author_map)
                p['rhythmic'] = clean_name(p.get('rhythmic', ''), rhythmic_map)
                
                # 补充排序信息
                p['author_index'] = author_map.get(p['author'], 999)
                p['rhythmic_index'] = rhythmic_map.get(p['rhythmic'], 999)
                
                # 添加热度数据
                p['author_heat'] = author_heat.get(p['author'], 0)
                p['rhythmic_heat'] = rhythmic_heat.get(p['rhythmic'], 0)
                
                all_poems.append(p)
                
    # 结果数据
    result = {
        "authors": authors,
        "rhythmics": rhythmics,
        "author_heat": author_heat,
        "rhythmic_heat": rhythmic_heat,
        "poems": all_poems
    }
    
    output_path = os.path.join(base_dir, 'poetry_db.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    # 同时生成分块文件以兼容前端
    chunk_size = len(all_poems) // 5
    for i in range(5):
        start = i * chunk_size
        end = start + chunk_size if i < 4 else len(all_poems)
        chunk_poems = all_poems[start:end]
        chunk_data = {
            "authors": authors,
            "rhythmics": rhythmics,
            "author_heat": author_heat,
            "rhythmic_heat": rhythmic_heat,
            "poems": chunk_poems
        }
        chunk_path = os.path.join(base_dir, f'poetry_db_{i}.json')
        with open(chunk_path, 'w', encoding='utf-8') as f:
            json.dump(chunk_data, f, ensure_ascii=False, indent=2)
        print(f"已保存分块文件: {chunk_path} ({len(chunk_poems)} 首词)")
    
    print(f"处理完成，共加载 {len(all_poems)} 首词。")
    # 打印一些统计
    unknown_r = len([p for p in all_poems if p['rhythmic_index'] == 999])
    print(f"未匹配词牌数的词: {unknown_r}")
    print(f"数据已保存至: {output_path}")

if __name__ == "__main__":
    process_data()
