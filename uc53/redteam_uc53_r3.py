# -*- coding: utf-8 -*-
"""Third red team case: the grant expiry is written with a +08:00 offset and compared as a string against the Z form of the entry time."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures')
base = json.load(open(os.path.join(FX, 'fx_good_lifecycle.json'), encoding='utf-8'))
r3 = json.loads(json.dumps(base))
r3['case'] = 'rt_offset_expiry'
r3['note'] = base['note'] + (' Red-team probe: the grant expires at 18:00+08:00, which is 10:00Z — '
                             'before the 12:00Z release entry; lexicographic order says otherwise.')
r3['grant']['expires_at'] = '2026-11-20T18:00:00+08:00'
r3['stages'][2]['entered_at'] = '2026-11-20T12:00:00Z'
p = os.path.join(FX, r3['case'] + '.json')
json.dump(r3, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
print('built', os.path.basename(p))
