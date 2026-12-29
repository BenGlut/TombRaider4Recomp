#!/usr/bin/env python3
"""hdtake.py: the HD film of the page, the same moment with and without the pack, and four stills. IR=4x PSX_X_DEBUG_PAUSE=1.
  take <folder>     the card's save loaded by Load Game, then SCENE: frames/f0000.png and up (one a VBlank, 60 a second), inputs.txt, take.txt
  sound <folder>    the same run again, at a stretch: sound.wav. On build-measure (the program that keeps the sound)
  stills <folder>   New Game: title menu, the guide's scene, the inventory (the carved wall is a picture of the film)
  walls <folder>    Tomb Raider 5's HD probe (its walls.py) on this film: textured draws, those replaced, pictures assembled by the engine each
                    second, and every texture of the first two seconds dumped. For the surfaces that stay original. walls.sh does it all
  dither <folder>   rule C92 and the texture filter: the title menu, the film's run with pictures 60 (a wall seen from near), 240 (the carved
                    wall) and 600, then the inventory. PSX_DITHERING=0, 1 or 2; PSX_TEXTURE_FILTER=0 (nearest) or 1 (bilinear)
  perf <folder>     the film's run without pictures: the GPU time of a frame (the engine's frame_perf), read every 120 pictures
The game is paused at the start and only ever advanced picture by picture, and every input is given at the same picture number: two runs are the
same run, with and without the pack. No save state: a loaded state does not bring the HD pictures back (their names come with the uploads).
The card is the one of tools/run/angkor.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from steps import *
MODE = sys.argv[1]; OUT = os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
# past a brick block, the carved wall behind, a turn to the tree and the light shaft where the guide stands (R1 = walk)
SCENE = [('LEFT', 45), ('UP+R1', 300), ('RIGHT', 90), ('UP+R1', 525)]
STAND = 180          # pictures between the loaded game and the first filmed one
def step(n):
    while n > 0:
        k = min(n, 250); r = call('step', frames=k, wait=True); n -= k
        if not r.get('ok'): fail(f'step: {r}')
def to(n):
    """Advance to picture n of the run."""
    f = frame()
    if f > n: fail(f'picture {n} has gone by, the game is at {f}')
    step(n - f)
def tap(keys, after, n=8): put(1, keys); step(n); put(1); step(after)
def start():
    r = call('pause')
    if not r.get('ok'): fail(f'{r} (PSX_X_DEBUG_PAUSE=1 is missing)')
    to(3600)                                                   # the title menu
def load_game(title=None):
    start()
    if title: hires(title)
    tap('DOWN', 90); tap('CROSS', 300)
    for _ in range(3): tap('CROSS', 420)
    step(1200 + STAND)
def hd():
    h = call('hd_textures'); return h.get('applied_draws', 0), h.get('draw_queries', 0), h.get('replacement_count', 0)
def walk(each=None):
    at = 0
    for keys, n in SCENE:
        put(1, keys)
        if not each: step(n); at += n; continue
        for _ in range(n): step(1); at += 1; each(at)
    put(1)
def smaller(path):
    """The same PNG, compressed: the game writes its pictures without compression (6 MB each)."""
    d = open(path, 'rb').read(); i = 8; out = d[:8]; z = b''
    def chunk(k, c): return struct.pack('>I', len(c)) + k + c + struct.pack('>I', zlib.crc32(k + c))
    while i < len(d):
        n, k = struct.unpack('>I4s', d[i:i + 8]); c = d[i + 8:i + 8 + n]; i += 12 + n
        if k == b'IDAT': z += c; continue
        if k == b'IEND': out += chunk(b'IDAT', zlib.compress(zlib.decompress(z), 6))
        out += chunk(k, c)
    open(path, 'wb').write(out)
def hires(path):
    if os.path.exists(path): os.remove(path)
    if not call('screenshot_hires', path=path).get('ok'): fail(f'no picture {path}')
def no_unknown():
    miss = call('dispatch_stats').get('miss_total')
    if miss != 0: fail(f'code was called that nobody translated: {miss}')

total = sum(n for _, n in SCENE)
if MODE == 'take':
    os.makedirs(f'{OUT}/frames', exist_ok=True)
    load_game(); a0 = hd()
    walk(lambda at: hires(f'{OUT}/frames/f{at - 1:04d}.png'))
    a1 = hd(); no_unknown()
    for at in range(total): smaller(f'{OUT}/frames/f{at:04d}.png')
    open(f'{OUT}/inputs.txt', 'w').write(''.join(f'{n} {keys or "-"}\n' for keys, n in SCENE))
    applied, asked = a1[0] - a0[0], a1[1] - a0[1]
    open(f'{OUT}/take.txt', 'w').write(f'''Tomb Raider: The Last Revelation (USA disc, SLUS-00885), the development build of this computer (same game code as the kit of the same version): Angkor Wat
pictures: frames/f0000.png to f{total - 1:04d}.png, {total}, one a game refresh (60 a second); the game itself draws a new one every second refresh
internal resolution 4x
HD textures: {f"on, {applied} of {asked} textured draws" if a1[2] else "off"}
how it was played: by a script, not a person, with the pad, from a loaded memory-card save
unknown dispatches: 0
''')
    say('film', total, 'pictures, HD', applied, 'of', asked)
elif MODE == 'sound':
    load_game()
    def samples():
        r = call('audio_wav', path=f'{OUT}/one.wav', tap=0, start=-1, count=1)
        if not r.get('ok'): fail(f'no sound: {r}')
        return r['tap_total']
    a = samples(); walk(); b = samples()
    r = call('audio_wav', path=f'{OUT}/sound.wav', tap=0, start=str(a), count=str(b - a))
    if not r.get('ok'): fail(f'no sound: {r}')
    os.remove(f'{OUT}/one.wav'); picture(f'{OUT}/end-of-sound.png'); no_unknown()
    open(f'{OUT}/take.txt', 'a').write(f'sound: sound.wav, 44100 Hz stereo, {b - a} samples, the same run played again\n')
    say('sound', (b - a) / 44100, 's')
elif MODE == 'stills':
    def still(name):
        a0 = hd(); step(2); a1 = hd(); hires(f'{OUT}/{name}.png'); smaller(f'{OUT}/{name}.png')
        say('still', name, 'HD', a1[0] - a0[0], 'of', a1[1] - a0[1])
    start(); step(150); still('title')
    tap('CROSS', 30); step(2098); still('guide')                # Lara and the guide: no lens flare in this view
    step(4200); tap('SELECT', 150); tap('LEFT', 120); still('inventory'); no_unknown()
elif MODE == 'halo':                                           # the guide's close-up with the lens flare, to compare engine repairs
    start(); step(150); tap('CROSS', 30); step(1798); step(2); hires(f'{OUT}/halo.png'); smaller(f'{OUT}/halo.png'); no_unknown()
elif MODE == 'walls':
    import json
    keys = ('draw_queries', 'matched_draws', 'ready_draws', 'applied_draws', 'composition_hits', 'composition_builds', 'composition_pixels', 'gl_uploads', 'gl_evictions')
    load_game(); seen = [call('hd_textures')]; call('hd_textures', dump=1)
    def each(at):
        if at == 61: hires(f'{OUT}/f0060.png')
        if at == 120: call('hd_textures', dump=0)
        if at % 60 == 0: seen.append(call('hd_textures'))
    walk(each); no_unknown()
    rows = [dict(pictures=f'{i * 60}-{i * 60 + 59}', **{k: b[k] - a[k] for k in keys}) for i, (a, b) in enumerate(zip(seen, seen[1:]))]
    for r in rows: say(r['pictures'], 'asked', r['draw_queries'], 'replaced', r['ready_draws'], 'assembled', r['composition_builds'], 'a second')
    json.dump(dict(seconds=rows, last=seen[-1]), open(f'{OUT}/walls.json', 'w'), indent=1)
elif MODE == 'dither':
    load_game(f'{OUT}/title.png')
    say('dithering', call('dithering').get('mode'), 'texture filter', call('texture_filter').get('mode'))
    walk(lambda at: hires(f'{OUT}/f{at - 1:04d}.png') if at - 1 in (60, 240, 600) else None)
    tap('SELECT', 150); hires(f'{OUT}/inventory.png'); no_unknown()
elif MODE == 'perf':
    import json
    load_game(); rows = []
    walk(lambda at: rows.append(call('frame_perf')) if at % 120 == 0 else None); no_unknown()
    json.dump(rows, open(f'{OUT}/perf.json', 'w'), indent=1)
    def of(r, k): return r.get(k) if k in r else next((v[k] for v in r.values() if isinstance(v, dict) and k in v), None)
    avg = [of(r, 'scene_gpu_ms_avg') for r in rows]; top = [of(r, 'scene_gpu_ms_max') for r in rows]
    say('GPU ms a frame', f'{sum(avg) / len(avg):.3f}', 'at most', f'{max(top):.3f}', 'present', f"{sum(of(r, 'present_gpu_ms_avg') for r in rows) / len(rows):.3f}")
elif MODE == 'draws':                        # the same moment on build-measure: the frame's GPU commands and the video memory
    import json
    start(); step(150); tap('CROSS', 30); step(1798); step(2); f = frame()
    got = dict(frame=f, dumps={str(k): call('gpu_frame_dump', frame=k, count=65536) for k in (f - 2, f - 1, f)}, vram=[])
    for y in range(0, 512, 128):
        for x in range(0, 1024, 128): got['vram'].append([x, y, call('vram_peek', x=x, y=y, w=128, h=128)['hex']])
    json.dump(got, open(f'{OUT}/draws.json', 'w')); picture(f'{OUT}/draws.png'); step(4)
else: sys.exit(__doc__)
print('ROUTE OK')
