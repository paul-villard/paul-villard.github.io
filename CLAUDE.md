# Portfolio de Paul Villard : notes pour Claude Code

Paul est étudiant en design UX/UI à L'École de design Nantes Atlantique. Il parle français : réponds-lui en français.

## Ce qu'est ce dépôt

- Le portfolio a été **conçu dans Framer**. L'ancien site https://paulvillard.framer.website/ est **dépublié** (constaté le 22/12/2026) pour sortir de Google : **ne pas le republier**.
- Ce dépôt en est une **copie statique autonome** publiée sur **GitHub Pages** : https://paul-villard.github.io/
  (Pages : branche `main`, dossier `/ (root)`).
- Objectif de la migration (déc. 2026) : supprimer le badge « Made in Framer » sans payer d'abonnement Framer.
- Depuis le 21/12/2026, les modifications demandées par Paul se font dans ce dépôt. **Avant toute mise en ligne : lui montrer un aperçu, résumer, et attendre son accord.**

## Contenu

- 22 pages FR + EN (`/`, `/a-propos`, `/logiciels`, `/portfolio`, `/contact`, `/cv`, `/portfolio/{fishdex,appel-game,colorz,kori,refonte-de-couvertures}` et leurs équivalents `/en/...`), `404.html`, sitemaps, robots.txt.
- `_fc/` : copie locale de toutes les ressources qui étaient sur `framerusercontent.com` (images, vidéos, polices, modules JS, CMS). Le site ne fait **aucune requête vers Framer**. Seules exceptions : Google Fonts (Manrope) dans un composant de code.
- `tools/` : les scripts de copie.

## Recopier le site depuis Framer (procédure d'archive)

**Ne pas lancer tant que le site Framer est dépublié** : `fetch_raw.py` lit le site publié, qui répond 404. Le republier le ferait revenir dans Google. Les modifications se font directement dans ce dépôt.
Si Paul demande quand même une recopie, l'avertir de ce risque d'abord. Ordre des scripts, depuis la racine du dépôt :

```bash
python3 tools/fetch_raw.py      # télécharge le HTML de toutes les pages (sitemaps) dans .cache/raw
python3 tools/crawl.py          # télécharge récursivement toutes les ressources framerusercontent dans .cache/assets
python3 tools/build.py https://paul-villard.github.io .   # génère le site dans le dépôt
python3 tools/fetch_missing.py   # rapatrie les images appelées seulement par nom dans les composants de code (prototypes)
python3 tools/professeur.py    # AppelGame : « Benoît Durand » et silhouette (prototype et image)
python3 tools/seo.py            # titres et descriptions Google par page (tools/seo.json)
python3 tools/etudes.py          # blocs ajoutés hors Framer (retour de l'enseignant sur Colorz)
python3 tools/stage.py           # dates du stage recherché (6 mois, dès sept. ou oct. 2027)
python3 tools/couvertures.py     # image de chaque projet : couleur unie et mock-up de l'accueil
python3 tools/corrections.py     # corrections de l'audit (Précédent/Suivant, AppelGame, gris, descriptions d'images)
python3 tools/securite.py        # téléphone retiré, pdf.js à jour, anti-spam du formulaire
python3 tools/indexation.py      # barre finale dans le sitemap, les canoniques et les hreflang
python3 tools/titres.py          # un titre principal (H1) sur chaque page, HTML et modules JS
python3 tools/accueil.py         # accueil fait main (/ et /en/), textes et couleurs dans ce fichier, page dans tools/accueil/
python3 tools/charte.py          # EN DERNIER (avant dates.py) : noir et blanc teintés, couleurs inutiles et Open Sauce Two retirées
python3 tools/dates.py            # après toute modif de page : dates (lastmod) des sitemaps
git add -A && git commit -m "Mise à jour depuis Framer" && git push
```

Le premier argument de `build.py` est l'URL publique finale, **sans slash final**. Si Paul prend un nom de domaine (ex. `https://paulvillard.fr`), il faut relancer `build.py` avec cette URL, ajouter un fichier `CNAME` et configurer le domaine dans Settings → Pages.

## Étude de cas « étape par étape » (Colorz)

- Contenu : `tools/etudes/colorz.<fr|en>.html` (bloc `.cz`), style et animation dans `tools/etudes.css` et `tools/etudes.js` (fonction `film`), images dans `_pv/colorz/` (`tools/images_colorz.py`).
- La classe `pv-colorz` posée sur `<html>` masque les textes et images Framer remplacés. Après une modif : `etudes.py`, puis `accueil.py`.
- Intro de l'accueil : `tools/accueil/intro.css` et `intro.js`, jouée une fois par visite ; `/?intro` la rejoue.
- Pour tester en local, ouvrir `127.0.0.1`, pas `localhost` : sinon les modules Framer sont bloqués.

## Correctifs appliqués par `build.py` (à conserver)

1. **Badge Framer** masqué en CSS : `#__framer-badge-container{display:none!important}`.
2. Le script d'analytics `events.framer.com` est retiré.
3. Toutes les URL `https://framerusercontent.com/` sont réécrites en `<BASE>/_fc/`, et `https://paulvillard.framer.website` en `<BASE>`. Ça touche le HTML et les fichiers `.mjs/.js/.css/.json`.
   - Remplacer `siteCanonicalURL` est **indispensable** : c'est ce qui permet au routeur Framer de fonctionner dans le sous-dossier `/Portfolio/`.
4. **Les fichiers `.framercms` ne doivent PAS être modifiés.** Ils sont binaires et lus par plages d'octets, donc changer leur taille casse le CMS (liste des projets). À la place, `readString()` dans le module CMS est patché pour réécrire les URL à la lecture.
5. Le CDN Framer sert des plages d'octets via `?range=a-b`, ce que GitHub Pages ignore. Le module CMS est donc patché : si le fichier complet est reçu, il découpe lui-même les plages.
6. La barre d'édition Framer (`framer.com/edit/init.mjs`) est désactivée (`EditorBar:true?void 0:`).
7. Les fichiers CMS sont téléchargés depuis `/cms/...` : le JS fait `.replace('/modules/','/cms/')`.

8. Les composants de code (prototypes AppelGame, FishDex, Colorz…) construisent leurs URL d'images en deux morceaux (`base + "fichier.png"`) : `crawl.py` ne les voit pas. `tools/fetch_missing.py` repère ces noms de fichiers et les télécharge (corrigé le 21/12/2026 : 63 images manquaient).

## Formulaire de contact

- Le composant formulaire de Framer poste vers `api.framer.com/forms/...`. `tools/formhook.js`, injecté dans chaque page, intercepte ce `fetch` et l'envoie à **Web3Forms** (`https://api.web3forms.com/submit`).
- Clé d'accès Web3Forms (publique par conception) : `07cf7db7-803c-486d-b35b-9334dbd2d50b`. Les messages arrivent sur paul.villard77@gmail.com.
- Le hook retire les champs anti-spam Framer (`__framer_*`). Si `__framer_2` (nombre de champs pièges remplis) est > 0, l'envoi est ignoré (spam). Les cases cochées sont regroupées dans « Vous me contactez pour », et l'e-mail est passé en champ `email` pour pouvoir répondre directement.
- **FormSubmit a été abandonné** : le service ne répondait plus.
- Web3Forms bloque les IP de serveurs/datacenters (challenge Cloudflare). Pour tester un vrai envoi, il faut passer par un vrai navigateur, pas un navigateur headless dans le cloud.

## Sécurité (22/12/2026)

- Le téléphone de Paul n'apparaît que dans les CV PDF : ne pas le remettre dans les pages ni le README.
- `_config.yml` : `tools/`, `CLAUDE.md`, `README.md` et `LICENSE` ne sont pas publiés sur le site. Ne pas recréer `.nojekyll`, il annulerait ce réglage.
- Formulaire : envoi refusé moins de 3 s après le chargement, et au-delà de 3 messages en 10 minutes.
- `_pv/pdfjs/` : pdf.js 4.10.38 (npm `pdfjs-dist`, version legacy).

## Points d'attention

- Le site Framer doit rester **dépublié** : en ligne, il concurrence ce site dans Google. Le projet Framer lui-même peut être gardé comme archive.
- Référencement : https://paul-villard.github.io/ est validé dans Google Search Console (sitemap : `/sitemap.xml`). Retrait de l'ancienne page Framer demandé à Google le 22/12/2026.
- Pistes possibles : nom de domaine perso (~10 €/an), mise à jour automatique via GitHub Actions.
