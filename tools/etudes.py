"""Blocs ajoutés aux pages projet, sans passer par Framer.

- tools/etudes/<projet>.<fr|en>.html : bloc à ajouter (data-apres = nom du bloc Framer qui précède)
- tools/etudes.css, tools/etudes.js : style et mise en place
À lancer en dernier, après seo.py :  py tools/etudes.py   (relançable sans risque)
"""
import glob, hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lire(p):
    with open(os.path.join(ROOT, p), encoding="utf-8", newline="") as f: return f.read()
def ecrire(p, t):
    os.makedirs(os.path.dirname(os.path.join(ROOT, p)), exist_ok=True)
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f: f.write(t)

etudes = {os.path.basename(f)[:-5]: lire(f) for f in sorted(glob.glob(os.path.join(ROOT, "tools", "etudes", "*.html")))}
js = lire("tools/etudes.js")
for cle, v in (("__ETUDES__", etudes), ("__CSS__", lire("tools/etudes.css"))):
    js = js.replace(cle, json.dumps(v, ensure_ascii=False))
ecrire("_pv/etudes.js", js)
balise = '<script id="pv-etudes" src="/_pv/etudes.js?v=%s"></script>' % hashlib.md5(js.encode()).hexdigest()[:8]
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + [os.path.join(ROOT, "404.html")]:
    t = re.sub(r'<script id="pv-etudes"[^>]*></script>', "", lire(f))
    ecrire(f, t.replace("</head>", balise + "</head>", 1))
print("ok :", ", ".join(etudes))
