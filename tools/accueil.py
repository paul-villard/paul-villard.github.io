"""Accueil fait main (hors Framer) : / et /en/.

- tools/accueil/page.html, style.css, script.js : la page ; textes, projets et couleurs ci-dessous
- tools/accueil/intro.css, intro.js : l'intro au défilement, jouée une fois par visite (?intro la rejoue)
- _pv/accueil/ : les images
Garde les balises Google (titre, description, hreflang…) de la page Framer qu'il remplace,
et ajoute aux autres pages un petit script : le retour à l'accueil recharge la page,
sinon le routeur Framer afficherait l'ancien accueil.
À lancer en tout dernier, après corrections.py :  py tools/accueil.py   (relançable sans risque)
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lire(p):
    with open(os.path.join(ROOT, p), encoding="utf-8", newline="") as f: return f.read()
def ecrire(p, t):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f: f.write(t)

# page FR, page EN, image, forme, fond, texte, (nom, genre) FR, (nom, genre) EN
PROJETS = [
    ("fishdex", "fishdex", "fishdex", "tel", "#1f0f9e", "#f1f2f5", ("FishDex", "Application mobile"), ("FishDex", "Mobile app")),
    ("appel-game", "appel-game", "appelgame", "tel", "#f08a12", "#1a0d00", ("AppelGame", "Application mobile"), ("AppelGame", "Mobile app")),
    ("colorz", "colorz", "colorz", "mac", "#6d3df2", "#f1f2f5", ("Colorz", "Design UX/UI"), ("Colorz", "UX/UI Design")),
    ("kori", "kori", "kori", "tel", "#bcd6fb", "#0c1a30", ("KORI", "Design sonore"), ("KORI", "Sound Design")),
    ("refonte-de-couvertures", "cover-redesign", "couvertures", "livre", "#23394f", "#f1f2f5", ("Couvertures", "Graphisme"), ("Covers", "Graphic design")),
]
TEXTES = {
    "fr": dict(base="/", accueil="Accueil", autre="/en/", autre_lang="en", autre_code="EN", autre_label="View the site in English", role="Étudiant UX/UI", ouvrir="Ouvrir le menu", fermer="Fermer le menu",
               theme="Changer le thème clair ou sombre", apropos="À propos", projets="Mes projets", voir="Voir les projets", ecrire="Écrivez-moi",
               contacter="Me contacter", avatar="Avatar dessiné de Paul Villard", logiciels="Logiciels", email="E-mail", tel="Téléphone",
               presentation="Présentation", moi="Moi, c’est", voir_projets="Voir mes projets",
               bas="Étudiant UX/UI à L’École de design Nantes Atlantique.<br>Je cherche un stage de 6 mois à l’étranger, dès septembre ou octobre 2027."),
    "en": dict(base="/en/", accueil="Home", autre="/", autre_lang="fr", autre_code="FR", autre_label="Voir le site en français", role="UX/UI Student", ouvrir="Open menu", fermer="Close menu",
               theme="Switch between light and dark theme", apropos="About", projets="My projects", voir="View projects", ecrire="Get in touch",
               contacter="Contact me", avatar="Drawn avatar of Paul Villard", logiciels="Software", email="Email", tel="Phone",
               presentation="Introduction", moi="Hi, I’m", voir_projets="View my projects",
               bas="UX/UI student at L’École de design Nantes Atlantique.<br>Looking for a 6-month internship abroad, starting September or October 2027."),
}
FLECHE = '<svg class="f" viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M1.5 12.5 12 2M3.5 1.5h9v9"/></svg>'

# image affichée quand on partage un lien (source : tools/accueil/partage.html) ; les pages projet gardent la leur
ANCIENNES = r"https://paul-villard\.github\.io/_fc/(assets/NWQEDYajARuDvxBdZBTyFR8wc|images/rbJwcO9kYCeY83gkGPyGT1bxP8)\.jpg[^\"]*"
def partage(t, lang): return re.sub(ANCIENNES, "https://paul-villard.github.io/_pv/accueil/partage-%s.jpg" % lang, t)

# bande de logos : deux moitiés identiques pour que la boucle ne saute pas
LOGOS = "".join('<i><img src="/_pv/accueil/%s" alt=""></i>' % n for n in ["figma.webp", "framer.webp", "ableton.svg", "claude.webp"] * 6)

# qui est Paul, pour Google : le même « @id » sur l'accueil et la page À propos
def personne(role):
    return {"@type": "Person", "@id": "https://paul-villard.github.io/#paul-villard", "name": "Paul Villard", "givenName": "Paul", "familyName": "Villard",
            "description": role, "url": "https://paul-villard.github.io/", "image": "https://paul-villard.github.io/_pv/accueil/partage-fr.jpg",
            "affiliation": {"@type": "CollegeOrUniversity", "name": "L’École de design Nantes Atlantique", "url": "https://www.lecolededesign.com/"},
            "knowsAbout": ["Design UX/UI", "Applications mobiles", "Sites web", "Design sonore"],
            "sameAs": ["https://www.linkedin.com/in/paul-villard-618584443", "https://www.instagram.com/paul.v.design/", "https://github.com/paul-villard"]}

for lang, T in TEXTES.items():
    cible = "index.html" if lang == "fr" else "en/index.html"
    tete = lire(cible).split("</head>")[0]
    metas = [m for m in re.findall(r"<title>.*?</title>|<meta[^>]*>|<link[^>]*>", tete, flags=re.S)
             if not re.search(r'framer-search|framer-html|name="generator"|preload|rel="stylesheet"|preconnect', m)]
    assert any("canonical" in m for m in metas) and any("google-site" in m for m in metas), "balises Google introuvables"
    n = 6 if lang == "fr" else 7
    metas = [m for m in metas if "ld+json" not in m]
    metas.append('<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "name": "Paul Villard", "alternateName": "Portfolio de Paul Villard", "url": "https://paul-villard.github.io/"},
        {"@type": "ProfilePage", "url": "https://paul-villard.github.io" + T["base"], "inLanguage": lang,
         "mainEntity": personne(T["role"])}]}, ensure_ascii=False))
    v = dict(T, lang=lang, metas="\n".join(metas), fleche=FLECHE, logos=LOGOS, css=lire("tools/accueil/style.css"), css_intro=lire("tools/accueil/intro.css"), js_intro=lire("tools/accueil/intro.js"),
             moi_lettres="".join('<i style="--i:%d">%s</i>' % (i, "&nbsp;" if c == " " else c) for i, c in enumerate(T["moi"])),
             js=lire("tools/accueil/script.js").replace("__COULEURS__", json.dumps([[p[4], p[5]] for p in PROJETS])),
             diapos="\n".join('<a class="d %s%s" href="%sportfolio/"><h2>%s</h2><p>%s</p><img src="/_pv/accueil/%s.webp" alt=""><span class="voir">%s%s</span></a>'
                              % (p[3], "" if i else " on", T["base"], html.escape(p[n][0]), html.escape(p[n][1]), p[2], T["voir"], FLECHE) for i, p in enumerate(PROJETS)),
             onglets="".join('<button type="button" aria-pressed="%s" aria-label="%s">%s</button>' % ("false" if i else "true", p[n][0], p[n][0]) for i, p in enumerate(PROJETS)))
    sortie = re.sub(r"\{\{(\w+)\}\}", lambda m: v[m[1]], lire("tools/accueil/page.html"))
    ecrire(cible, partage(sortie, lang)); print("ok :", cible)

# en-tête et menu des autres pages, posés hors de #main (la partie gérée par Framer)
def entete(lang, p404):
    T = TEXTES[lang]
    v = dict(T, css=lire("tools/accueil/entete.css"),
             js=lire("tools/accueil/entete.js").replace("__TEXTES__", '["Retour","Back"]').replace("__404__", "true" if p404 else "false")
                + lire("tools/accueil/essai.js").replace("__PROJETS__", json.dumps({s: [p[4], p[5], p[3]] for p in PROJETS for s in p[:2]})))
    return "<!--pv-tete-->" + re.sub(r"\{\{(\w+)\}\}", lambda m: v[m[1]], lire("tools/accueil/entete.html")).strip() + "<!--/pv-tete-->"

NAV = '<script id="pv-nav">%s</script>' % lire("tools/accueil/retour.js")
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + [os.path.join(ROOT, "404.html")]:
    rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
    if rel in ("index.html", "en/index.html") or rel.startswith("."): continue
    t = re.sub(r'<script id="pv-nav">.*?</script>', "", lire(rel), flags=re.S)
    t = partage(t, "en" if rel.startswith("en/") else "fr")
    t = re.sub(r"<!--pv-tete-->.*?<!--/pv-tete-->", "", t, flags=re.S)
    assert t.count("<body>") == 1 and "framer-e3v91k-container" in t, "structure Framer changée : " + rel
    t = re.sub(r'<script id="pv-personne".*?</script>', "", t, flags=re.S)
    if rel in ("a-propos/index.html", "en/a-propos/index.html"):
        lang = "en" if rel.startswith("en/") else "fr"
        t = t.replace("</head>", '<script id="pv-personne" type="application/ld+json">%s</script></head>' % json.dumps(
            {"@context": "https://schema.org", "@type": "AboutPage", "url": "https://paul-villard.github.io/" + rel[:-10], "inLanguage": lang,
             "mainEntity": personne(TEXTES[lang]["role"])}, ensure_ascii=False), 1)
    t = t.replace("<body>", "<body>" + entete("en" if rel.startswith("en/") else "fr", rel == "404.html"))
    ecrire(rel, t.replace("</head>", NAV + "</head>", 1))
