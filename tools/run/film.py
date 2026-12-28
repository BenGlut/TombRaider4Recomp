#!/usr/bin/env python3
"""film.py <folder>: film 30 seconds of Angkor Wat: every second guest picture (the game draws 30 a second; frames/f0000.png and up), the game's sound
(sound.wav), take.txt. Run on the development build (a kit keeps no sound capture):
IR=4x PSX_X_DEBUG_PAUSE=1 tools/run/run.sh build-release tools/run/film.py <folder>. The inputs are SCENE below: a save state is taken, the scene is played picture by picture, the state is loaded again and the
scene is played at a stretch for the sound. """
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
OUT = os.path.abspath(sys.argv[1]); os.makedirs(f'{OUT}/frames', exist_ok=True)
SCENE = [('', 90), ('UP', 150), ('LEFT', 30), ('UP', 120), ('UP+CROSS', 40), ('UP', 90), ('RIGHT', 45), ('UP', 150), ('', 30), ('TRIANGLE', 8), ('', 45),
         ('CROSS', 120), ('TRIANGLE', 8), ('', 30), ('RIGHT', 60), ('UP', 180), ('LEFT', 45), ('UP+CROSS', 40), ('UP', 120), ('SQUARE', 90), ('DOWN', 40),
         ('LEFT', 90), ('UP', 120), ('', 74)]
total = sum(n for _, n in SCENE)
def step(n):
    while n > 0:
        k = min(n, 250); r = call('step', frames=k, wait=True); n -= k
        if not r.get('ok'): fail(f'step: {r}')
def state(op):
    r = call('savestate', op=op, slot=4)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    for _ in range(100):
        step(2); s = call('savestate_status')              # a state is written or read at a VBlank
        if not s.get('pending'):
            if not s.get('last_ok'): fail(f'savestate {op}: {s}')
            return
    fail(f'savestate {op} never done')
def play(pictures):
    """The scene from its save state; returns the sound samples of its first and after its last picture."""
    state('load'); a = call('audio_wav', path=f'{OUT}/one.wav', tap=0, start=-1, count=1)['tap_total']
    at = 0
    for keys, n in SCENE:
        put(1, keys)
        if not pictures: step(n); at += n; continue
        for _ in range(n):
            step(1); at += 1
            if at % 2 == 0:
                p = f'{OUT}/frames/f{at // 2 - 1:04d}.png'
                if os.path.exists(p): os.remove(p)
                if not call('screenshot_hires', path=p).get('ok'): fail('no picture')
    b = call('audio_wav', path=f'{OUT}/one.wav', tap=0, start=-1, count=1)['tap_total']
    return a, b
from_save()                                  # a loaded game: the level's ambience plays all along (from New Game the guide's first words end it)
r = call('pause')
if not r.get('ok'): fail(f'{r} (PSX_X_DEBUG_PAUSE=1 is missing)')
state('save')
play(False)                                  # the first load of a run of the program does not replay the same (seen on Spyro)
play(True)
a, b = play(False)
r = call('audio_wav', path=f'{OUT}/sound.wav', tap=0, start=str(a), count=str(b - a))
if not r.get('ok'): fail(f'no sound: {r}')
os.remove(f'{OUT}/one.wav')
miss = call('dispatch_stats').get('miss_total')
open(f'{OUT}/take.txt', 'w').write(f'''Tomb Raider: The Last Revelation (USA disc, SLUS-00885), the development build of this computer (same code as the kit): Angkor Wat
pictures: frames/f0000.png to f{total // 2 - 1:04d}.png, {total // 2}, one for each picture of the game (30 a second), internal resolution {os.environ.get('PSX_INTERNAL_RESOLUTION', '4x')}
sound: sound.wav, 44100 Hz stereo, {b - a} samples, the same inputs played again from the same save state
how it was played: by a script, not a person, with the pad
unknown dispatches: {miss}
''')
if miss != 0: fail('code was called that nobody translated')
print('FILM OK', total // 2, 'pictures', (b - a) / 44100, 's of sound')
