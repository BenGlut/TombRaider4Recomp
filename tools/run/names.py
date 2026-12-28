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
image = bytearray(1024 * 512 * 2)                       # the whole video memory, and the 2 MB of memory: game data, never committed
for y in range(0, 512, 128):
    for x in range(0, 1024, 128):
        v = bytes.fromhex(call('vram_peek', x=x, y=y, w=128, h=128)['hex'])
        for row in range(128):                          # words come as 4 hex digits, value first
            line = b''.join(struct.pack('<H', int.from_bytes(v[row * 256 + 2 * i:row * 256 + 2 * i + 2], 'big')) for i in range(128))
            image[((y + row) * 1024 + x) * 2:((y + row) * 1024 + x + 128) * 2] = line
open(f'{W}/logs/vram.bin', 'wb').write(image)
open(f'{W}/logs/ram.bin', 'wb').write(b''.join(ram(0x80000000 + a, 4096) for a in range(0, 0x200000, 4096))); say('video memory and memory written')
open(f'{W}/logs/dump-root.txt', 'w').write(h.get('root', ''))
report()
print('ROUTE OK')
