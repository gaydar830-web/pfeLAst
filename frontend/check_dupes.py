import json
from collections import Counter

def check_json(filename):
    print(f"\nChecking {filename}...")
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
            # Find all keys using regex to detect duplicates before parser merges them
            import re
            keys = re.findall(r'"([^"]+)"\s*:', content)
            dupes = [k for k, count in Counter(keys).items() if count > 1]
            if dupes:
                print(f"DUPLICATE KEYS FOUND: {dupes}")
            else:
                print("No duplicate keys found by regex.")
            
            # Now try parsing
            d = json.loads(content)
            print("Successfully parsed as JSON.")
            return d
    except Exception as e:
        print(f"ERROR: {e}")
        return None

en = check_json('public/assets/i18n/en.json')
fr = check_json('public/assets/i18n/fr.json')

if en:
    print(f"EN HOME HERO TITLE: {en.get('HOME', {}).get('HERO', {}).get('TITLE')}")
if fr:
    print(f"FR HOME HERO TITLE: {fr.get('HOME', {}).get('HERO', {}).get('TITLE')}")
