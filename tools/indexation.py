"""Adresses données à Google avec la barre finale (/portfolio/ et pas /portfolio). Relançable.

GitHub Pages redirige /portfolio vers /portfolio/ : sans ça, le sitemap, les adresses canoniques
et les versions FR/EN pointent toutes vers des redirections.
À lancer après seo.py et avant accueil.py :  py tools/indexation.py
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = r"https://paul-villard\.github\.io/"
def barre(m):
    chemin = m[2]
    # on ne touche qu'aux pages qui existent vraiment comme dossier
    return m[1] + (chemin + "/" if os.path.isfile(os.path.join(ROOT, *chemin.split("/"), "index.html")) else chemin) + m[3]
# Framer réécrit ces adresses sans la barre après le chargement : ce script la remet
GARDE = ('<script id="pv-canon">(function(){function f(){document.querySelectorAll("link[rel=canonical],link[rel=alternate][hreflang]").forEach(function(l){'
         'var h=l.getAttribute("href")||"";if(/^https?:\\/\\/[^\\/]+\\/[\\w\\/-]*[\\w-]$/.test(h))l.setAttribute("href",h+"/")})}f();'
         'new MutationObserver(f).observe(document.head,{subtree:true,childList:true,attributes:true,attributeFilter:["href"]})})()</script>')
URL = "(" + B + r")([\w/-]*\w)(%s)"
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + glob.glob(os.path.join(ROOT, "sitemap_*.xml")):
    with open(f, encoding="utf-8", newline="") as h: t = avant = h.read()
    if f.endswith(".xml"): t = re.sub(URL % r"[<\"]", barre, t)
    else: t = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>|<meta property="og:url"[^>]*>', lambda m: re.sub(URL % '"', barre, m[0]), t)
    if not f.endswith(".xml") and "framer-e3v91k-container" in t:  # pas l'accueil, sorti de Framer
        t = re.sub(r'<script id="pv-canon">.*?</script>', "", t, flags=re.S).replace("</head>", GARDE + "</head>", 1)
    if t != avant:
        with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
        print("ok :", os.path.relpath(f, ROOT))
