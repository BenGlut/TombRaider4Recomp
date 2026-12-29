#!/usr/bin/env python3
"""soak.py <minutes>: play Angkor Wat for <minutes> at normal speed with the pad (level.py's moves in a random order). After every move: Lara's life
and position, read in the game's memory. Dead, or in the same place three half minutes running: the save state made at the start is loaded. A half
minute counts as played only when she lived through it and moved. Every half minute: VBlanks a second (60 on this disc), sound underruns, sound
heard, unknown code, memory, and every two minutes a picture. Ends with "played X of Y minutes, N deaths, sound heard Z s"; FAILED on a slow half
minute, a sound underrun, unknown code, or a picture that no longer changes. Start it through tools/run/kit.sh soak <set up kit folder> <minutes>."""
import os, random, struct, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
MINUTES = float(sys.argv[1]); random.seed(1999)
LARA = 0x801BB894                            # her item in Angkor Wat, USA disc: object number at +0x0C, life at +0x22, x y z at +0x40
def lara():
    d = ram(LARA, 0x4C)
    if struct.unpack_from('<H', d, 0x0C)[0] != 0: fail('Lara is not where this test reads her')
    return struct.unpack_from('<h', d, 0x22)[0], struct.unpack_from('<iii', d, 0x40)
def apart(a, b): return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])          # 1024 units are one square of the level
def state(op):
    r = call('savestate', op=op, slot=4)
    if not r.get('ok'): fail(f'savestate {op}: {r}')
    for _ in range(100):
        frames(5); s = call('savestate_status')                                           # written or read at a VBlank
        if not s.get('pending'):
            if not s.get('last_ok'): fail(f'savestate {op}: {s}')
            return
    fail(f'savestate {op} never done')
def sound():
    a = call('audio_stats'); o = a.get('out', {})
    return o.get('underruns', 0), o.get('overflow_drops', 0), a['taps'][2]['audible']
def host():                                  # what the sound device has read so far (rule C46)
    a = call('audio_stats'); h = a['taps'][2]
    return a['out']['active'], a['out']['mode'], h['frames'] / h['rate']
pid = subprocess.check_output(['lsof', '-t', '-iTCP:4479', '-sTCP:LISTEN'], text=True).split()[0]
def of_game(field): return subprocess.check_output(['ps', '-o', field + '=', '-p', pid], text=True).strip()
def memory(): return int(of_game('rss')) // 1024
def cpu(): return sum(float(v) * 60 ** i for i, v in enumerate(reversed(of_game('time').split(':'))))

to_angkor(); print('video:', call('vblank_rate'))
if lara()[0] <= 0: fail('Lara has no life at the start')
state('save')
h0 = host(); c0 = cpu(); t0 = last = time.time(); f1 = frame(); s0 = s1 = sound(); bad = []; n = 0; slowest = 99; old = None; same_looks = 0; peak = 0
played = deaths = loads = still = 0; where = was = lara()[1]; path = 0
def again(why):
    global f1, last, was, where, path, still, loads
    state('load'); frames(60); loads += 1; print(f'{time.time() - t0:6.0f} s  {why}: the state of the start is loaded', flush=True)
    f1, last, path, still = frame(), time.time(), 0, 0; was = where = lara()[1]          # the half minute begins again
while time.time() - t0 < MINUTES * 60:
    keys, hold = random.choice(MOVES); press(keys, hold=hold, after=random.randint(10, 60))
    life, at = lara(); path += apart(at, was); was = at
    if life <= 0: deaths += 1; again('Lara is dead'); continue
    now = time.time()
    if now - last < 30: continue
    f, snd, d = frame(), sound(), call('dispatch_stats'); v = (f - f1) / (now - last); slowest = min(slowest, v); n += 1; m = memory(); peak = max(peak, m)
    moved = path > 1024; played += moved; still = still + 1 if apart(at, where) < 256 else 0
    print(f'{now - t0:6.0f} s  {v:5.2f} a second  underruns {snd[0] - s1[0]}  dropped {snd[1] - s1[1]}  heard {(snd[2] - s1[2]) / 44100:5.1f} s  '
          f'life {life}  at {at[0]} {at[1]} {at[2]}  {"played" if moved else "STILL"}  '
          f'unknown {d["miss_total"]}  interpreted {call("dirty_ram_stats").get("insns_run")}  {m} MB', flush=True)
    if v < 59: bad.append(f'{v:.1f} VBlanks a second at {now - t0:.0f} s')
    if snd[0] != s1[0]: bad.append(f'{snd[0] - s1[0]} sound underruns before {now - t0:.0f} s')
    if d['miss_total']: bad.append('unknown code')
    if n % 4 == 0:
        new = pixels(shot(f'soak-{n // 4:02d}')); same_looks = same_looks + 1 if same(old, new, 0.01) else 0; old = new
        if same_looks >= 2: bad.append(f'the same picture for six minutes at {now - t0:.0f} s')
    last, f1, s1, where, path = time.time(), f, snd, at, 0
    if still >= 2: again('the same place three times')
d = time.time() - t0; h1 = host(); read = h1[2] - h0[2]; heard = (sound()[2] - s0[2]) / 44100
print(f'{d / 60:.1f} minutes, slowest half minute {slowest:.2f} VBlanks a second, {100 * (cpu() - c0) / d:.0f} % of a core, memory {peak} MB at most')
print(f'host: active {h1[0]}, mode {h1[1]}, {read:.0f} s of sound read in {d:.0f} s ({read / d:.3f}), sound underruns {sound()[0] - s0[0]}')
print(f'played {played / 2:g} of {d / 60:.0f} minutes, {deaths} deaths, sound heard {heard:.0f} s ({loads} state loads)')
if h1[0] != 1 or h1[1] != 'bridge-pull' or read / d < 0.95: bad.append('the sound device did not read the sound: the underrun count says nothing')
report()
if bad: sys.exit('FAILED: ' + '; '.join(bad[:10]))
print('SOAK OK')
