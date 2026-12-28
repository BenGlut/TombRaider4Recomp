"""level.py: from the start of the program to Angkor Wat with Lara free to move (New Game, the opening scene runs by itself). USA disc."""
from steps import *
def to_angkor():
    call('turbo', enabled=1); frames(3600); shot('title')
    press('CROSS', hold=8, after=30); frames(7200); call('turbo', enabled=0); frames(120); shot('level')
def from_save():
    """From the start of the program to Angkor Wat by Load Game: the card holds the save of tools/run/angkor.py. The level's ambience plays."""
    call('turbo', enabled=1); frames(3600); shot('title'); call('turbo', enabled=0)
    press('DOWN', hold=8, after=90)
    press('CROSS', hold=8, after=300)
    for i in range(3): press('CROSS', hold=8, after=420)
    frames(1200); shot('loaded')
# what a player does when trying the controls: run, turn, step, jump, look, draw the pistols and fire. No SELECT and no START.
MOVES = [('UP', 90), ('LEFT', 40), ('UP+CROSS', 30), ('RIGHT', 40), ('UP', 60), ('DOWN', 30), ('SQUARE', 40), ('LEFT', 70), ('CROSS', 20),
         ('UP+SQUARE', 45), ('RIGHT', 70), ('TRIANGLE', 8), ('CROSS', 90), ('TRIANGLE', 8), ('L1', 30), ('UP+RIGHT', 60)]
