#!/usr/bin/env python3
"""names.py: New Game to Angkor Wat with the engine's texture dump on: the names it asks for, in logs/dump-names.txt (with the disc reader,
they must match). Needs the HD mod on with any pack in place: tools/run/names.sh does it. The dumped pictures are game data."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
call('turbo', enabled=1); frames(3600); shot('title')
r = call('hd_textures', dump=1); say('dump on', r)
press('CROSS', hold=8, after=30); frames(7200); call('turbo', enabled=0); frames(600); shot('level')
h = call('hd_textures'); say('after', h)
open(f'{W}/logs/dump-root.txt', 'w').write(h.get('root', ''))
report()
print('ROUTE OK')
