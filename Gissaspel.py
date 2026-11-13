
'''
FILNAMN.PY: Beskrivning av fil/program

__author__  = "Anne Onym"
__version__ = "1.0.0"
__email__   = "osvaldo.pereztorres@elev.ga.dbgy.se"
'''
PURPLE = '\033[95m'
BLUE = '\033[94m'
CYAN = '\033[96m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
DEFAULT = '\033[0m'
BOLD = '\033[1m'
UNDERLINE = '\033[4m'

import random
print(f"{BLUE}Välkommen till gissa talet!{DEFAULT}")
forsok = 7
tal = random.randint(1, 100)
gissning = 0

while forsok > 0 and gissning != tal:
    gissning = int(input("Gissa ett tal (1-100): "))
    forsok = forsok - 1

if gissning == tal:
    print(f"{GREEN}Rätt gissat!{DEFAULT}")
elif gissning < tal:
    print(f"{RED}För lågt!{DEFAULT}")
else:
    print(f"{RED}För högt!{DEFAULT}")

if forsok == 0 and gissning != tal:
    print(f"{RED}Slut på försök! Talet var {tal}.{DEFAULT}")




