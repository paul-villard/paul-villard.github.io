"""Textes et études de cas ajoutés aux pages projet (sans passer par Framer).

- tools/projets.json : textes du CMS à remplacer, [début de l'ancien texte, nouveau texte],
  en commençant par la présentation du projet
- tools/etudes/<projet>.<fr|en>.html : sections ajoutées à la page du projet
- tools/etudes.css, tools/etudes.js : style et mise en place de ces sections
Images : _pv/img/. À lancer en dernier, après seo.py :  py tools/projets.py
Relançable sans risque : les anciens textes sont lus dans les fichiers .framercms, jamais modifiés.
"""
import glob, hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lire(p):
    with open(os.path.join(ROOT, p), encoding="utf-8", newline="") as f: return f.read()
def ecrire(p, t):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f: f.write(t)

# Toutes les chaînes du CMS : type 0x0c, longueur sur 4 octets, texte
chaines = []
for f in glob.glob(os.path.join(ROOT, "_fc", "cms", "**", "*chunk*.framercms"), recursive=True):
    b = open(f, "rb").read()
    for m in re.finditer(rb"\x0c(?=\x00\x00)", b):
        n = int.from_bytes(b[m.end():m.end() + 4], "big")
        try: chaines.append(b[m.end() + 4:m.end() + 4 + n].decode("utf-8"))
        except UnicodeDecodeError: pass

textes = {}
for projet, langues in json.loads(lire("tools/projets.json")).items():
    for langue, paires in langues.items():
        page = ("en/" if langue == "en" else "") + "portfolio/%s/index.html" % projet
        h, ancre, copies = lire(page), None, 99
        for debut, nouveau in paires:
            vieux = sorted({c for c in chaines if c.startswith(debut)})
            if len(vieux) != 1: sys.exit("%s : %d textes trouvés pour « %s »" % (page, len(vieux), debut))
            # Texte partagé par plusieurs projets : remplacé seulement juste après la présentation de celui-ci
            textes[vieux[0]] = [nouveau, ancre if chaines.count(vieux[0]) > copies else None]
            if ancre is None: ancre, copies = vieux[0], chaines.count(vieux[0])
            if vieux[0] not in h and nouveau not in h: sys.exit("%s : texte absent « %s »" % (page, debut))
            h = h.replace(vieux[0], nouveau)
        ecrire(page, h)

etudes = {os.path.basename(f)[:-5]: open(f, encoding="utf-8").read()
          for f in sorted(glob.glob(os.path.join(ROOT, "tools", "etudes", "*.html")))}
js = lire("tools/etudes.js")
for cle, v in (("__TEXTES__", textes), ("__ETUDES__", etudes), ("__CSS__", lire("tools/etudes.css"))):
    js = js.replace(cle, json.dumps(v, ensure_ascii=False))
ecrire("_pv/projets.js", js)

balise = '<script id="pv-projets" src="/_pv/projets.js?v=%s"></script>' % hashlib.md5(js.encode()).hexdigest()[:8]
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + [os.path.join(ROOT, "404.html")]:
    t = re.sub(r'<script id="pv-projets"[^>]*></script>', "", lire(f))
    ecrire(f, t.replace("</head>", balise + "</head>", 1))

# Le module CMS passe chaque texte lu par pvTexte()
n = 0
for f in glob.glob(os.path.join(ROOT, "_fc", "sites", "**", "*.mjs"), recursive=True):
    t = lire(f)
    if "readString(){" not in t: continue
    if "globalThis.pvTexte" not in t:
        t, k = re.subn(r'return (e\.textDecoder\.decode\(n\)(?:\.split\([^{}]*?\)\.join\("[^"]*"\))?)\}readJson',
                       r'let q=\1;return globalThis.pvTexte?globalThis.pvTexte(q):q}readJson', t)
        if not k: continue
        ecrire(f, t)
    n += 1
if not n: sys.exit("Module CMS introuvable")
print("ok :", len(textes), "textes,", len(etudes), "études,", n, "module CMS")
