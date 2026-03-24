import json

def clean_json(source, target):
    try:
        with open(source, 'r', encoding='utf-8') as f:
            data = json.load(f)
        with open(target, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Successfully cleaned {source} and wrote to {target}")
    except Exception as e:
        print(f"Error cleaning {source}: {e}")

clean_json('public/assets/i18n/en.json', 'public/assets/i18n/en.json.clean')
import os
os.replace('public/assets/i18n/en.json.clean', 'public/assets/i18n/en.json')
