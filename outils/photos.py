"""Convertit les photos originales du site actuel (Tilda) en WebP pour le nouveau site.

Utilisation : python outils/photos.py <dossier des originaux> <equipe-bios.json>
Sorties : assets/img/photos/<nom>-{480,960,1600}.webp, assets/img/equipe/<slug>-{480,960}.webp
          et donnees/photos.json (dimensions réelles, pour le générateur).
Seules des photos réelles de la clinique sont converties : aucune image de banque.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

from PIL import Image, ImageOps

RACINE = Path(__file__).resolve().parent.parent
QUALITE = 76

# Photos de la clinique : nom dans le site -> fichier d'origine (préfixe Tilda + nom)
PHOTOS = {
    "hero-catherine-pogona": "0286.jpg",            # Catherine Dubé examine un pogona
    "fondatrices-foret": "Photo_assise_2_copie.png",  # les quatre amies, en forêt
    "hall-enseigne": "noroot.png#1668",               # le hall et l'enseigne « nova »
    "accueil-comptoir": "0175.jpg",                   # le comptoir d'accueil
    "equipe-table": "noroot.png#1228",                # l'équipe autour d'une table
    "consultation-salle": "0141.jpg",                 # une salle de consultation
    "consultation-examen": "0090.jpg",                # examen sur la table
    "diagnostic-microscope": "0075.jpg",              # au microscope
    "dentisterie-lapin": "0194.jpg",                  # Emilie Bienvenu et un lapin
    "pogona": "0011.jpg",                             # un pogona en clinique
    "boutique": "0025.jpg",                           # Alexandre Young-Bourret à la boutique
    "salle-attente": "IMG_8228.jpg",                  # la salle d'attente
    "equipe-groupe": "IMG_6478.jpg",                  # toute l'équipe à la clinique
}


def slug(texte):
    t = unicodedata.normalize("NFKD", texte).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def trouver(dossier, cle):
    """Retrouve un original par son nom ; « nom#largeur » départage deux fichiers homonymes."""
    nom, _, largeur = cle.partition("#")
    for f in sorted(dossier.iterdir()):
        if f.name.endswith(nom):
            if not largeur or Image.open(f).width == int(largeur):
                return f
    raise SystemExit(f"Original introuvable : {cle}")


def ouvrir(chemin):
    im = ImageOps.exif_transpose(Image.open(chemin))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        fond = Image.new("RGBA", im.size, (255, 253, 232, 255))  # fond crème de la marque
        fond.alpha_composite(im)
        im = fond
    return im.convert("RGB")


def enregistrer(im, sortie, largeur):
    if im.width > largeur:
        im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    im.save(sortie, "WEBP", quality=QUALITE, method=6)
    return list(im.size)


def main():
    originaux = Path(sys.argv[1])
    equipe = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
    infos = {"photos": {}, "equipe": []}

    for nom, cle in PHOTOS.items():
        im = ouvrir(trouver(originaux, cle))
        infos["photos"][nom] = {l: enregistrer(im, RACINE / "assets/img/photos" / f"{nom}-{l}.webp", l) for l in (480, 960, 1600)}
        print(nom, im.size)

    for membre in equipe:
        # Chaque fiche publiée commence par le prénom et le nom (deux mots, traits d'union compris), puis le rôle
        prenom, nom_famille, role = membre["texte"].split(" ", 2)
        nom = f"{prenom} {nom_famille}"
        fichier = originaux / (membre["image"].split("/")[-2][:12] + "-" + membre["image"].split("/")[-1])
        im = ouvrir(fichier)
        s = slug(nom)
        tailles = {l: enregistrer(im, RACINE / "assets/img/equipe" / f"{s}-{l}.webp", l) for l in (480, 960)}
        infos["equipe"].append({"nom": nom, "role": role, "slug": s, "bio": membre.get("bio", "") if len(membre.get("bio", "")) > 100 else "", "tailles": tailles})
        print("équipe", nom, "|", role)

    (RACINE / "donnees").mkdir(exist_ok=True)
    (RACINE / "donnees/photos.json").write_text(json.dumps(infos, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
