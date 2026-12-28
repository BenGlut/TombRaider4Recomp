#!/usr/bin/env python3
"""hd.py: New Game to Angkor Wat with the HD mod on; at the title, in the level and after a short walk: a picture and the engine's counters
of the draws (queries, matched, ready, applied). Needs a pack in place: tools/run/hd.sh does it."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *

last = {}
def count(name):
    h = call('hd_textures'); got = {k: h.get(k, 0) for k in ('draw_queries', 'matched_draws', 'ready_draws', 'applied_draws')}
    new = {k: got[k] - last.get(k, 0) for k in got}; last.update(got); q = max(new['draw_queries'], 1)
    say('HD %-6s pictures %d | since the last count: %d draws, matched %.1f %%, ready %.1f %%, applied %.1f %%' % (
        name, h.get('replacement_count', 0), new['draw_queries'], 100 * new['matched_draws'] / q, 100 * new['ready_draws'] / q, 100 * new['applied_draws'] / q))
    shot('hd-' + name)

call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); frames(300); count('title')
press('CROSS', hold=8, after=30); call('turbo', enabled=1); frames(7200); call('turbo', enabled=0); frames(600); count('level')
frames(600); count('still')
press('UP', hold=90, after=60); call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); frames(300); count('walked')     # the guide's scene, over
def standing(name): count(name + '-pre'); frames(600); count(name)                                        # the same view each time
def vram(name):                                          # the whole video memory (game data: stays out of git)
    image = bytearray(1024 * 512 * 2)
    for y in range(0, 512, 128):
        for x in range(0, 1024, 128):
            v = bytes.fromhex(call('vram_peek', x=x, y=y, w=128, h=128)['hex'])
            for row in range(128):                       # words come as 4 hex digits, value first
                image[((y + row) * 1024 + x) * 2:((y + row) * 1024 + x + 128) * 2] = b''.join(v[row * 256 + 2 * i:row * 256 + 2 * i + 2][::-1] for i in range(128))
    open(f'{W}/logs/vram-{name}.bin', 'wb').write(image)
standing('before'); vram('before')
press('SELECT', hold=8, after=30); frames(300); count('opening'); standing('inventory'); press('TRIANGLE', hold=8, after=30); frames(300); standing('after-inventory')
press('START', hold=8, after=30); frames(300); count('pausing'); standing('pause'); press('START', hold=8, after=30); frames(300); standing('after-pause'); vram('after')
r = call('hd_textures', dump=1); frames(120); call('hd_textures', dump=0); names = sorted(os.listdir(r['root'] + '/dumps')) if os.path.isdir(r['root'] + '/dumps') else []
uploads = {}
for n in names:
    f = n[:-4].split('-'); uploads.setdefault((f[2], f[4]), []).append('-'.join(f[5:8]))
say('HD uploads drawn after the pause: ' + ' | '.join(f'{k[0]} {k[1]}: {len(v)} names, e.g. {v[0]}' for k, v in sorted(uploads.items())))
open(f'{W}/logs/after-pause-names.txt', 'w').write('\n'.join(names))
h = call('hd_textures'); say('HD engine', {k: v for k, v in h.items() if k not in ('id', 'ok', 'root') and isinstance(v, int) and v})
def rate():
    a, t0 = call('frame')['frame'], time.time(); time.sleep(10); b = call('frame')['frame']; return (b - a) / (time.time() - t0)
say('speed: %.1f VBlanks/s over 10 s, standing in the level (60 is full speed)' % rate()); count('after')
import subprocess
rss = [int(l.split()[0]) for l in subprocess.run(['ps', '-axo', 'rss=,command='], capture_output=True, text=True).stdout.splitlines() if 'Tomb_Raider_The_Last_Revelation --no-launcher' in l]
say('memory of the game: %d MB' % (max(rss, default=0) // 1024))
report()
print('ROUTE OK')
