# -*- coding: utf-8 -*-
# Johannas Französisch-Trainer: gleiches Template, Wortliste vokabeln_johanna.py, Farben von Johannas Lernseite
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_franz import build, HERE

JOHANNA = {
    "name": "Johannas", "repo": os.path.join(os.path.dirname(os.path.dirname(HERE)), "einmaleins"), "data": "vokabeln_johanna",
    "ink": (27, 51, 88, 255), "theme": "#1b3358",
    "light": {"paper": "#f8faf3", "grid": "#d3e3ea", "ink": "#1b3358", "ink-soft": "#5a6d88", "edge": "#b9cbd6", "key-press": "#e4eef3", "primary": "#1b3358"},
    "dark": {
        "--paper: #14243a; --grid: #223650; --ink: #f3f0e4; --ink-soft: #aebbcf;": "--paper: #1c3a33; --grid: #2a4b43; --ink: #f3f0e4; --ink-soft: #b3c4bb;",
        "--surface: #1c3049; --edge: #3b5473; --key: #223a57; --key-press: #2d4a6b;": "--surface: #24463e; --edge: #3f655b; --key: #2a5047; --key-press: #37635a;",
        "--primary: #f3f0e4; --on-primary: #14243a;": "--primary: #f3f0e4; --on-primary: #1c3a33;",
    },
    "tile_sub": "Lernwörter auf Französisch schreiben",
}

ENGLISCH = dict(JOHANNA, data="englisch_johanna", lang="en", file="englisch.html", icon_text="En",
                tile_title="Englisch-Trainer", tile_sub="Lernwörter auf Englisch schreiben")

if __name__ == "__main__":
    build(JOHANNA)
    build(ENGLISCH)
