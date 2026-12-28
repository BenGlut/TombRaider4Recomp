#!/usr/bin/env python3
"""shots.py <folder>: the six pictures of the README at four times the console's resolution (IR=4x tools/run/run.sh build-measure ...):
title, the opening scene, Angkor Wat at the start and twice further on, and the inventory on Save."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
def still(name):
    r = call('screenshot_hires', path=f'{OUT}/{name}.png'); say('picture', name, r.get('ok'))
call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); frames(120); still('title')
press('CROSS', hold=8, after=30); frames(900); still('scene-a'); frames(900); still('scene-b'); frames(900); still('scene-c')
call('turbo', enabled=1); frames(4500); call('turbo', enabled=0); frames(120); still('level-0')
press('UP', hold=120, after=1500); still('level-1')
for i, (b, n) in enumerate(MOVES[:8]):
    press(b, hold=n, after=40); still(f'move-{i}')
press('SELECT', hold=8, after=150); press('LEFT', hold=8, after=120); still('inventory')
print('ROUTE OK')
