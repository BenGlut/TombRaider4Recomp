#!/usr/bin/env python3
"""media.py: what the README and the site need, made from a take of tools/run/film.py and from stills of the running game.
  media.py hero  <take folder> <first> [seconds]   docs/readme/hero.webp: from picture <first>, 30 a second, 880 wide, 4:3
  media.py still <picture> <name>                  docs/screenshots/<name>.jpg, 960x720
  media.py mp4   <take folder>                     <take>/take.mp4: every picture at 30 a second with the sound (ffmpeg)
The game draws 512x240 dots shown as 4:3. Needs a Python with Pillow. Taken from Broken Sword's tools/run/media.py."""
import os, subprocess, sys
from PIL import Image
W = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
def shown(path, width): return Image.open(path).convert('RGB').resize((width, width * 3 // 4), Image.LANCZOS)
a = sys.argv[1:]
if len(a) >= 3 and a[0] == 'hero':
    take, first, n = a[1], int(a[2]), int(float(a[3]) * 30) if len(a) > 3 else 180
    out = [shown(f'{take}/frames/f{i:04d}.png', 760) for i in range(first, first + n, 2)]
    os.makedirs(f'{W}/docs/readme', exist_ok=True); p = f'{W}/docs/readme/hero.webp'
    out[0].save(p, save_all=True, append_images=out[1:], duration=66, loop=0, quality=70, method=4); print(p, os.path.getsize(p) // 1024, 'KB')
elif len(a) == 3 and a[0] == 'still':
    os.makedirs(f'{W}/docs/screenshots', exist_ok=True); p = f'{W}/docs/screenshots/{a[2]}.jpg'
    shown(a[1], 960).save(p, quality=86); print(p, os.path.getsize(p) // 1024, 'KB')
elif len(a) == 2 and a[0] == 'mp4':
    take = a[1]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', f'{take}/frames/f%04d.png', '-i', f'{take}/sound.wav',
                    '-vf', 'scale=1280:960:flags=lanczos,setsar=1', '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'{take}/take.mp4'], check=True)
    print(f'{take}/take.mp4')
else: sys.exit(__doc__)
