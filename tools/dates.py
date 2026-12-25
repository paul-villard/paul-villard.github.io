"""Date de dernière modification (lastmod) de chaque page dans les sitemaps, d'après Git.

Une page modifiée mais pas encore enregistrée dans Git prend la date du jour.
À lancer après charte.py, juste avant le commit :  python3 tools/dates.py   (relançable)
"""
import datetime, glob, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def git(*a): return subprocess.check_output(["git", "-C", ROOT, *a], text=True).strip()
def date(chemin):
    f = chemin + "index.html"
    return datetime.date.today().isoformat() if git("status", "--porcelain", "--", f) else git("log", "-1", "--format=%cs", "--", f)

for s in glob.glob(os.path.join(ROOT, "sitemap_*.xml")):
    with open(s, encoding="utf-8", newline="") as h: t = h.read()
    t = re.sub(r"<lastmod>.*?</lastmod>", "", t)
    t = re.sub(r"(<loc>https://paul-villard\.github\.io/([^<]*)</loc>)", lambda m: m[1] + "<lastmod>" + date(m[2]) + "</lastmod>", t)
    with open(s, "w", encoding="utf-8", newline="") as h: h.write(t)
    print("ok :", os.path.basename(s))
