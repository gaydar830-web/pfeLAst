import json
import sys

try:
    with open('src/assets/i18n/en.json', 'r', encoding='utf-8') as f:
        d = json.load(f)
except Exception as e:
    print(f"Error loading JSON: {e}")
    sys.exit(1)

keys = [
    'ITINERARY.REDESIGN.SUBTITLE',
    'EVENTS.LIST.HERO_SUBTITLE',
    'AUTH.LOGIN.SUBTITLE',
    'AUTH.LOGIN_SUBTITLE',
    'AUTH.REGISTER_SUBTITLE',
    'ADMIN.REVIEWS.SUBTITLE'
]

missing = []
for k in keys:
    p = d
    for part in k.split('.'):
        if isinstance(p, dict) and part in p:
            p = p[part]
        else:
            missing.append(k)
            break

print('MISSING KEYS:')
for m in missing:
    print(f"- {m}")
