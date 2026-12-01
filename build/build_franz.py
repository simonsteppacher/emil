# -*- coding: utf-8 -*-
# Baut den Französisch-Trainer aus franz_template.html + Wortliste. Standard: Emil. Für Johanna: build_franz_johanna.py
import json, os, io, base64, re, sys, importlib
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

EMIL = {
    "name": "Emils", "repo": os.path.dirname(HERE), "data": "vokabeln",
    "ink": (29, 63, 110, 255), "theme": "#1d3f6e",
    "light": None,   # Farbtokens des Templates bleiben (Emil-Blau)
    "tile_sub": "Wörtli aus Dis donc! auf Französisch schreiben",
}

def paper(S=180, fill=(29, 63, 110, 255)):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, S - 1, S - 1), radius=36, fill=fill)
    for x in range(18, S, 36): d.line((x, 0, x, S), fill=(255, 255, 255, 16), width=2)
    for y in range(18, S, 36): d.line((0, y, S, y), fill=(255, 255, 255, 16), width=2)
    return img, d

def icon(ink, txt="Fr"):
    img, d = paper(fill=ink)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 96)
    bb = d.textbbox((0, 0), txt, font=f); w, h = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((180 - w) / 2 - bb[0], (180 - h) / 2 - bb[1] - 6), txt, font=f, fill=(247, 249, 252, 255))
    return img

def b64img(img, size=None):
    if size: img = img.resize((size, size), Image.LANCZOS)
    buf = io.BytesIO(); img.save(buf, "PNG", optimize=True); return base64.b64encode(buf.getvalue()).decode()

def build(cfg):
    LISTS = importlib.import_module(cfg["data"]).LISTS
    n = 0
    for l in LISTS:
        for w in l["words"]:
            assert 2 <= len(w) <= 4 and isinstance(w[0], str) and isinstance(w[1], str), w
            if len(w) >= 3: assert w[2] == "!" or isinstance(w[2], list), w
            if len(w) == 4: assert isinstance(w[2], list) and w[3] == "!", w
            n += 1
    print("Listen:", len(LISTS), "Wörter:", n, [(l["key"], len(l["words"])) for l in LISTS])
    ico = icon(cfg["ink"], cfg.get("icon_text", "Fr"))
    t = open(os.path.join(HERE, "franz_template.html"), encoding="utf-8").read()
    data = json.dumps(LISTS, ensure_ascii=False, separators=(",", ":"))
    assert "__DATA__" in t
    t = t.replace("__DATA__", data).replace("__ICON64__", b64img(ico, 64)).replace("__ICON180__", b64img(ico))
    if cfg["name"] != "Emils":
        t = t.replace("Emils Französisch-Trainer", cfg["name"] + " Französisch-Trainer").replace("Emils Lernseite", cfg["name"] + " Lernseite")
        t = t.replace('content="#1d3f6e"', 'content="%s"' % cfg["theme"])
    if cfg.get("lang") == "en":   # Englisch-Variante: Beschriftungen, Artikel-Erkennung für die Hilfe, nur Apostroph-Taste
        for old, new in [("Französisch-Trainer", "Englisch-Trainer"), ('content="Französisch"', 'content="Englisch"'),
                         ("schreibst es auf Französisch – mit Artikel (le, la, un, une).", "schreibst es auf Englisch – mit Artikel (a, an), wenn einer dasteht."),
                         ('<span id="lbl-fr">Französisch</span>', '<span id="lbl-fr">Englisch</span>'), ('lang="fr"', 'lang="en"'),
                         ('var KEY = "franz";', 'var KEY = "englisch";'), ('"männlich" : "Französisch"', '"männlich" : "Englisch"'),
                         ("(?:le|la|les|un|une|des)\\s+|l'", "(?:a|an|the)\\s+")]:
            assert old in t, old
            t = t.replace(old, new)
        t = re.sub(r'      <button type="button" data-ch="[^\'"]">[^<]*</button>\n', "", t)   # Akzent-Tasten weg, Apostroph bleibt
        assert t.count('data-ch=') == 1
    for k, v in (cfg.get("light") or {}).items():
        t = re.sub(r"(\n  --%s: )[^;]+;" % re.escape(k), lambda m: m.group(1) + v + ";", t, count=1)
    for old, new in (cfg.get("dark") or {}).items():   # Dunkelmodus: Emil-Werte durch die der anderen Lernseite ersetzen
        assert t.count(old) == 2, old
        t = t.replace(old, new)
    out = os.path.join(cfg["repo"], cfg.get("file", "franzoesisch.html"))
    open(out, "w", encoding="utf-8").write(t)
    print(out, len(t.encode("utf-8")), "bytes")
    # Kachel auf der Lernseite ergänzen (falls noch nicht vorhanden)
    ip = os.path.join(cfg["repo"], "index.html")
    idx = open(ip, encoding="utf-8").read()
    fname = cfg.get("file", "franzoesisch.html")
    if ('href="%s"' % fname) not in idx:
        tile = '''    <a class="tile" href="%s">
      <img src="data:image/png;base64,%s" alt="">
      <div><b>%s</b><span>%s</span></div>
      <span class="arrow" aria-hidden="true">›</span>
    </a>
  </nav>''' % (fname, b64img(ico), cfg.get("tile_title", "Französisch-Trainer"), cfg["tile_sub"])
        assert idx.count("  </nav>") == 1
        idx = idx.replace("  </nav>", tile)
        open(ip, "w", encoding="utf-8").write(idx)
        print("index.html: Kachel ergänzt")
    else:
        print("index.html: Kachel schon da")

if __name__ == "__main__":
    build(EMIL)
