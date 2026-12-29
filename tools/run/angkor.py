#!/usr/bin/env python3
"""angkor.py save|load: New Game to Angkor Wat, then
  save: sound over 30 s, Lara walks forward, the inventory's Save writes the card; RAM (at the start, after the walk) and video memory in logs/.
  load: from a new start, the title's Load Game brings her back: Lara's x, y, z must be the ones of the walk, not the start's.
USA disc (SLUS-00885), or the French one (SLES-02239) with DISC=france. Start the pair with no save on the test card: tools/run/angkor.sh. The logs/ dumps are game data: never committed."""
import glob, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
def dump(name):
    d = b''.join(ram(0x80000000 + a, 0x4000) for a in range(0, 0x200000, 0x4000)); open(f'{W}/logs/ram-{name}.bin', 'wb').write(d); return d
def vram():
    image = bytearray(1024 * 512 * 2)
    for y in range(0, 512, 128):
        for x in range(0, 1024, 128):
            h = bytes.fromhex(call('vram_peek', x=x, y=y, w=128, h=128)['hex'])
            for row in range(128):                          # words come as 4 hex digits, value first
                line = b''.join(h[row * 256 + 2 * i:row * 256 + 2 * i + 2][::-1] for i in range(128))
                image[((y + row) * 1024 + x) * 2:((y + row) * 1024 + x + 128) * 2] = line
    open(f'{W}/logs/vram.bin', 'wb').write(image)
CARDS = os.environ.get('CARD_DIR', f'{W}/saves-test')                       # a kit keeps its cards in its own folder (tools/run/kit.sh)
NAME = 'BESLES-02239' if os.environ.get('DISC') == 'france' else 'BASLUS-00885'     # the name of the save on the card
def saved(): return any(NAME.encode() in open(f, 'rb').read() for f in glob.glob(f'{CARDS}/**/card*.mcd', recursive=True))
def sound(label, n=1800):
    a = call('audio_stats'); frames(n); b = call('audio_stats')
    say(label, {y['name']: y['audible'] - x['audible'] for x, y in zip(a['taps'], b['taps'])}, 'underruns', b.get('out', {}).get('underruns'))
mode = sys.argv[1]
if mode == 'save' and saved(): fail('the test card already holds a save: set saves-test aside first')
if mode == 'load' and not saved(): fail('no save on the test card: run angkor.py save first')
call('turbo', enabled=1); frames(3600); shot('title')
if mode == 'save':
    press('CROSS', hold=8, after=30); frames(7200); call('turbo', enabled=0); frames(120); shot('level'); vram(); dump('start'); sound('level')
    press('UP', hold=120, after=1500); shot('walked'); dump('walked')          # the walk starts a scene of the guide: wait for its end
    press('SELECT', hold=8, after=150); press('LEFT', hold=8, after=120); shot('inv-save')
    press('CROSS', hold=8, after=240); shot('card-1')
    for i in range(2, 7):
        if saved(): break
        press('CROSS', hold=8, after=420); shot(f'card-{i}')
    frames(600); shot('after-save')
    if not saved(): fail('nothing was saved on the card')
    say(f'saved: {NAME} is on the card')
else:
    call('turbo', enabled=0); press('DOWN', hold=8, after=90); shot('title-down')
    press('CROSS', hold=8, after=300); shot('load-1')
    for i in range(2, 5): press('CROSS', hold=8, after=420); shot(f'load-{i}')
    frames(1200); shot('loaded'); dump('loaded')
    a, b, c = (open(f'{W}/logs/ram-{n}.bin', 'rb').read() for n in ('start', 'walked', 'loaded')); hits = []
    for o in range(0, len(a) - 12, 4):
        p, q, r = (struct.unpack_from('<iii', d, o) for d in (a, b, c))
        if all(512 < v < 200000 for v in (q[0], q[2])) and -40000 < q[1] < 40000 and abs(p[0] - q[0]) + abs(p[2] - q[2]) > 200 and abs(p[0] - q[0]) < 8192 and abs(p[2] - q[2]) < 8192 \
           and abs(r[0] - q[0]) < 64 and abs(r[2] - q[2]) < 64 and abs(r[1] - q[1]) < 64: hits.append((hex(0x80000000 + o), p, q, r))
    say(len(hits), 'places hold the walked position again after the load:', hits[:6])
    if not hits: fail('no position of the walk came back with the load')
    sound('loaded')
report()
print('ROUTE OK')
