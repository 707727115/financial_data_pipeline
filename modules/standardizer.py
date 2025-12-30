# modules/standardizer.py
import json
import os

def standardize_text(text, dict_path):
    if os.path.exists(dict_path):
        with open(dict_path, 'r', encoding='utf-8') as f:
            finance_dict = json.load(f)
    else:
        finance_dict = {}

    updated = False
    words = text.split()

    result = []
    for w in words:
        if w not in finance_dict:
            finance_dict[w] = w   # 教学版：默认映射自己
            updated = True
        result.append(finance_dict[w])

    if updated:
        os.makedirs(os.path.dirname(dict_path), exist_ok=True)
        with open(dict_path, 'w', encoding='utf-8') as f:
            json.dump(finance_dict, f, ensure_ascii=False, indent=2)

    return " ".join(result)
