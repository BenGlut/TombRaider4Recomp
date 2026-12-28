#!/usr/bin/env python3
"""cdtrace.py new|load: every CD command the game gives, with the drive's answer and the game function that gave it, into logs/cd-<mode>.txt:
'new' from the first walk (the guide speaks) until 20 s after the voice, 'load' from the loading of the save until the music plays."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from level import *
mode = sys.argv[1]
if mode == 'new':
    to_angkor(); call('cdrom_command_history_clear'); press('UP', hold=120, after=0)
else:
    call('turbo', enabled=1); frames(3600); call('turbo', enabled=0)
    press('DOWN', hold=8, after=90); press('CROSS', hold=8, after=300)
    for i in range(2): press('CROSS', hold=8, after=420)
    call('cdrom_command_history_clear'); press('CROSS', hold=8, after=420)
frames(1800); h = call('cdrom_command_history', count=8192)
with open(f'{W}/logs/cd-{mode}.txt', 'w') as f:
    for e in reversed(h['entries']):
        if e['kind'] != 'exec': continue
        b = lambda k: ' '.join(x[2:] for x in e[k])
        f.write(f"f{e['frame']} {e['cmd'][2:]} [{b('params')}] -> [{b('response')}] mode {e['mode'][2:]} at {e['read_msf']} reading {e['reading']} func {e['func']} pc {e['pc']}\n")
c = call('cdrom_state'); say(mode, 'end', {k: c.get(k) for k in ('reading', 'mode', 'filter_file', 'filter_channel', 'read_msf')})
print('ROUTE OK')
