#!/usr/bin/env python3
"""update.py before|after|card: a game across an update (tools/run/update.sh). Connects to the running game.
  before: Load Game from the memory card, save a state in slot 1, walk; keeps the RAM at both places in logs/upd-*.bin.
  after:  load the state of slot 1: Lara must stand where she stood when it was saved.
  card:   Load Game from the memory card: the level must be Angkor Wat.
  hdsave: HD textures on: Load Game from the card, save a state in slot 2.
  hdload: in a new run, load slot 2: the HD pictures must be drawn at once (0.2.0 showed the disc's textures there).
The logs/ dumps are game data: never committed."""
import json, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *

def dump(name):
    d = b''.join(ram(0x80000000 + a, 0x4000) for a in range(0, 0x200000, 0x4000)); open(f'{W}/logs/upd-{name}.bin', 'wb').write(d); return d
def card():
    call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); shot('title')
    press('DOWN', hold=8, after=90); press('CROSS', hold=8, after=300)
    for i in range(2, 5): press('CROSS', hold=8, after=420)
    frames(1200); shot('card-loaded'); say('level', u8(0x800A8D04))
    if u8(0x800A8D04) != 1: fail('the card did not load Angkor Wat')
    say('dithering', {k: v for k, v in call('dithering').items() if k != 'id'})
def state(op, slot=1):
    r = call('savestate', op=op, slot=slot)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    frames(300); say('state', op, call('savestate_status'))

mode = sys.argv[1]
if mode == 'card': card()
elif mode == 'before':
    card(); frames(600); state('save'); dump('saved'); shot('state-saved')
    press('UP', hold=120, after=900); dump('walked'); shot('walked-away')
elif mode == 'hdsave': card(); frames(600); state('save', 2); shot('hd-state-saved')
elif mode == 'hdload':
    def hd():
        h = call('hd_textures'); return h.get('applied_draws', 0), h.get('draw_queries', 0)
    call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); state('load', 2); a = hd(); frames(120); b = hd(); shot('hd-state-loaded')
    applied, asked = b[0] - a[0], b[1] - a[1]; say(f'HD after the load: {applied} of {asked} textured draws')
    if asked == 0 or applied < 0.7 * asked: fail('the HD pictures did not come back with the state')
else:
    call('turbo', enabled=1); frames(3600); call('turbo', enabled=0)
    state('load'); frames(300); c = dump('loaded'); shot('state-loaded')
    a, b = (open(f'{W}/logs/upd-{n}.bin', 'rb').read() for n in ('saved', 'walked')); hits = 0
    for o in range(0, len(a) - 12, 4):
        p, q, r = (struct.unpack_from('<iii', d, o) for d in (a, b, c))
        if all(512 < v < 200000 for v in (p[0], p[2])) and -40000 < p[1] < 40000 and 200 < abs(p[0] - q[0]) + abs(p[2] - q[2]) < 16000 \
           and abs(r[0] - p[0]) < 64 and abs(r[2] - p[2]) < 64 and abs(r[1] - p[1]) < 64: hits += 1
    say(hits, 'places hold the position of the saved state again; level', u8(0x800A8D04))
    if not hits or u8(0x800A8D04) != 1: fail('the saved state did not come back')
report()
print('ROUTE OK')
