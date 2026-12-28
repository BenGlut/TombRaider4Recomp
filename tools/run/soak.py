#!/usr/bin/env python3
"""soak.py <minutes>: play Angkor Wat for <minutes> at normal speed with the pad (level.py's moves in a random order). Every 30 seconds: VBlanks a
second (60 on this disc), sound underruns, sound heard, unknown code, memory, and every two minutes a picture. Ends FAILED on a slow half minute, a
sound underrun, unknown code, or a picture that no longer changes. Start it through tools/run/kit.sh soak <set up kit folder> <minutes>."""
import os, random, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
MINUTES = float(sys.argv[1]); random.seed(1999)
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
h0 = host(); c0 = cpu(); t0 = last = time.time(); f1 = frame(); s0 = s1 = sound(); bad = []; n = 0; slowest = 99; old = None; same_looks = 0; peak = 0
while time.time() - t0 < MINUTES * 60:
    keys, hold = random.choice(MOVES); press(keys, hold=hold, after=random.randint(10, 60))
    now = time.time()
    if now - last < 30: continue
    f, snd, d = frame(), sound(), call('dispatch_stats'); v = (f - f1) / (now - last); slowest = min(slowest, v); n += 1; m = memory(); peak = max(peak, m)
    print(f'{now - t0:6.0f} s  {v:5.2f} a second  underruns {snd[0] - s1[0]}  dropped {snd[1] - s1[1]}  heard {(snd[2] - s1[2]) / 44100:5.1f} s  '
          f'unknown {d["miss_total"]}  interpreted {call("dirty_ram_stats").get("insns_run")}  {m} MB', flush=True)
    if v < 59: bad.append(f'{v:.1f} VBlanks a second at {now - t0:.0f} s')
    if snd[0] != s1[0]: bad.append(f'{snd[0] - s1[0]} sound underruns before {now - t0:.0f} s')
    if d['miss_total']: bad.append('unknown code')
    if n % 4 == 0:
        new = pixels(shot(f'soak-{n // 4:02d}')); same_looks = same_looks + 1 if same(old, new, 0.01) else 0; old = new
        if same_looks >= 2: bad.append(f'the same picture for six minutes at {now - t0:.0f} s')
    last, f1, s1 = time.time(), f, snd
d = time.time() - t0; h1 = host(); read = h1[2] - h0[2]
print(f'{d / 60:.1f} minutes, slowest half minute {slowest:.2f} VBlanks a second, {100 * (cpu() - c0) / d:.0f} % of a core, memory {peak} MB at most')
print(f'host: active {h1[0]}, mode {h1[1]}, {read:.0f} s of sound read in {d:.0f} s ({read / d:.3f}), sound underruns {sound()[0] - s0[0]}, heard {(sound()[2] - s0[2]) / 44100:.0f} s')
if h1[0] != 1 or h1[1] != 'bridge-pull' or read / d < 0.95: bad.append('the sound device did not read the sound: the underrun count says nothing')
report()
if bad: sys.exit('FAILED: ' + '; '.join(bad[:10]))
print('SOAK OK')
