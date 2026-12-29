#!/usr/bin/env python3
"""blink.py: does an HD picture blink? (an engine that keeps, or drops, an HD picture wrongly shows it in one frame and not in the next).
From a new start: the card save of Angkor Wat is loaded, then the share of textured draws made in HD is read every game frame (2 pictures
of the console on this disc), Lara still, then walking. Frames far below the middle one are counted; more than 2 in 100 is a fault.
Start it through tools/run/kit.sh blink <set up kit folder with HD on and a save on its card>."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
# the game is stopped between two steps: a picture is written only at the next step, so shot() and the fail() of steps.py cannot be used
def fail(why): sys.exit(f'FAILED: {why}')
def snap(name): picture(f'{OUT}/{name}.png'); step(2)
def step(n):
    while n > 0:
        k = min(n, 250); r = call('step', frames=k, wait=True); n -= k
        if not r.get('ok'): fail(f'step: {r}')
def tap(keys, after): put(1, keys); step(8); put(1); step(after)
def hd():
    h = call('hd_textures'); return h.get('applied_draws', 0), h.get('draw_queries', 0)
def look(name, keys, n=300):
    put(1, keys); a = hd(); shares = []
    for _ in range(n):
        step(2); b = hd(); done, asked = b[0] - a[0], b[1] - a[1]; a = b
        if asked: shares.append(done / asked)
    put(1)
    if len(shares) < n // 4: fail(f'{name}: only {len(shares)} frames drew anything')
    middle = sorted(shares)[len(shares) // 2]; low = sum(s < middle - 0.15 for s in shares)
    say(f'{name}: {len(shares)} frames with draws, HD share middle {100 * middle:.1f} %, lowest {100 * min(shares):.1f} %, {low} frames 15 points under the middle')
    if middle < 0.7: fail(f'{name}: HD is not on')
    return low / len(shares)
r = call('pause')
if not r.get('ok'): fail(f'{r} (PSX_X_DEBUG_PAUSE=1 is missing)')
step(3600 - frame()); tap('DOWN', 90); tap('CROSS', 300)
for _ in range(3): tap('CROSS', 420)
step(1380)
if u8(0x800A8D04) != 1: fail('the card did not load Angkor Wat')
snap('blink-start'); worst = max(look('still', ''), look('turning', 'LEFT', 150), look('walking', 'UP+R1')); snap('blink-end')
if worst > 0.02: fail(f'{100 * worst:.1f} % of the frames lose HD')
print('ROUTE OK')
