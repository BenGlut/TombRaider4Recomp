#!/usr/bin/env python3
"""probe.py: is the level's background sound still there after the first scene? New Game to Angkor Wat, then windows of 10 s of play: how much is
heard from the CD (XA) and the SPU, and what the CD drive does; before and after the walk that starts the guide's scene."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
def window(label):
    a = call('audio_stats'); frames(600); b = call('audio_stats'); c = call('cdrom_state')
    heard = {y['name']: round((y['audible'] - x['audible']) / 44100, 1) for x, y in zip(a['taps'], b['taps'])}
    say(label, heard, {k: c.get(k) for k in ('reading', 'stat', 'mode', 'filter_file', 'filter_channel', 'muted', 'read_msf', 'read_cmd', 'lba', 'phase')})
def commands(label):
    h = call('cdrom_command_history', count=4000)
    if not h.get('ok'): say(label, 'no command history', h.get('err')); return
    es = [e for e in reversed(h['entries']) if e['kind'] == 'exec']
    polls = [e['frame'] for e in es if e['cmd'] == '0x11']             # GetlocP, asked every 8 fields while a track plays
    other = [e for e in es if e['cmd'] not in ('0x11', '0x01')]
    say(label, f'{len(es)} commands done, GetlocP {len(polls)} (fields {polls[:1]}..{polls[-1:]}), GetStat {sum(e["cmd"] == "0x01" for e in es)}, others:')
    for e in other[-40:]: print(f'  f{e["frame"]} {e["cmd"]} {e.get("params", [])}')
to_angkor()
window('stand')
commands('before the walk')
call('cdrom_command_history_clear')
press('UP', hold=120, after=0)
for i in range(6): window(f'after-walk-{i}')
commands('after the walk')
report()
print('ROUTE OK')
