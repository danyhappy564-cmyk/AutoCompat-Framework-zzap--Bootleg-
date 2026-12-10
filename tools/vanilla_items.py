"""data/vanillaItems.json을 서버 자료로 다시 만든다.

    python vanilla_items.py <SPT_Data/database/templates/items.json>          # 차이만 보기
    python vanilla_items.py <SPT_Data/database/templates/items.json> --write  # 새로 쓰기
"""
import json
import os
import sys

BASES = {'WEAPON': '5422acb9af1c889c16000029', 'MOD': '5448fe124bdc2da5018b4567', 'AMMO': '5485a8684bdc2da71d8b4567'}
TARGET = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'vanillaItems.json')


def is_of(items, item, base):
    while item in items:
        if item == base:
            return True
        item = items[item].get('_parent')
    return False


items = json.load(open(sys.argv[1], encoding='utf-8-sig'))
old = json.load(open(TARGET, encoding='utf-8-sig'))
new = {key: sorted(i for i, t in items.items() if t['_type'] == 'Item' and is_of(items, i, base)) for key, base in BASES.items()}
for key in BASES:
    print(f'{key}: {len(old[key])} -> {len(new[key])} (new {len(set(new[key]) - set(old[key]))}, gone {len(set(old[key]) - set(new[key]))})')
if '--write' in sys.argv:
    json.dump(new, open(TARGET, 'w', encoding='utf-8', newline='\n'), indent=2)
    print('written')
