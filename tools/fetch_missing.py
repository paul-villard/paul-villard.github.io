"""Rapatrie les médias appelés seulement par nom de fichier dans les composants de code.

Certains composants de code Framer (prototypes AppelGame, FishDex...) écrivent
leurs images sous la forme  base = ".../images/"  puis  base + "abc.png".
crawl.py ne voit que des URL complètes : ces fichiers lui échappent.
Ce script parcourt le site généré (HTML + modules de _fc/), repère les noms de
médias, et télécharge depuis framerusercontent.com ceux qui manquent dans
_fc/images/ ou _fc/assets/.

À lancer après build.py :  python3 tools/fetch_missing.py
"""
import os, re, glob, urllib.request, concurrent.futures as cf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FC = "https://framerusercontent.com"
EXT = r"png|jpe?g|webp|gif|svg|avif|mp4|webm|mov|wav|mp3|m4a|ogg|woff2?|ttf|otf|glb|gltf|pdf"
NAME = re.compile(r'''["'`/]([A-Za-z0-9_\-]{12,}\.(?:%s))(?=["'`?#])''' % EXT, re.I)
DIRS = ("images", "assets")

names = set()
files = glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
files += [f for f in glob.glob(os.path.join(ROOT, "_fc", "**", "*"), recursive=True)
          if f.endswith((".mjs", ".js", ".json", ".css"))]
for f in files:
    if os.sep + ".cache" + os.sep in f or os.sep + ".git" + os.sep in f:
        continue
    names.update(m.group(1) for m in NAME.finditer(open(f, encoding="utf-8", errors="ignore").read()))

def present(n):
    return any(os.path.exists(os.path.join(ROOT, "_fc", d, n)) for d in DIRS)

def fetch(n):
    for d in DIRS:
        try:
            req = urllib.request.Request(f"{FC}/{d}/{n}", headers={"User-Agent": "Mozilla/5.0"})
            b = urllib.request.urlopen(req, timeout=60).read()
        except Exception:
            continue
        out = os.path.join(ROOT, "_fc", d, n)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "wb").write(b)
        return n, d
    return n, None

missing = sorted(n for n in names if not present(n))
print(f"{len(names)} noms de médias trouvés, {len(missing)} absents de _fc/")
with cf.ThreadPoolExecutor(8) as ex:
    for n, d in ex.map(fetch, missing):
        print(("OK   _fc/%s/" % d if d else "ABSENT aussi chez Framer : ") + n)
