import curses
import random
import time

DIMENSIUNE = 25


def joc(ecran):
    ecran.keypad(True)
    ecran.nodelay(True) #pentru directia continua a sarpelui

    x = random.randrange(DIMENSIUNE)
    y = random.randrange(DIMENSIUNE)
    mar_x = random.randrange(DIMENSIUNE)
    mar_y = random.randrange(DIMENSIUNE)
    dx, dy = 0, 0
    comanda = ""

    directii = {
        ord("w"): (0, -1), curses.KEY_UP: (0, -1),
        ord("s"): (0, 1), curses.KEY_DOWN: (0, 1),
        ord("a"): (-1, 0), curses.KEY_LEFT: (-1, 0),
        ord("d"): (1, 0), curses.KEY_RIGHT: (1, 0),
    }

    while True:
        tasta = ecran.getch()
        if tasta in directii:
            dx, dy = directii[tasta]
            comanda = ""
        elif tasta in (10, 13, curses.KEY_ENTER):
            if comanda == "exit":
                break
            comanda = ""
        elif ord("a") <= tasta <= ord("z"):
            comanda = (comanda + chr(tasta))[-4:]

        x += dx
        y += dy

        ecran.erase()
        randuri, coloane = ecran.getmaxyx()
        if randuri >= 27 and coloane >= 26:
            for rand in range(DIMENSIUNE):
                ecran.addstr(rand, 0, "." * DIMENSIUNE)
            ecran.addch(mar_y, mar_x, "*")
            if 0 <= x < DIMENSIUNE and 0 <= y < DIMENSIUNE:
                ecran.addch(y, x, "O")
            ecran.addstr(25, 0, "WASD / sageti | exit+Enter")
        else:
            ecran.addnstr(0, 0, "Mareste terminalul.", coloane - 1)
        ecran.refresh()
        time.sleep(0.1)


if __name__ == "__main__":
    curses.wrapper(joc)
