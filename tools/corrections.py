"""Petites corrections de l'audit du 21/12/2026, absentes de Framer. Relançable.

1. « Prev / Next » → « Précédent / Suivant » sur les pages françaises
2. « Appel Game » → « AppelGame » (les .framercms ne changent pas : corrigé à la lecture)
3. Petits textes gris plus foncés en mode clair (opacité 60 % au lieu de 50 %, contraste > 4,5)
4. Descriptions des images, FR et EN (tools/alts.json)
5. « Resume » → « CV » en anglais (menu, titres, bouton, nom du PDF)
6. Accueil : sans le grand nom animé ni le flou, toutes les cartes visibles à l'écran, footer du site en bas
À lancer après etudes.py et stage.py :  py tools/corrections.py
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALTS = json.load(open(os.path.join(ROOT, "tools", "alts.json"), encoding="utf-8"))
GRIS = "--token-46fcdfa9-54c0-493b-b93f-fa8d2ec6c393:#000000"
vus = set()

CV = [("children:`Resume`", "children:`CV`"), ("h=`Contact me`,g=`Resume`", "h=`Contact me`,g=`CV`"), (">Resume</", ">CV</"),
      ("Resume – Paul Villard", "CV – Paul Villard"), ("Resume of Paul", "CV of Paul"), ("Download resume", "Download CV"),
      ("Loading resume", "Loading CV"), ("Resume-Paul-Villard.pdf", "CV-Paul-Villard-EN.pdf")]

def cv(t):
    for a, b in CV: t = t.replace(a, b)
    return t

def lire(f):
    with open(f, encoding="utf-8", newline="") as h: return h.read()

def ecrire(f, avant, t):
    if t != avant:
        with open(f, "w", encoding="utf-8", newline="") as h: h.write(t)
        print("ok :", os.path.relpath(f, ROOT))

for f in glob.glob(os.path.join(ROOT, "_fc", "sites", "*", "searchIndex*.json")):
    t = lire(f); ecrire(f, t, t.replace("Appel Game", "AppelGame"))

ALT_JS = ('<script id="pv-alts">(function(){var A=%s;function f(){var l=/^\\/en(\\/|$)/.test(location.pathname)?1:0;'
          'document.querySelectorAll("img").forEach(function(i){var a=A[(i.getAttribute("src")||"").split("?")[0].split("/").pop()];'
          'if(a&&i.alt!==a[l])i.alt=a[l]})}var w=0;new MutationObserver(function(){if(!w)w=setTimeout(function(){w=0;f()},200)})'
          '.observe(document.documentElement,{childList:true,subtree:true})})()</script>') % json.dumps(ALTS, ensure_ascii=False)

# Libellés gris (catégories, Contexte / Rôle / Année, pied de page, Contact) : classes Framer
LIBELLES = "1ifuqz2 vd7zt9 2c55ot 12el1yk 66v3os clst47 102nl4v 128jbnb hcdcux 53qz6x 1yep1ik 9k8039 1wufqdg".split()
GRIS_CSS = '<style id="pv-gris">body[framestack-theme="light"] :is(%s,main span[style*="opacity:0.5"],main span[style*="opacity: 0.5"]){opacity:.6!important}</style>' % ",".join(".framer-" + c for c in LIBELLES)

# Accueil : le <h1> reste lisible par Google et les lecteurs d'écran, mais n'est plus affiché
CARTES_CSS = ('<style id="pv-cartes">.framer-CO15j.framer-b3980a,.framer-0nY17.framer-1f6n96l{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}'
              '.framer-GHobm .framer-1f9w7vf,.framer-jUecO .framer-x3nxqr{position:absolute!important;inset:0 auto auto 0!important;width:1px!important;height:1px!important;min-height:0!important;overflow:hidden!important;clip-path:inset(50%)}'
              '.framer-GHobm .framer-1f9w7vf>:not(.framer-1z0v65l){display:none!important}'
              '.framer-GHobm .framer-1nw48ne{padding:0!important}'
              '.framer-jUecO .framer-k6grlf{height:100vh;height:100svh;min-height:560px}'
              '.pv-footer{position:relative;z-index:1;box-sizing:border-box;flex:none;width:100%;max-width:1920px;padding:0 16px 32px}.pv-footer>*{width:100%}'
              '@media(max-width:699.98px){.framer-jUecO .framer-k6grlf{min-height:600px}'
              '.framer-GHobm.framer-v-1iu01wn.framer-1wwcqpk{height:100vh!important;height:100svh!important;min-height:600px!important}.framer-GHobm .framer-1nw48ne{padding:64px 0 16px!important}}</style>')

# Footer des autres pages, ajouté à l'accueil après le chargement (rien à changer dans le HTML pré-rendu).
# « import * » : si le navigateur garde l'ancien toplevel-deps en cache, l'accueil marche quand même, sans footer.
FOOTER_JS = ('import*as PvT from"./toplevel-deps.Dwi_qHdb.mjs";function PvFooter({b:e}){let[t,n]=y(!1);return v(()=>{n(!0)},[]),'
             't&&PvT.pvFooter?g(`div`,{className:`pv-footer`,children:g(I,{nodeId:`pvFooter`,scopeId:`augiA20Il`,children:g(PvT.pvFooter,{id:`pvFooter`,layoutId:`pvFooter`,'
             'height:`100%`,width:`100%`,style:{width:`100%`},variant:e===`cfM_Rn_la`?`ACAaVL2nb`:e===`VfeplGuEh`?`svLnPo3hw`:`nRHU81AjM`})})}):null}')
FIN_MAIN = "zS6lIL7vu:`https://canva.link/j1q0w8wemmijzmt`})})})})})]}),"

def accueil(t):
    if "Ee as _," in t and "`framer-XA6g9`" in t:
        if "ut as pvFooterInit" not in t: t = t.replace("export{Ee as _", "export{q as pvFooter,ut as pvFooterInit,Ee as _", 1)
        vus.add("footer")
    if FIN_MAIN in t and "framer-k6grlf`" in t:
        if "PvFooter" not in t:
            t = t.replace(FIN_MAIN, FIN_MAIN + "g(PvFooter,{b:x}),", 1)
            t = t.replace("jr(),ve(),Se(),Ir(),Ae(),Lr=N(ye)", "jr(),ve(),PvT.pvFooterInit?.(),Se(),Ir(),Ae(),Lr=N(ye)", 1)
            t = FOOTER_JS + t
        if "pvFooterInit?.()" in t: vus.add("accueil")
    return t

for f in glob.glob(os.path.join(ROOT, "_fc", "sites", "*", "*.mjs")):
    t = avant = lire(f)
    for cle, a, b in (("v15", "Prev", "Précédent"), ("v16", "Next", "Suivant")):
        t = t.replace("ScpacHm8i:Z(`%s`,u)??`%s`" % (cle, a), "ScpacHm8i:Z(`%s`,u)??`%s`" % (cle, b))
        # la flèche ne s'affiche que si le libellé vaut « prev » ou « next » : on accepte aussi le français
        t = t.replace("case`%s`:return!0;default:return!1" % a.lower(), "case`%s`:case`%s`:return!0;default:return!1" % (a.lower(), b.lower()))
        if "??`%s`" % b in t and "case`%s`:return!0" % b.lower() in t: vus.add(b)
    lecture = '.join("https://paul-villard.github.io/_fc/")}readJson'
    if lecture in t:
        t = t.replace(lecture, lecture.replace("}readJson", '.split("Appel Game").join("AppelGame")}readJson'))
    if '.join("AppelGame")}readJson' in t: vus.add("AppelGame")
    ecrire(f, avant, cv(accueil(t)))

pages = [f for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)] + [os.path.join(ROOT, "404.html")]
for f in pages:
    t = avant = lire(f)
    en = os.path.relpath(f, ROOT).split(os.sep)[0] == "en"
    t = t.replace("Appel Game", "AppelGame").replace(GRIS + "7a", GRIS + "94")
    if GRIS + "94" in t: vus.add("gris")
    if not en:
        for a, b in (("Prev", "Précédent"), ("Next", "Suivant")):
            t = re.sub(r'(data-styles-preset="G59h8taEB"[^>]*>)%s(</p>)' % a, r"\g<1>%s\2" % b, t)
    def img(m):
        g = m[0]; s = re.search(r'\bsrc="([^"]*)"', g)
        a = s and ALTS.get(s[1].split("?")[0].split("/")[-1])
        if not a: return g
        alt = 'alt="%s"' % html.escape(a[en], quote=True)
        return re.sub(r'\balt="[^"]*"', lambda _: alt, g, count=1) if re.search(r'\balt="', g) else g.replace("<img", "<img " + alt, 1)
    t = re.sub(r"<img\b[^>]*>", img, t)
    t = re.sub(r'<script id="pv-alts">.*?</script>', "", t, flags=re.S).replace("</head>", ALT_JS + "</head>", 1)
    t = re.sub(r'<style id="pv-gris">.*?</style>', "", t, flags=re.S).replace("</head>", GRIS_CSS + "</head>", 1)
    t = re.sub(r'<style id="pv-cartes">.*?</style>', "", t, flags=re.S)
    if "framer-b3980a" in t: t = t.replace("</head>", CARTES_CSS + "</head>", 1); vus.add("cartes")
    ecrire(f, avant, cv(t))

manque = {"Précédent", "Suivant", "AppelGame", "gris", "cartes", "footer", "accueil"} - vus
if manque: print("ATTENTION, introuvable (le code Framer a changé) :", ", ".join(sorted(manque)))
