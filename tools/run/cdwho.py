#!/usr/bin/env python3
"""cdwho.py: which part of the game stops the level's music after the guide's first words? Calls of its stop and play routines (USA disc:
0x80065748, 0x80065688) and every write of the track number and of the player's state, from the first walk on."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
to_angkor()
for t in ('0x80065748', '0x80065688', '0x800657F0'): print(call('fntrace_arm', target=t))
call('wtrace_disarm_all'); call('wtrace_reset')
for lo, hi in (('0x000AA730', '0x000AA732'), ('0x000AA760', '0x000AA768'), ('0x000A7E74', '0x000A7E80')): call('wtrace_add', lo=lo, hi=hi)
print('start', frame()); press('UP', hold=120, after=0); frames(1800)
for e in call('fntrace_dump', count=200).get('entries', []): print('CALL', json.dumps(e, separators=(',', ':')))
h = call('wtrace_dump', count=4000, newest=1); es = list(reversed(h.get('entries', []))); print('writes', h.get('total'), len(es))
for e in es:
    if e['new'] != e['old']: print('W', e.get('frame'), e['addr'][-5:], e['old'][-4:], '->', e['new'][-4:], 'pc', e['pc'], 'ra', e['ra'], 'sp', e['sp'])
for a, n in ((0x800AA730, 4), (0x800AA760, 8), (0x800A7E74, 12), (0x800A8DB8, 1)): print('now', hex(a), ram(a, n).hex())

r = 0x801CA350
open(f'{W}/logs/ov.bin', 'wb').write(b''.join(ram(r - 0x1000 + i * 1024, 1024) for i in range(8)))
print('ROUTE OK')
