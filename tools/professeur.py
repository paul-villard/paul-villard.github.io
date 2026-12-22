"""AppelGame : professeur fictif « Benoît Durand », silhouette à la place de la photo. Relançable.

1. Nom dans le prototype (composant de code Framer)
2. Nom et avatar dans l'image des deux téléphones (seule cette zone est repeinte)
À lancer après build.py et fetch_missing.py :  py tools/professeur.py   (demande Pillow)
"""
import glob, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOM = "Benoît Durand"
ANCIENS = ["Clarence Seguy Houel", "Arnaud Perrillat"]

trouve = False
for f in glob.glob(os.path.join(ROOT, "_fc", "sites", "*", "*.mjs")):
    with open(f, encoding="utf-8", newline="") as h: avant = t = h.read()
    for a in ANCIENS: t = t.replace("children:`%s`" % a, "children:`%s`" % NOM)
    trouve |= "children:`%s`" % NOM in t
    if t != avant:
        with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
        print("ok :", os.path.relpath(f, ROOT))
if not trouve: raise SystemExit("Nom du professeur introuvable dans le prototype")

IMG = os.path.join(ROOT, "_fc", "images", "KpZ5TRnNwKYNxeMfW52Kce1VE8Q.png")
POLICE = os.path.join(ROOT, "_fc", "assets", "syRNPWzAMIrcJ3wIlPIP43KjQs.woff2")  # Inter Bold
X, Y, L, H, E = 640, 240, 320, 58, 8  # zone repeinte (sous l'encoche, au-dessus de « 32 appels »), dessinée 8 fois plus grande
JAUNE = (255, 213, 70)

im = Image.open(IMG)
assert im.size == (1920, 1280), im.size
z = Image.new("RGB", (L * E, H * E), JAUNE); d = ImageDraw.Draw(z)
p = ImageFont.truetype(POLICE, round(23.2 * E))
x, base = (650 - X) * E, (266.2 - Y) * E
for i, c in enumerate(NOM):  # lettres serrées comme dans la maquette
    d.text((x, base), c, font=p, fill=(12, 10, 6), anchor="ls")
    x += p.getlength(NOM[i:i + 2]) - p.getlength(NOM[i + 1:i + 2]) - .05 * 23.2 * E
# même silhouette que dans le prototype (viewBox 64)
R = 25.5; cx, cy = (919.5 - X) * E, (269.5 - Y) * E; r = R * E
masque = Image.new("L", z.size, 0); ImageDraw.Draw(masque).ellipse((cx - r + 1.6 * E, cy - r + 1.6 * E, cx + r - 1.6 * E, cy + r - 1.6 * E), fill=255)
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="white")
s = Image.new("RGB", z.size, (228, 225, 220)); ds = ImageDraw.Draw(s); k = 2 * r / 64
u = lambda a, b: (cx + (a - 32) * k, cy + (b - 32) * k)
ds.ellipse((*u(21, 14), *u(43, 36)), fill=(168, 163, 156))
ds.ellipse((*u(10, 41), *u(54, 82)), fill=(168, 163, 156))
z.paste(s, (0, 0), masque)
z = z.resize((L, H), Image.LANCZOS)
if im.mode == "P": z = z.quantize(palette=im, dither=Image.Dither.NONE)
im.paste(z, (X, Y))
im.save(IMG, optimize=True, dpi=im.info.get("dpi", (72, 72)))
print("ok :", os.path.relpath(IMG, ROOT))
