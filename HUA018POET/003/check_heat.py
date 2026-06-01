import json

for i in range(5):
    with open(f'poetry_db_{i}.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(f'poetry_db_{i}.json:')
    print(f'  author_heat: {len(data.get("author_heat", {}))}')
    print(f'  rhythmic_heat: {len(data.get("rhythmic_heat", {}))}')
    if data.get('poems'):
        p = data['poems'][0]
        print(f'  First poem rhythmic_heat: {p.get("rhythmic_heat")}')
