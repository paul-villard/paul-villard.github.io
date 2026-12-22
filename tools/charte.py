"""Charte graphique (décisions de Paul du 22/12/2026) sur les pages Framer.

- ni vrai blanc ni vrai noir : noir #0c0e13 et blanc #f1f2f5, teintés vers l'encre de l'avatar
- rouge #d63d22 et turquoise #29c2dd retirés, Open Sauce Two retirée
Polices de titre, graisse 600 et arrondis de 26 px : tools/accueil/entete.css. Accueil : tools/accueil/style.css.
À lancer après accueil.py :  py tools/charte.py   (relançable sans risque)
"""
import glob, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOIR, BLANC = "#0c0e13", "#f1f2f5"
FOND, TEXTE = "62d5ebd4-5867-40fc-ba4d-ed46a167a079", "5fde730a-8086-4528-a317-d71b3bf4efde"
VOILE, CARTE, INUTILE = "Kk1NthT19", "OKttsR3a0", "r3IA9qf_q"
REGLES = [(r"(--token-(?:%s|%s):)#fff(?=[;}])" % (FOND, TEXTE), r"\g<1>" + BLANC),
          (r"(--token-(?:%s|%s):)#000(?=[;}])" % (FOND, TEXTE), r"\g<1>" + NOIR),
          (r"(--token-%s:)#efefef8c" % VOILE, r"\g<1>#0000"),
          (r"(--token-%s:)#181818" % CARTE, r"\g<1>#181b22"), (r"(--token-%s:)#e5e5e5" % CARTE, r"\g<1>#e2e4ea"),
          (r"--token-%s:#[0-9a-f]+;?" % INUTILE, ""),
          (r'@font-face ?\{(?:(?!\}).)*?font-family: ?"Open Sauce Two"(?:(?!\}).)*\}', "")]
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + [os.path.join(ROOT, "404.html")]:
    rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
    if rel in ("index.html", "en/index.html") or rel.startswith("."): continue
    with open(f, encoding="utf-8", newline="") as h: t = h.read()
    for a, b in REGLES: t = re.sub(a, b, t, flags=re.S)
    assert BLANC in t and NOIR in t and INUTILE not in t, "couleurs Framer changées : " + rel
    with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
print("ok : charte")
