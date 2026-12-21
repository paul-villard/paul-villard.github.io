"""Titres et descriptions Google propres à chaque page (tools/seo.json).

Framer donne la même description à toutes les pages : ce script la remplace,
dans le HTML, par celle de seo.json (titre, description, Open Graph, Twitter).
À lancer après build.py et fetch_missing.py :  python3 tools/seo.py
Une valeur null dans seo.json = garder celle de Framer.
"""
import os, json, re, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, "tools", "seo.json"), encoding="utf-8"))

def sub(t, pattern, value):
    v = html.escape(value, quote=True)
    return re.sub(pattern, lambda m: m.group(1) + v + m.group(2), t)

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
