"""Dates du stage recherché par Paul (6 mois à l'étranger, dès septembre ou octobre 2027), FR et EN.

Remplace les anciennes dates (février 2027) venues de Framer, dans Contact et la recherche.
À relancer après chaque recopie depuis Framer, après seo.py :  py tools/stage.py
Le CV en PDF n'est pas concerné.
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXTES = [
    ("Un stage UX/UI dès février 2027", "Un stage de 6 mois à l’étranger"),
    ("A UX/UI internship from February 2027", "A 6-month internship abroad"),
    ("À la recherche d’un stage à partir de février 2027", "À la recherche d’un stage de 6 mois à l’étranger, dès septembre ou octobre 2027"),
    ("Looking for an internship starting February 2027", "Looking for a 6-month internship abroad, starting September or October 2027"),
]
fichiers = glob.glob(os.path.join(ROOT, "_fc", "sites", "*", "*.mjs")) + glob.glob(os.path.join(ROOT, "_fc", "sites", "*", "searchIndex*.json"))
fichiers += [os.path.join(ROOT, p, "index.html") for p in ("contact", os.path.join("en", "contact"))]
for f in fichiers:
    with open(f, encoding="utf-8", newline="") as h: t = avant = h.read()
    for a, b in TEXTES: t = t.replace(a, b)
    # Ligne « À la recherche d'un stage… » sous le bouton Envoyer de Contact : masquée à la demande de Paul (22/12/2026)
    t = re.sub(r"(\.framer-1ym4338 ?\{[^{}]*?display: ?)flex", r"\1none", t)
    if t != avant:
        with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
        print("ok :", os.path.relpath(f, ROOT))
