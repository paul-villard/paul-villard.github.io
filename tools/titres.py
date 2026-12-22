"""Un titre principal (H1) sur les pages qui n'en avaient pas. Relançable.

- /portfolio et les 5 projets, FR et EN : le grand titre passe de H2 à H1 (même classe, donc même apparence)
- /cv, FR et EN : H1 lu par Google et les lecteurs d'écran, invisible à l'écran
Framer reconstruit la page au chargement : le HTML et les modules JS doivent dire la même chose.
À lancer après indexation.py et avant accueil.py :  py tools/titres.py
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRESET = "framer-styles-preset-157lx9s"
PROJETS = {"": ["fishdex", "appel-game", "colorz", "kori", "refonte-de-couvertures"],
           "en/": ["fishdex", "appel-game", "colorz", "kori", "cover-redesign"]}
CV = {"": "CV de Paul Villard", "en/": "Paul Villard’s CV"}

def lire(f):
    with open(f, encoding="utf-8", newline="") as h: return h.read()

def ecrire(f, avant, t):
    if t != avant:
        with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
        print("ok :", os.path.relpath(f, ROOT))

# 1. modules JS : (avant, après), chacun doit être trouvé quelque part
H2, H1 = "`h2`,{className:`%s`" % PRESET, "`h1`,{className:`%s`" % PRESET
SUITE = ',"data-styles-preset":`zdGnSmc2f`,dir:`auto`,children:`'
A = "/*#__PURE__*/ d(`a`,{href:w||void 0,download:T"
BARRE = "style:{display:`flex`,justifyContent:`flex-end`,flexShrink:0},children:"
TITRE_CV = ("/*#__PURE__*/ d(`h1`,{style:{position:`absolute`,width:1,height:1,margin:0,overflow:`hidden`,clipPath:`inset(50%%)`},"
            "children:C?`%s`:`%s`})" % (CV["en/"], CV[""]))
FIN = "children:/*#__PURE__*/ d(B,{})})})"
JS = [(H2 + SUITE + x, H1 + SUITE + x) for x in ("Gamma`", "Plongez au cœur", "Dive into a selection")]
JS += [(BARRE + A, BARRE + "[" + TITRE_CV + "," + A), (FIN, FIN[:-2] + "]})")]
vus = set()
for f in glob.glob(os.path.join(ROOT, "_fc", "sites", "*", "*.mjs")):
    t = avant = lire(f)
    for i, (a, b) in enumerate(JS):
        t = t.replace(a, b)
        if b in t: vus.add(i)
    ecrire(f, avant, t)
manque = [JS[i][0][-60:] for i in range(len(JS)) if i not in vus]

# 2. pages HTML
STYLE = "position:absolute;width:1px;height:1px;margin:0;overflow:hidden;clip-path:inset(50%)"
for langue, projets in PROJETS.items():
    for p in ["portfolio"] + ["portfolio/" + x for x in projets]:
        f = os.path.join(ROOT, *(langue + p).split("/"), "index.html")
        t = avant = lire(f)
        if "<h1" not in t:
            t = re.sub(r'<h2( class="framer-text %s".*?)</h2>' % PRESET, r"<h1\1</h1>", t, count=1, flags=re.S)
        if t.count("<h1") != 1: manque.append(langue + p)
        ecrire(f, avant, t)
    f = os.path.join(ROOT, *(langue + "cv").split("/"), "index.html")
    t = avant = lire(f)
    barre = '<div style="display:flex;justify-content:flex-end;flex-shrink:0">'
    if "<h1" not in t:
        t = t.replace(barre, '%s<h1 style="%s">%s</h1>' % (barre, STYLE, CV[langue]), 1)
    if t.count("<h1") != 1: manque.append(langue + "cv")
    ecrire(f, avant, t)

if manque: print("ATTENTION, introuvable (le code Framer a changé) :", ", ".join(manque))
