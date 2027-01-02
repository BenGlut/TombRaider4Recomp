#!/usr/bin/env python3
"""hd_miss.py: which textured primitives of Angkor Wat find no picture of the pack. Measure build, no pack needed: the names are those
tr4_textures.py makes from the disc, the primitives come from the renderer's list of a VBlank (gpu_frame_dump), pages and palettes from video
memory. Prints the counts; logs/hd-miss.json keeps every rectangle without a picture (hd_miss.sh runs it)."""
import collections, json, re, struct
from level import *
sys.path.insert(0, os.path.join(W, 'tools', 'assets'))
import tr4_textures as t
from xxh3 import xxh3

names = collections.defaultdict(list)                 # upload hash, its width -> (palette hash, x, y, w, h, first, last)
for n in t.textures(t.Disc(f'{W}/{os.environ["CUE"]}')):
    m = re.match(r'texupload-(?:ST)?P4-([0-9A-F]{16})-([0-9A-F]{16})-(\d+)x256-(\d+)-(\d+)-(\d+)x(\d+)-P(\d+)-(\d+)', n)
    names[m[1], int(m[3])].append((m[2], *map(int, m.groups()[3:])))

def peek(x, y, w, h):
    out = []
    for at in range(y, y + h, 128):
        for left in range(x, x + w, 128):
            r = call('vram_peek', x=left, y=at, w=min(128, x + w - left), h=min(128, y + h - at))
            out.append((at - y, left - x, [int(r['hex'][i:i + 4], 16) for i in range(0, len(r['hex']), 4)], min(128, x + w - left)))
    words = [0] * (w * h)
    for row, col, got, wide in out:
        for j in range(len(got) // wide): words[(row + j) * w + col:(row + j) * w + col + wide] = got[j * wide:(j + 1) * wide]
    return words

def primitives(number):
    """-> (u first, u last, v first, v last, texture page word, palette word) of every textured primitive of a VBlank"""
    page = 0
    for e in call('gpu_frame_dump', frame=number, count=65536).get('entries', []):
        op = int(e['op'], 16); w = [int(x, 16) for x in e['w']]
        if op == 0xE1 and w: page = w[0] & 0x1FF
        elif 0x20 <= op < 0x40 and op & 4:
            step, n = (3 if op & 16 else 2), (4 if op & 8 else 3)
            uv = [w[2 + i * step] for i in range(n) if 2 + i * step < len(w)]
            if len(uv) < n: continue
            page = uv[1] >> 16 & 0x1FF
            us, vs = [x & 255 for x in uv], [x >> 8 & 255 for x in uv]
            yield min(us), max(us), min(vs), max(vs), page, uv[0] >> 16
        elif 0x60 <= op < 0x80 and op & 4:
            u, v, clut = w[2] & 255, w[2] >> 8 & 255, w[2] >> 16
            wh = {1: (1, 1), 2: (8, 8), 3: (16, 16)}.get(op >> 3 & 3) or (w[3] & 0xFFFF, w[3] >> 16)
            yield u, min(255, u + wh[0] - 1), v, min(255, v + wh[1] - 1), page, clut

uploads = {}; cluts = {}
def upload(x, y, w):
    if (x, y, w) not in uploads: uploads[x, y, w] = '%016X' % xxh3(struct.pack('<%dH' % (w * 256), *peek(x, y, w, 256)))
    return uploads[x, y, w]
def look(p):
    u0, u1, v0, v1, page, clut = p
    if page >> 7 & 3: return 'not 4 bit', None, None
    px, py = (page & 15) * 64, (page >> 4 & 1) * 256
    if px < 512: return 'page left of the level block', None, None
    cx, cy = (clut & 63) * 16, clut >> 6 & 511
    if (cx, cy) not in cluts: cluts[cx, cy] = peek(cx, cy, 16, 1)
    pal = cluts[cx, cy]
    where = [(upload(512, py, 512), 512, (px - 512) * 4)]
    if (px, py) == (832, 256): where.append((upload(832, 256, 64), 64, 0))
    touched = False
    for h, wide, left in where:
        for ph, x, y, w, hh, first, last in names.get((h, wide), ()):
            if x <= left + u1 and left + u0 < x + w and y <= v1 and v0 < y + hh and '%016X' % xxh3(struct.pack('<%dH' % (last + 1 - first), *pal[:last + 1 - first])) == ph:
                if x <= left + u0 and left + u1 <= x + w and y <= v0 and v1 <= y + hh: return 'picture', h, pal
                touched = True
    if all((h, wide) not in names for h, wide, _ in where): return 'page not of a level', where[0][0], pal
    return ('part of a picture' if touched else 'single texel' if u0 == u1 or v0 == v1 else 'no picture'), where[0][0], pal

count = collections.Counter(); missing = collections.Counter()
def sample(label):
    uploads.clear(); cluts.clear()                     # the level changes what the video memory holds
    call('pause'); now = call('frame')['frame']
    for number in range(now - 6, now):
        for p in primitives(number):
            kind, h, pal = look(p); count[label, kind] += 1
            if kind in ('no picture', 'part of a picture', 'page not of a level'): missing[kind, h, tuple(pal), p] += 1
    call('continue')

to_angkor(); frames(600); sample('standing')
put(1, 'UP'); frames(90); put(1); call('turbo', enabled=1); frames(3600); call('turbo', enabled=0); frames(300); sample('walked')
for k in range(12):
    put(1, 'LEFT' if k % 4 == 3 else 'UP+R1'); frames(90); sample('turning' if k % 4 == 3 else 'walking')
put(1); shot('end')
press('START', hold=8, after=30); frames(600); sample('pause'); shot('pause'); press('START', hold=8, after=300)
# The Race for the Iris by the shortcut of end.py: one byte written where the exit of Angkor Wat writes it
call('write_ram', addr=hex(0x800A8D7C), val=hex(2)); frames(900); call('turbo', enabled=1); frames(3600); call('turbo', enabled=0)
for i in range(4): press('CROSS', hold=8, after=420)
frames(1500); sample('iris standing'); shot('iris')
for k in range(12):
    put(1, 'LEFT' if k % 4 == 3 else 'UP+R1'); frames(90); sample('iris moving')
put(1); shot('iris-end')
for k, n in sorted(count.items()): print('count', k, n)
json.dump([{'kind': k, 'upload': h, 'palette': list(pal), 'primitive': list(p), 'draws': n} for (k, h, pal, p), n in missing.most_common()], open(f'{W}/logs/hd-miss.json', 'w'))
print(len(missing), 'rectangles without a whole picture,', sum(missing.values()), 'of', sum(count.values()), 'draws')
print('ROUTE OK')
