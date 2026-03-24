import json

def flatten(d, parent_key='', sep='.'):
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten(v, new_key, sep=sep).items())
        else:
            items.append((new_key, v))
    return dict(items)

def check_json(filename):
    print(f"\nScanning {filename}...")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        flat = flatten(data)
        
        home_keys = [k for k in flat.keys() if k.startswith('HOME.')]
        print(f"HOME KEYS ({len(home_keys)} found):")
        for k in sorted(home_keys):
            print(f"- {k}: {flat[k]}")
            
    except Exception as e:
        print(f"ERROR: {e}")

check_json('public/assets/i18n/en.json')
