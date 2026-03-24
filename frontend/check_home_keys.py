import json
import re

with open('src/app/home/home.component.html', 'r', encoding='utf-8') as f:
    html = f.read()

keys = re.findall(r"\{\{\s*'([^']+)'\s*\|\s*translate", html)
# also look for [translate]="'KEY'" or [placeholder]="'KEY' | translate"
keys += re.findall(r"\[placeholder\]=\"'([^']+)'\s*\|\s*translate\"", html)

try:
    with open('src/assets/i18n/en.json', 'r', encoding='utf-8') as f:
        en_json = json.load(f)
except Exception as e:
    print(f"Failed to load en.json: {e}")
    exit(1)

missing = []

for k in set(keys):
    parts = k.split('.')
    curr = en_json
    exists = True
    for p in parts:
        if isinstance(curr, dict) and p in curr:
            curr = curr[p]
        else:
            exists = False
            break
    if not exists:
        missing.append(k)

print("MISSING KEYS in HOME:")
for m in sorted(missing):
    print(m)
