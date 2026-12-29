#!/usr/bin/env python3
"""hd.py: New Game to Angkor Wat with the HD mod on; at the title, in the level and after a short walk: a picture and the engine's counters
of the draws (queries, matched, ready, applied); the same view before and after the inventory and the pause. The counts per scene go to
logs/hd-scenes.json. Needs a pack in place: tools/run/hd.sh does it."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *

last = {}; scenes = {}
def count(name, keep=None):
    h = call('hd_textures'); got = {k: h.get(k, 0) for k in ('draw_queries', 'matched_draws', 'ready_draws', 'applied_draws')}
    new = {k: got[k] - last.get(k, 0) for k in got}; last.update(got); q = max(new['draw_queries'], 1)
    say('HD %-6s pictures %d | since the last count: %d draws, matched %.1f %%, ready %.1f %%, applied %.1f %%' % (
        name, h.get('replacement_count', 0), new['draw_queries'], 100 * new['matched_draws'] / q, 100 * new['ready_draws'] / q, 100 * new['applied_draws'] / q))
    if keep: scenes[keep] = [new['applied_draws'], new['draw_queries']]
    shot('hd-' + name)

call('turbo', enabled=1); frames(2400); count('start', 'start and films'); frames(1200); call('turbo', enabled=0); frames(300); count('title', 'title menu')
press('CROSS', hold=8, after=30); call('turbo', enabled=1); frames(7200); call('turbo', enabled=0); frames(600); count('level', 'New Game, loading and the first scene of Angkor Wat')
frames(600); count('still', 'Angkor Wat, standing at the start')
press('UP', hold=90, after=60); call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); frames(300); count('walked', 'Angkor Wat, walking and the guide\'s scene')
def standing(name, keep=None): count(name + '-pre'); frames(600); count(name, keep)                        # the same view each time
standing('before', 'before the inventory')
press('SELECT', hold=8, after=30); frames(300); count('opening'); standing('inventory', 'inventory'); press('TRIANGLE', hold=8, after=30); frames(300); standing('after-inventory', 'after the inventory, the same view')
press('START', hold=8, after=30); frames(300); count('pausing'); standing('pause', 'pause screen'); press('START', hold=8, after=30); frames(300); standing('after-pause', 'after the pause, the same view')
h = call('hd_textures'); say('HD engine', {k: v for k, v in h.items() if k not in ('id', 'ok', 'root') and isinstance(v, int) and v})
def rate():
    a, t0 = call('frame')['frame'], time.time(); time.sleep(10); b = call('frame')['frame']; return (b - a) / (time.time() - t0)
say('speed: %.1f VBlanks/s over 10 s, standing in the level (60 is full speed)' % rate()); count('after')
import subprocess
rss = [int(l.split()[0]) for l in subprocess.run(['ps', '-axo', 'rss=,command='], capture_output=True, text=True).stdout.splitlines() if 'Tomb_Raider_The_Last_Revelation --no-launcher' in l]
say('memory of the game: %d MB' % (max(rss, default=0) // 1024))
json.dump(scenes, open(f'{W}/logs/hd-scenes.json', 'w'), indent=1)
report()
print('ROUTE OK')
