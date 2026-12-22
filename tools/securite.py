"""Sécurité et vie privée (22/12/2026), absentes de Framer. Relançable.

1. Téléphone retiré du pied de page et de l'index de recherche (il reste dans les CV PDF)
2. Lecteur PDF de la page CV : pdf.js 4.10.38 hébergé ici (_pv/pdfjs/), au lieu de la 3.11.174 (CVE-2024-4367) d'un site externe
3. Anti-spam du formulaire : remet la dernière version de tools/formhook.js dans chaque page
À lancer après corrections.py et avant accueil.py :  py tools/securite.py
"""
import glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf"
NUMERO = re.compile(r"80\D{0,3}47\D{0,3}78\D{0,3}60")
HOOK = "<script>" + open(os.path.join(ROOT, "tools", "formhook.js"), encoding="utf-8").read().strip() + "</script>"
# bloc « Téléphone » du pied de page, dans le code et dans le HTML pré-rendu : à retirer des deux côtés
BLOC_JS = re.compile(r"/\*#__PURE__\*/ p\(_\.div,\{className:`framer-15d5apy`(?:(?!framer-1e4jvv2).)*?80 47 78 60`\}\)\}\)\}\)\]\}\),", re.S)
BLOC_HTML = re.compile(r'<div class="framer-15d5apy"(?:(?!framer-1e4jvv2).)*?80 47 78 60</p></div><div class="framer-psgzo3"[^>]*></div></a><!--/\$--></div></div>', re.S)
CHARGEUR = re.compile(r"e\.__cvvLoading\|\|=new Promise\(\(t,n\)=>\{let r=document\.createElement\(`script`\);.*?document\.head\.appendChild\(r\)\}\)")

fichiers = [f for m in ("*.html", "**/index.html", "_fc/sites/*/*.mjs", "_fc/sites/*/searchIndex*.json")
            for f in glob.glob(os.path.join(ROOT, m), recursive=True)]
reste, pdf = [], False
for f in sorted(set(fichiers)):
    with open(f, encoding="utf-8", newline="") as h: t = avant = h.read()
    t = BLOC_JS.sub("", BLOC_HTML.sub("", t)).replace('"Téléphone","(+33) 7 80 47 78 60",', "").replace('"Phone","(+33) 7 80 47 78 60",', "")
    t = t.replace("`(+33) 7 80 47 78 60`", "``")  # traduction anglaise, plus affichée
    if f.endswith(".html"):
        t = re.sub(r"<script>\(function\(\)\{var of=window\.fetch.*?</script>", lambda _: HOOK, t, flags=re.S)
    if CDN in t:
        t = t.replace(CDN + ".min.js", "/_pv/pdfjs/pdf.min.mjs").replace(CDN + ".worker.min.js", "/_pv/pdfjs/pdf.worker.min.mjs")
        t = CHARGEUR.sub("e.__cvvLoading||=import(I).then(t=>(t.GlobalWorkerOptions.workerSrc=L,t))", t)
        t = t.replace("n.renderTextLayer({textContentSource:e,container:m,viewport:a,textDivs:[]})", "new n.TextLayer({textContentSource:e,container:m,viewport:a}).render()")
    if "/_pv/pdfjs/pdf.min.mjs" in t and "import(I)" in t and "new n.TextLayer(" in t: pdf = True
    if NUMERO.search(t): reste.append(os.path.relpath(f, ROOT))
    if t != avant:
        with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
        print("ok :", os.path.relpath(f, ROOT))
if reste: print("ATTENTION, téléphone encore présent :", ", ".join(reste))
if not pdf: print("ATTENTION, lecteur PDF introuvable (le code Framer a changé)")
