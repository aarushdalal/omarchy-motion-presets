#!/usr/bin/env python3
import math, shutil, sys, time
preset=sys.argv[1].upper()
sys.stdout.write('\033[?25l')
try:
    for frame in range(1000):
        w,h=shutil.get_terminal_size((80,24)); width=max(10,min(w-8,66))
        lines=['','  O M A R C H Y   /   M O T I O N   L A B','','  '+preset+'  ·  12 SECOND PREVIEW','','  TERMINALS   →   TILING   →   WORKSPACES','','  '+ '─'*width,'','  SIGNAL','']
        for row in range(min(8,max(2,h-19))):
            cells=[' ']*width
            for x in range(width):
                y=int((math.sin(x*.17+frame*.12)+1)*3.45)
                if y==row: cells[x]='●'
            lines.append('  '+''.join(cells))
        lines+=['','  LAUNCH   /   FLOAT   /   RESIZE   /   CLOSE','']
        sys.stdout.write('\033[H\033[2J\033[38;2;125;211;252m'+'\n'.join(lines[:h-1])); sys.stdout.flush(); time.sleep(.1)
finally: sys.stdout.write('\033[?25h')
