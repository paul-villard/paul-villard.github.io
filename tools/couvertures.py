"""Image de chaque projet (carte de /portfolio et haut de la page projet) : même couleur unie et même visuel que l'accueil.

Couleurs et visuels lus dans tools/accueil.py et _pv/accueil/ ; remplace 5 images de _fc/images/ sans changer leur nom
(les pages Framer les appellent par ce nom). À lancer après build.py, avant corrections.py :  py tools/couvertures.py
"""
import ast, os, re
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
FICHIERS = {
    "fishdex": "p7D5EnLTWGkJw6GBqyL5TmBQqs.png", "appelgame": "R0prXxlNnr5buBNi5Ag28m2CMrg.png",
    "colorz": "ybWaHLwW6GnwTdTe6ZM9UkVbwiM.png", "kori": "DHPTdfHEZBM0S5EImqZMfPJc.png",
    "couvertures": "0uovT4SEhCGGxubBrCOWUPTgBHQ.jpg",
}
# largeur du visuel et ligne de départ, en part de l'image : marges prévues pour les recadrages (carte large, carte carrée, mobile)
FORMES = {"tel": (.335, .25), "mac": (.78, .335), "livre": (.34, .25)}
L, H = 1920, 1280
projets = ast.literal_eval(re.search(r"^PROJETS = (\[.*?^\])", open(P("tools", "accueil.py"), encoding="utf-8").read(), re.S | re.M)[1])

for p in projets:
    nom, forme, fond = p[2], p[3], p[4]
    part, haut = FORMES[forme]
    # la couverture du livre existe en plus grand dans le projet
    v = Image.open(P("_fc", "images", "LzOgnKSAasRLLrhnoTBig880qA.jpg") if forme == "livre" else P("_pv", "accueil", nom + ".webp")).convert("RGBA")
    l = round(L * part); v = v.resize((l, round(v.height * l / v.width)), Image.LANCZOS)
    x, y = (L - l) // 2, round(H * haut)
    toile = Image.new("RGBA", (L, H), fond)
    ombre = Image.new("L", (L, H), 0); ombre.paste(v.getchannel("A").point(lambda a: a * 3 // 10), (x, y + 26))
    toile.paste((0, 0, 0, 255), (0, 0), ombre.filter(ImageFilter.GaussianBlur(26)))
    toile.alpha_composite(v, (x, y)) if y + v.height <= H else toile.alpha_composite(v.crop((0, 0, l, H - y)), (x, y))
    f = P("_fc", "images", FICHIERS[nom]); toile = toile.convert("RGB")
    toile.save(f, quality=93, subsampling=0) if f.endswith(".jpg") else toile.save(f, optimize=True)
    print("ok :", nom, os.path.getsize(f) // 1024, "Ko")
