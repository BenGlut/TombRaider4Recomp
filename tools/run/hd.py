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
h = call('hd_textures'); say('HD engine', {k: v for k, v in h.items() if k not in ('id', 'ok', 'root') and isinstance(v, int) and v})
def rate():
    a, t0 = call('frame')['frame'], time.time(); time.sleep(10); b = call('frame')['frame']; return (b - a) / (time.time() - t0)
say('speed: %.1f VBlanks/s over 10 s, standing in the level (60 is full speed)' % rate()); count('after')
report()
print('ROUTE OK')
