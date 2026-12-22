"""Images de l'étude de cas Colorz (_pv/colorz/), à partir des maquettes préparées dans un dossier : py tools/images_colorz.py <dossier>"""
import os, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S, D = sys.argv[1], os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "_pv", "colorz")
C = "C:/Users/paulv/OneDrive/Documents/Portfolio/Colorz/Prototype/figma/"
os.makedirs(D, exist_ok=True)
def sauve(nom, src, l=1300, haut=None, marge=0):
    i = Image.open(src).convert("RGB")
    if marge: i = i.crop((marge, marge, i.width - marge, i.height - marge))
    if haut: i = i.crop((0, 0, i.width, round(i.width * haut)))
    if i.width > l: i = i.resize((l, round(i.height * l / i.width)), Image.LANCZOS)
    i.save(os.path.join(D, nom + ".webp"), quality=80, method=6)
E = 1117 / 1728  # format de la scène
sauve("maquette", S + "/k_v0.png", haut=E, marge=8)
sauve("wireframe", S + "/w_home.png", haut=E)
sauve("final", C + "home.png", haut=E)
for n, f in (("essai-1", "hB"), ("essai-2", "hC"), ("essai-3", "hA")): sauve(n, f"{S}/k_{f}.png", 700, marge=12)
for n, f in (("mes-motifs", "mesmotifs"), ("crane", "crane")): sauve(n, C + f + ".png", 1000)
# Grands écrans du résultat, client et coiffeur côte à côte
for n, f in (("r-motifs", "motifsA"), ("r-mes-motifs", "mesmotifs"), ("r-reservation", "resa"), ("r-planning", "planning")): sauve(n, C + f + ".png", 1700, haut=E)
# hector, john, julien : photos Unsplash (licence Unsplash), recadrées de la même façon
