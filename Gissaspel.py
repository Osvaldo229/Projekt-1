
'''
FILNAMN.PY: Beskrivning av fil/program

__author__  = "Osvaldo Perez Torres"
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

print(f"{GREEN}Välkommen till gissa talet!{DEFAULT}")

spela_igen = "J"

while spela_igen.upper() == "J":
    försök = 7
    tal = random.randint(1, 100)
    gissning = 0

    while försök > 0 and gissning != tal:
        try:
            gissning = int(input("Gissa ett tal (1-100): "))
        except ValueError:
            print(f"{RED}Endast siffror!{DEFAULT}")
            continue

        försök = försök - 1

        if gissning == tal:
            print(f"{GREEN}Rätt gissat, bra jobbat!{DEFAULT}")
        elif gissning < tal:
            print(f"{RED}Fel! För lågt!{DEFAULT}")
        else:
            print(f"{RED}Fel! För högt!{DEFAULT}")

        print(f"{YELLOW}Du har {försök} försök kvar.{DEFAULT}")

    if försök == 0 and gissning != tal:
        print(f"{RED}Slut på försök! Talet var {tal}.{DEFAULT}")

    spela_igen = input(f"{CYAN}Vill du spela igen? (J/N): ")