# Nova Clinique Vétérinaire : site web

Site en français de Nova Clinique Vétérinaire (Québec, secteur Lebourgneuf).
HTML, CSS et JavaScript simples, sans constructeur de pages. Prêt pour Vercel, sans commande de build.

## Structure

```
index.html, merci.html, 404.html   Pages générées : ne pas modifier à la main
outils/construire.py               Génère les pages à partir des données
outils/photos.py                   Convertit les photos originales en WebP (480, 960, 1600 px)
donnees/contenu.json               Espèces du sélecteur, services, recommandations, valeurs, horaires
donnees/photos.json                Photos et équipe (produit par photos.py)
assets/css/style.css               Mise en forme (couleurs de la marque et proportions en haut du fichier)
assets/js/especes.js               « Pour qui prenez-vous rendez-vous ? »
assets/js/formulaires.js           Renouvellement de prescription et questions (FormSubmit)
assets/js/page.js                  Menu mobile, en-tête, jour courant dans les heures, année
assets/js/merci.js                 Message de la page de remerciement
assets/img/                        Logo, icône, pictogrammes de services, photos, portraits de l'équipe
vercel.json                        Redirections des anciennes adresses (/services, /culture, /apropos, /renouvellement)
```

## Modifier le site

1. Modifier `donnees/contenu.json` (textes) ou `outils/construire.py` (structure des sections).
2. Lancer `python outils/construire.py` (Python 3).
3. Vérifier en local : `python -m http.server 8000`, puis http://localhost:8000.

Pour changer une photo ou ajouter un membre de l'équipe : mettre à jour `outils/photos.py`,
puis lancer `python outils/photos.py <dossier des originaux> <fiches de l'équipe>` (Pillow requis).

## Rendez-vous et formulaires

- Les rendez-vous se prennent sur MonRendezVousVeto (lien externe) ou par téléphone au 418 277-2745.
- Les formulaires (renouvellement de prescription, question) partent par FormSubmit vers info@novacliniqueveterinaire.ca.
  Au tout premier envoi, FormSubmit envoie un courriel d'activation à cette adresse : il faut cliquer sur le lien pour recevoir les demandes suivantes.
- La boutique est externe (maVitrineVeterinaire).
