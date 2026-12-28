#!/usr/bin/env python3
"""make_icon.py: our own icon (assets/psxrecomp.png and .ico, the names the kit expects) and logo (docs/logo.svg): an ankh.
Taken from Broken Sword's tools/make_icon.py."""
import struct, zlib, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
import math
BACK, GOLD, SHINE, SAND = '#1c1712', '#d9a441', '#f4d690', '#e8dcc0'
def oval(rx, ry, cy, n=48): return [(round(128 + rx * math.cos(2 * math.pi * k / n)), round(cy + ry * math.sin(2 * math.pi * k / n))) for k in range(n)]
# on a 256 square, an ankh: the loop (a gold oval with the background inside), the two arms and the stem, with one lit edge each
SHAPES = [(GOLD, oval(46, 56, 76)), (BACK, oval(22, 33, 74)),
          (GOLD, [(58, 126), (198, 122), (198, 156), (58, 160)]), (SHINE, [(58, 126), (198, 122), (198, 130), (58, 134)]),
          (GOLD, [(114, 128), (142, 128), (150, 236), (106, 236)]), (SHINE, [(114, 160), (122, 160), (116, 236), (106, 236)])]

def inside(x, y, p):
    hit = False
    for (ax, ay), (bx, by) in zip(p, p[1:] + p[:1]):
        if (ay > y) != (by > y) and x < ax + (y - ay) * (bx - ax) / (by - ay): hit = not hit
    return hit

def rgb(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))

def dot(x, y):
    dx, dy = max(40 - x, x - 216, 0), max(40 - y, y - 216, 0)            # rounded square, radius 40
    if dx * dx + dy * dy > 1600: return (0, 0, 0, 0)
    for colour, p in reversed(SHAPES):
        if inside(x, y, p): return rgb(colour) + (255,)
    return rgb(BACK) + (255,)

def png(size, n=4):
    rows = bytearray()
    for j in range(size):
        rows.append(0)
        for i in range(size):
            s = [dot((i + (a + .5) / n) * 256 / size, (j + (b + .5) / n) * 256 / size) for a in range(n) for b in range(n)]
            alpha = sum(c[3] for c in s)
            rows += bytes([round(sum(c[k] * c[3] for c in s) / alpha) if alpha else 0 for k in range(3)] + [round(alpha / len(s))])
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
    return b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>2I5B', size, size, 8, 6, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(bytes(rows), 9)) + chunk(b'IEND', b'')

def ico(sizes):
    pictures = [png(s) for s in sizes]; at = 6 + 16 * len(sizes); head = struct.pack('<3H', 0, 1, len(sizes))
    for s, p in zip(sizes, pictures): head += struct.pack('<4B2H2I', s % 256, s % 256, 0, 0, 1, 32, len(p), at); at += len(p)
    return head + b''.join(pictures)

def logo():
    shapes = ''.join('<polygon fill="%s" points="%s"/>' % (c, ' '.join('%d,%d' % q for q in p)) for c, p in SHAPES)
    text = 'font-family="Palatino, Georgia, serif" font-weight="bold" text-anchor="middle"'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 256" width="840" height="256"><rect width="840" height="256" rx="40" fill="{BACK}"/>'
            f'{shapes}<text x="530" y="112" font-size="72" fill="{GOLD}" {text}>Tomb Raider</text><text x="530" y="164" font-size="36" fill="{SAND}" {text}>The Last Revelation</text>'
            f'<text x="530" y="212" font-size="30" fill="{SAND}" {text}>Recompiled</text></svg>\n')

if __name__ == '__main__':
    (ROOT / 'assets/psxrecomp.png').write_bytes(png(256))
    (ROOT / 'assets/psxrecomp.ico').write_bytes(ico((16, 32, 48, 64, 128, 256)))
    (ROOT / 'docs/logo.svg').write_text(logo())
