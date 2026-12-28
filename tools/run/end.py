#!/usr/bin/env python3
"""end.py: the end of the first level. New Game to Angkor Wat, then one byte is written where the level's exit writes it (the game's "level
finished" variable, USA disc: 0x800A8D7C = the number of the next level): a shortcut of the test, the level is not walked. The game then does the
rest itself: the next level loads and Lara is walked in it. Judge the pictures."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
LEVEL, DONE = 0x800A8D04, 0x800A8D7C
to_angkor()
say('level', u8(LEVEL), 'finished', u8(DONE))
if (u8(LEVEL), u8(DONE)) != (1, 0): fail('not at the start of level 1')
call('write_ram', addr=hex(DONE), val=hex(2))
for i in range(6): frames(150); shot(f'leaving-{i}'); say('after', (i + 1) * 150, 'level', u8(LEVEL), 'finished', u8(DONE))
call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); shot('next')
for i in range(4): press('CROSS', hold=8, after=420); shot(f'next-cross-{i}')
frames(1500); shot('next-free'); press('UP', hold=90, after=30); shot('next-walked')
a = call('audio_stats'); frames(600); b = call('audio_stats')
say('level', u8(LEVEL), 'heard in 10 s', {y['name']: round((y['audible'] - x['audible']) / 44100, 1) for x, y in zip(a['taps'], b['taps'])})
report()
if u8(LEVEL) != 2: fail('the next level is not loaded')
print('ROUTE OK')
