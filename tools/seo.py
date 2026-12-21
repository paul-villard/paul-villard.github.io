"""Titres et descriptions Google propres à chaque page (tools/seo.json).

Framer donne la même description à toutes les pages : ce script la remplace,
dans le HTML, par celle de seo.json (titre, description, Open Graph, Twitter).
À lancer après build.py et fetch_missing.py :  python3 tools/seo.py
Une valeur null dans seo.json = garder celle de Framer.
"""
import os, json, re, html, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "tools", "seo.json"), encoding="utf-8"))

def sub(t, pattern, value):
    v = html.escape(value, quote=True)
    return re.sub(pattern, lambda m: m.group(1) + v + m.group(2), t)

# Validation Google Search Console (propriété https://paul-villard.github.io/)
GSC = '<meta name="google-site-verification" content="kMXiFEaLZYNerGIcwHZC3B6uSl5N-KWZ3bbo74lgPMk">'

# Le routeur Framer réécrit document.title après le chargement (et à chaque
# navigation) : un petit script remet le titre de seo.json pour la page affichée.
titles = {"/" + p: v[0] for p, v in data.items() if v[0]}
GUARD = ('<script id="pv-seo">(function(){var T=%s;function f(){var p=location.pathname.replace(/\\/+$/,"")||"/";'
         'var t=T[p];if(t&&document.title!==t)document.title=t}f();new MutationObserver(f).observe(document.head,'
         '{subtree:true,childList:true,characterData:true})})()</script>') % json.dumps(titles, ensure_ascii=False)

for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + [os.path.join(ROOT, "404.html")]:
    if os.sep + ".git" + os.sep in f:
        continue
    t = open(f, encoding="utf-8").read()
    t = re.sub(r'<script id="pv-seo">.*?</script>', '', t, flags=re.S)
    t = re.sub(r'<meta name="google-site-verification"[^>]*>', '', t)
    t = t.replace("</head>", GSC + "</head>", 1)
    t = t.replace("</head>", GUARD + "</head>", 1)
    open(f, "w", encoding="utf-8", newline="").write(t)

for page, (title, desc) in data.items():
    path = os.path.join(ROOT, page, "index.html")
    t = open(path, encoding="utf-8").read()
    if title:
        t = sub(t, r'(<title>)[^<]*(</title>)', title)
        t = sub(t, r'(<meta property="og:title" content=")[^"]*(")', title)
        t = sub(t, r'(<meta name="twitter:title" content=")[^"]*(")', title)
    if desc:
        for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            t = sub(t, r'(<meta ' + attr + r' content=")[^"]*(")', desc)
    open(path, "w", encoding="utf-8", newline="").write(t)
    print("ok", page)
