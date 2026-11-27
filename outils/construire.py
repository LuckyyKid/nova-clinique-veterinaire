"""Génère le site de Nova Clinique Vétérinaire à partir des données.

Utilisation : python outils/construire.py
Entrées  : donnees/contenu.json (textes réels), donnees/photos.json (photos converties par outils/photos.py)
Sorties  : index.html, merci.html, 404.html, sitemap.xml
"""
import html
import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
DOMAINE = "https://novacliniqueveterinaire.ca"
RDV = "https://www.monrendezvousveto.quebec/clinique/quebec/nova-clinique-veterinaire-quebec"
BOUTIQUE = "https://www.mavitrineveterinaire.ca/novacv"
INSTAGRAM = "https://www.instagram.com/nova.veterinaire/"
FACEBOOK = "https://www.facebook.com/profile.php?id=100087173917174"
CARTE = "https://www.google.com/maps/search/?api=1&query=Nova+Clinique+V%C3%A9t%C3%A9rinaire+6500+boulevard+Pierre-Bertrand+Qu%C3%A9bec"
COURRIEL = "info@novacliniqueveterinaire.ca"
TEL = "418 277-2745"
TEL_LIEN = "+14182772745"

# Les quatre quartiers du logo, dans l'ordre de l'icône : vert foncé, sauge, moutarde, orange
COULEURS = ["vert", "sauge", "moutarde", "orange"]

e = html.escape


def charger():
    contenu = json.loads((RACINE / "donnees/contenu.json").read_text(encoding="utf-8"))
    photos = json.loads((RACINE / "donnees/photos.json").read_text(encoding="utf-8"))
    return contenu, photos


def photo(photos, nom, alt, tailles, classe="", charge="lazy"):
    """Balise <img> avec srcset, à partir des dimensions réelles des fichiers convertis."""
    t = photos["photos"][nom]
    srcset = ", ".join(f"/assets/img/photos/{nom}-{l}.webp {t[l][0]}w" for l in ("480", "960", "1600"))
    l, h = t["960"]
    c = f' class="{classe}"' if classe else ""
    return (f'<img{c} src="/assets/img/photos/{nom}-960.webp" srcset="{srcset}" sizes="{tailles}" '
            f'width="{l}" height="{h}" alt="{e(alt)}" loading="{charge}" decoding="async">')


def quartier(couleur, classe=""):
    """Un quartier de cercle du logo, en accent (décoratif)."""
    return f'<span class="quartier quartier--{couleur} {classe}" aria-hidden="true"></span>'


def bouton_rdv(texte="Prendre rendez-vous", classe="bouton"):
    return f'<a class="{classe}" href="{RDV}" target="_blank" rel="noopener">{texte}<span class="bouton__quartier" aria-hidden="true"></span></a>'


# ---------- Parties de page ----------
def tete(titre, description, chemin, index=True, schema=""):
    robots = "" if index else '\n  <meta name="robots" content="noindex">'
    return f"""<!doctype html>
<html lang="fr-CA">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(titre)}</title>
  <meta name="description" content="{e(description)}">{robots}
  <link rel="canonical" href="{DOMAINE}{chemin}">
  <meta name="theme-color" content="#FFFDE8">
  <link rel="icon" href="/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="fr_CA">
  <meta property="og:site_name" content="Nova Clinique Vétérinaire">
  <meta property="og:title" content="{e(titre)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{DOMAINE}{chemin}">
  <meta property="og:image" content="{DOMAINE}/assets/img/photos/hero-catherine-pogona-1600.webp">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Literata:ital,opsz,wght@0,7..72,400;1,7..72,400;1,7..72,500&display=swap">
  <link rel="stylesheet" href="/assets/css/style.css">{schema}
</head>
<body>
  <a class="evitement" href="#contenu">Aller au contenu</a>
"""


def entete(base=""):
    liens = [("especes", "Espèces"), ("services", "Services"), ("parcours", "Parcours de soin"), ("equipe", "Équipe"), ("infos", "Infos pratiques")]
    nav = "".join(f'<li><a href="{base}#{a}">{t}</a></li>' for a, t in liens)
    return f"""  <header class="entete" data-entete>
    <div class="page entete__barre">
      <a class="logo" href="/"><img src="/assets/img/logo-nova.png" width="1633" height="305" alt="Nova Clinique Vétérinaire, accueil"></a>
      <nav class="nav" aria-label="Navigation principale"><ul>{nav}</ul></nav>
      <a class="entete__tel" href="tel:{TEL_LIEN}">{TEL}</a>
      {bouton_rdv()}
      <button class="menu-bouton" type="button" aria-expanded="false" aria-controls="menu-mobile" data-menu>Menu</button>
    </div>
    <nav class="page menu-mobile" id="menu-mobile" aria-label="Navigation mobile" hidden>
      <ul>{nav}</ul>
      <div class="menu-mobile__actions">{bouton_rdv()}<a class="bouton bouton--trait" href="tel:{TEL_LIEN}">{TEL}</a></div>
    </nav>
  </header>
"""


def pied(contenu, base=""):
    heures = "".join(f"<div><dt>{j}</dt><dd>{h}</dd></div>" for j, h in contenu["horaires"])
    return f"""  <footer class="pied">
    <div class="page">
      <div class="pied__grille">
        <div class="pied__marque">
          <img src="/assets/img/logo-nova-clair.png" width="1633" height="305" alt="Nova Clinique Vétérinaire" loading="lazy">
          <p>Clinique vétérinaire indépendante et familiale, pour les animaux de compagnie domestiques et exotiques.</p>
        </div>
        <div>
          <span class="etiquette">Nous joindre</span>
          <p><a href="tel:{TEL_LIEN}">{TEL}</a></p>
          <p><a href="mailto:{COURRIEL}">{COURRIEL}</a></p>
          <p>6500, boul. Pierre-Bertrand, suite 100<br>Québec (Québec) G2J 1R4</p>
        </div>
        <div>
          <span class="etiquette">Heures d'ouverture</span>
          <dl class="pied__heures">{heures}</dl>
        </div>
        <div>
          <span class="etiquette">En ligne</span>
          <p><a href="{RDV}" target="_blank" rel="noopener">Prendre rendez-vous</a></p>
          <p><a href="{base}#renouvellement">Renouvellement de prescription</a></p>
          <p><a href="{BOUTIQUE}" target="_blank" rel="noopener">Boutique en ligne</a></p>
          <p><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a> · <a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></p>
          <p>Envie de devenir un ou une Nova ? <a href="mailto:{COURRIEL}?subject=Candidature">Écrivez-nous</a>.</p>
        </div>
      </div>
      <div class="pied__bas">
        <span>©&nbsp;<span data-annee>2026</span>&nbsp;Nova Clinique vétérinaire inc.</span>
        <span>Secteur Lebourgneuf, Québec</span>
      </div>
    </div>
  </footer>
"""


def scripts(*noms):
    return "".join(f'  <script src="/assets/js/{n}.js" defer></script>\n' for n in noms) + "</body>\n</html>\n"


# ---------- Accueil ----------
def schema(contenu):
    jours = {"Lundi": "Monday", "Mardi": "Tuesday", "Mercredi": "Wednesday", "Jeudi": "Thursday", "Vendredi": "Friday", "Samedi": "Saturday"}
    heures = {"8 h à 18 h": ("08:00", "18:00"), "8 h à 19 h 30": ("08:00", "19:30"), "8 h à 13 h": ("08:00", "13:00")}
    ouvertures = [{"@type": "OpeningHoursSpecification", "dayOfWeek": jours[j], "opens": heures[h][0], "closes": heures[h][1]}
                  for j, h in contenu["horaires"] if j in jours]
    donnees = {
        "@context": "https://schema.org", "@type": "VeterinaryCare", "@id": f"{DOMAINE}/#clinique",
        "name": "Nova Clinique Vétérinaire", "url": f"{DOMAINE}/",
        "description": "Clinique vétérinaire indépendante et familiale pour les animaux de compagnie domestiques et exotiques, secteur Lebourgneuf à Québec.",
        "image": f"{DOMAINE}/assets/img/photos/hero-catherine-pogona-1600.webp", "logo": f"{DOMAINE}/assets/img/logo-nova.png",
        "telephone": "+1-418-277-2745", "email": COURRIEL,
        "address": {"@type": "PostalAddress", "streetAddress": "6500, boul. Pierre-Bertrand, suite 100", "addressLocality": "Québec",
                    "addressRegion": "QC", "postalCode": "G2J 1R4", "addressCountry": "CA"},
        "openingHoursSpecification": ouvertures,
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.8", "bestRating": "5", "reviewCount": "345"},
        "knowsLanguage": ["fr-CA", "en-CA"],
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": "Entrée accessible en fauteuil roulant", "value": True},
                           {"@type": "LocationFeatureSpecification", "name": "Stationnement accessible en fauteuil roulant", "value": True},
                           {"@type": "LocationFeatureSpecification", "name": "Toilettes accessibles en fauteuil roulant", "value": True}],
        "sameAs": [INSTAGRAM, FACEBOOK],
    }
    return f'\n  <script type="application/ld+json">{json.dumps(donnees, ensure_ascii=False)}</script>'


def section_especes(contenu):
    boutons = "".join(
        f'<li><button class="espece" type="button" aria-pressed="{"true" if i == 0 else "false"}" data-espece="{x["id"]}">'
        f'{quartier(COULEURS[i % 4])}{e(x["bouton"])}</button></li>'
        for i, x in enumerate(contenu["especes"]))
    panneaux = ""
    for i, x in enumerate(contenu["especes"]):
        if x["en_ligne"]:
            en_ligne = f"En ligne, choisissez « {e(x['en_ligne'])} » dans la liste des animaux."
        else:
            en_ligne = "En ligne, choisissez « Autre » dans la liste des animaux, ou appelez-nous : on vous guidera."
        points = "".join(f"<li>{e(p)}</li>" for p in x["points"])
        panneaux += f"""
          <div class="parcours-espece__panneau" id="espece-{x['id']}" data-panneau="{x['id']}">
            <h3>Pour {e(x['pour'])}</h3>
            <p class="parcours-espece__base">Consultation vétérinaire, consultation technique, service diagnostic et pharmacie : les soins de première ligne de Nova sont offerts à toutes les espèces qu'elle soigne.</p>
            <ul class="parcours-espece__points">{points}</ul>
            <p class="parcours-espece__note">{en_ligne}</p>
            <div class="parcours-espece__actions">
              {bouton_rdv(f"Prendre rendez-vous pour {e(x['pour'])}")}
              <a class="lien-tel" href="tel:{TEL_LIEN}">ou appelez le {TEL}</a>
            </div>
          </div>"""
    return f"""
    <!-- Le parcours de rendez-vous par espèce -->
    <section class="parcours-espece" id="rendez-vous" aria-labelledby="titre-rdv">
      <div class="page parcours-espece__grille">
        <div>
          <span class="etiquette">Prendre rendez-vous</span>
          <h2 class="titre-section" id="titre-rdv">Pour qui prenez-vous rendez-vous ?</h2>
          <ul class="especes" aria-label="Choisir l'espèce de votre animal" data-especes>{boutons}</ul>
        </div>
        <div class="parcours-espece__resultat" aria-live="polite">{panneaux}
        </div>
      </div>
    </section>"""


def section_bande(contenu):
    noms = "".join(f'<li>{quartier(COULEURS[i % 4])}{e(x["detail"].split(" :")[0])}</li>' for i, x in enumerate(contenu["especes"]))
    return f"""
    <!-- Les espèces soignées : la différence de Nova -->
    <section class="bande-especes" id="especes" aria-labelledby="titre-especes">
      <div class="page">
        <div class="bande-especes__tete">
          <span class="etiquette">Une clinique multi-espèces</span>
          <h2 class="titre-section" id="titre-especes">Chez Nova, tous les animaux ont droit aux meilleurs soins.</h2>
        </div>
        <ul class="bande-especes__liste">{noms}</ul>
        <p class="bande-especes__note">Votre animal ne figure pas sur cette liste ? Appelez-nous au <a href="tel:{TEL_LIEN}">{TEL}</a> : il nous fera plaisir de vous aider.</p>
      </div>
    </section>"""


def section_services(contenu, photos):
    d = contenu["dentisterie"]
    cartes = ""
    for i, s in enumerate(contenu["services"]):
        items = "".join(f"<li>{e(x)}</li>" for x in s["items"])
        extra = ""
        if s["id"] == "pharmacie":
            extra = '<a class="lien-fleche" href="#renouvellement">Formulaire de renouvellement</a>'
        if s["id"] == "boutique":
            extra = f'<a class="lien-fleche" href="{BOUTIQUE}" target="_blank" rel="noopener">Visiter la boutique en ligne</a>'
        cartes += f"""
          <li class="service">
            <img class="service__icone" src="/assets/img/icones/{s['id']}.png" width="64" height="64" alt="" loading="lazy">
            <h3>{e(s['titre'])}</h3>
            <p class="service__pour"><span>Pour</span> {e(s['pour'])}</p>
            <p>{e(s['texte'])}</p>
            <ul>{items}</ul>{extra}
          </li>"""
    return f"""
    <!-- Services -->
    <section class="services" id="services" aria-labelledby="titre-services">
      <div class="page">
        <div class="services__tete">
          <span class="etiquette">Services</span>
          <h2 class="titre-section" id="titre-services">Des soins de première ligne complets, pour une grande variété d'animaux.</h2>
        </div>

        <article class="dentisterie" aria-labelledby="titre-dentisterie">
          <figure class="forme forme--haut-gauche">{photo(photos, 'dentisterie-lapin', "Emilie Bienvenu, technicienne en santé animale, tient un lapin.", '(min-width: 960px) 40vw, 100vw')}</figure>
          <div>
            <img class="service__icone" src="/assets/img/icones/dentisterie.png" width="64" height="64" alt="" loading="lazy">
            <span class="etiquette">Expertise rare</span>
            <h3 id="titre-dentisterie">{e(d['titre'])} des lapins et des rongeurs</h3>
            <p class="chapeau">{e(d['nac'])}</p>
            <p>{e(d['texte'])}</p>
            <p class="service__pour"><span>Pour</span> {e(d['pour'])}</p>
            {bouton_rdv()}
          </div>
        </article>

        <ul class="services__liste">{cartes}
          <li class="service service--sobre">
            <img class="service__icone" src="/assets/img/icones/fin-de-vie.png" width="64" height="64" alt="" loading="lazy">
            <h3>Accompagnement de fin de vie</h3>
            <p>Une salle conçue pour les adieux, et une équipe présente à chaque étape.</p>
            <a class="lien-fleche" href="#fin-de-vie">En savoir plus</a>
          </li>
        </ul>
      </div>
    </section>"""


def section_parcours():
    etapes = [
        ("Prendre rendez-vous", f'En ligne sur MonRendezVousVeto, en choisissant votre animal et le motif de la visite, ou par téléphone au {TEL}.'),
        ("La consultation", "Une écoute compréhensive, puis l'examen de votre animal : c'est la clé d'un service adapté et honnête."),
        ("Le plan de soins", "Un plan de traitement pensé pour votre animal et pour votre famille, expliqué clairement."),
        ("Le suivi", "Suivi médical, aide aux traitements à la maison et renouvellement de prescription, traité en 24 à 48 h ouvrables."),
    ]
    liste = "".join(f'<li class="etape">{quartier(COULEURS[i])}<span class="etape__num">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>'
                    for i, (t, d) in enumerate(etapes))
    return f"""
    <!-- Le parcours de soin -->
    <section class="parcours" id="parcours" aria-labelledby="titre-parcours">
      <div class="page">
        <div class="parcours__tete">
          <span class="etiquette">Le parcours de soin</span>
          <h2 class="titre-section" id="titre-parcours">De la prise de rendez-vous au suivi.</h2>
        </div>
        <ol class="etapes">{liste}</ol>

        <div class="renouvellement" id="renouvellement">
          <div class="renouvellement__texte">
            <span class="etiquette">Pharmacie</span>
            <h3>Renouvellement de prescription</h3>
            <p class="chapeau">Remplissez le formulaire : votre demande est traitée en <strong>24 à 48 h ouvrables</strong>.</p>
            <p>Vous préférez téléphoner ? Appelez-nous au <a href="tel:{TEL_LIEN}">{TEL}</a>.</p>
          </div>
          <form class="formulaire" action="https://formsubmit.co/{COURRIEL}" method="POST" novalidate data-formulaire>
            <input type="hidden" name="_subject" value="Renouvellement de prescription (site web)">
            <input type="hidden" name="_template" value="table">
            <input type="hidden" name="_captcha" value="false">
            <input type="hidden" name="_next" value="{DOMAINE}/merci.html?demande=renouvellement" data-retour data-chemin="/merci.html?demande=renouvellement">
            <input class="miel" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
            <p class="erreur" role="alert" data-erreur></p>
            <div class="champ"><label for="r-animal">Nom de l'animal</label><input id="r-animal" name="Nom de l'animal" type="text" required></div>
            <div class="champ"><label for="r-nom">Nom et prénom</label><input id="r-nom" name="Nom et prénom" type="text" autocomplete="name" required></div>
            <div class="champ"><label for="r-courriel">Courriel</label><input id="r-courriel" name="email" type="email" autocomplete="email" required></div>
            <div class="champ"><label for="r-tel">Téléphone</label><input id="r-tel" name="Téléphone" type="tel" autocomplete="tel" required></div>
            <div class="champ champ--large"><label for="r-medication">Médication à renouveler, posologie et quantité désirée</label><textarea id="r-medication" name="Médication, posologie et quantité" required></textarea></div>
            <div class="formulaire__pied"><button class="bouton" type="submit" data-envoyer>Envoyer la demande</button><p>Délai de traitement : 24 à 48 h ouvrables.</p></div>
          </form>
        </div>
      </div>
    </section>"""


def section_apropos(contenu, photos):
    valeurs = "".join(f'<li>{quartier(COULEURS[i % 4])}{v}</li>' for i, v in enumerate(contenu["valeurs"]))
    return f"""
    <!-- À propos -->
    <section class="apropos" id="a-propos" aria-labelledby="titre-apropos">
      <div class="page apropos__grille">
        <figure class="forme forme--bas-droite">{photo(photos, 'fondatrices-foret', "Quatre membres de l'équipe Nova assises en forêt, à l'automne.", '(min-width: 960px) 40vw, 100vw')}</figure>
        <div>
          <span class="etiquette">À propos</span>
          <h2 class="titre-section" id="titre-apropos">Nova est née d'une grande amitié entre quatre femmes.</h2>
          <p class="chapeau">Quatre femmes passionnées de médecine vétérinaire, avec un objectif commun : cultiver les relations humaines au bénéfice des animaux, tout en perfectionnant, jour après jour, l'art de la médecine.</p>
          <p>Notre grande convivialité fait la force de notre équipe. Chez nous, on travaille à la santé et au bien-être des animaux avec rigueur, et toujours dans le bonheur. Tous sont les bienvenus : cela se ressent dans la diversité de notre clientèle, de notre équipe et des espèces que nous soignons.</p>
          <blockquote class="mission">
            <span class="etiquette">Notre mission</span>
            <p>Offrir des soins de première qualité aux animaux de compagnie de toutes les espèces, par une approche familiale et personnalisée. Nous pensons qu'une écoute compréhensive est la clé d'un service adapté et honnête.</p>
          </blockquote>
          <span class="etiquette">Nos valeurs</span>
          <ul class="valeurs">{valeurs}</ul>
        </div>
      </div>
    </section>"""


def section_equipe(photos):
    equipe = photos["equipe"]
    proprietaires = [m for m in equipe if "propriétaire" in m["role"]]
    autres_vetos = [m for m in equipe if m["role"] == "Vétérinaire"]
    reste = [m for m in equipe if m not in proprietaires and m not in autres_vetos]
    ordre = proprietaires + autres_vetos + reste
    cartes = ""
    for i, m in enumerate(ordre):
        t = m["tailles"]["480"]
        bio = ""
        if m["bio"]:
            paragraphes = "".join(f"<p>{e(p.strip())}</p>" for p in m["bio"].split("\n") if p.strip())
            bio = f'<details class="membre__bio"><summary>Lire sa présentation</summary>{paragraphes}</details>'
        cartes += f"""
          <li class="membre membre--forme-{i % 4}">
            <figure><img src="/assets/img/equipe/{m['slug']}-480.webp" srcset="/assets/img/equipe/{m['slug']}-480.webp {t[0]}w, /assets/img/equipe/{m['slug']}-960.webp {m['tailles']['960'][0]}w" sizes="(min-width: 1100px) 23vw, (min-width: 640px) 46vw, 92vw" width="{t[0]}" height="{t[1]}" alt="{e(m['nom'])}, {e(m['role'].lower())}" loading="lazy" decoding="async"></figure>
            <h3>{e(m['nom'])}</h3>
            <p>{e(m['role'])}</p>{bio}
          </li>"""
    return f"""
    <!-- Équipe -->
    <section class="equipe" id="equipe" aria-labelledby="titre-equipe">
      <div class="page">
        <div class="equipe__tete">
          <div>
            <span class="etiquette">L'équipe</span>
            <h2 class="titre-section" id="titre-equipe">Les Nova : une belle famille de gens talentueux et passionnés.</h2>
          </div>
          <figure class="forme forme--haut-droite equipe__groupe">{photo(photos, 'equipe-groupe', "Toute l'équipe Nova réunie dans la clinique.", '(min-width: 960px) 46vw, 100vw')}</figure>
        </div>
        <ul class="membres">{cartes}
        </ul>
      </div>
    </section>"""


def section_avis(contenu):
    avis = "".join(f"""
          <li class="avis-carte">{quartier(COULEURS[i % 4])}
            <blockquote><p>« {e(a['texte'])} »</p></blockquote>
            <p class="avis-carte__auteur">{e(a['auteur'])}<span>Recommandation publiée sur MonRendezVousVeto, {e(a['date'])}</span></p>
          </li>""" for i, a in enumerate(contenu["avis"]))
    return f"""
    <!-- Avis -->
    <section class="avis" id="avis" aria-labelledby="titre-avis">
      <div class="page avis__grille">
        <div class="note">
          <span class="etiquette">Ce qu'en disent les familles</span>
          <p class="note__chiffre" id="titre-avis"><span>4,8</span><small>/5</small></p>
          <p class="note__texte">Note moyenne sur <strong>345 avis Google</strong></p>
          <a class="lien-fleche" href="{CARTE}" target="_blank" rel="noopener">Lire les avis sur Google</a>
        </div>
        <ul class="avis__liste">{avis}
        </ul>
      </div>
    </section>"""


def section_fin_de_vie():
    return f"""
    <!-- Fin de vie : une section à part, sobre -->
    <section class="fin-de-vie" id="fin-de-vie" aria-labelledby="titre-fin-de-vie">
      <div class="page fin-de-vie__grille">
        <div>
          <span class="etiquette">Accompagnement de fin de vie</span>
          <h2 class="titre-section" id="titre-fin-de-vie">Dire au revoir à son compagnon.</h2>
        </div>
        <div class="fin-de-vie__texte">
          <p>Dire au revoir à son compagnon n'est pas chose facile, nous le savons. Notre équipe met tout en œuvre pour rendre ce dernier moment le plus doux possible, avec une approche empreinte d'amour et d'humanité. Nous serons là, avec vous, à toutes les étapes de ce cheminement difficile.</p>
          <p>Nous vous accueillerons avec empathie dans notre salle conçue spécialement pour les adieux. Cet endroit vous appartient : n'hésitez pas à nous faire part de toute demande particulière qui pourrait en faire un lieu de recueillement respectueux et personnalisé.</p>
          <p>Pour en parler, appelez-nous au <a href="tel:{TEL_LIEN}">{TEL}</a>.</p>
        </div>
      </div>
    </section>"""


def section_infos(contenu, photos):
    heures = "".join(f'<div data-jour="{i}"><dt>{j}</dt><dd>{h}</dd></div>' for i, (j, h) in enumerate(contenu["horaires"]))
    return f"""
    <!-- Infos pratiques et contact -->
    <section class="infos" id="infos" aria-labelledby="titre-infos">
      <div class="page">
        <div class="infos__tete">
          <span class="etiquette">Infos pratiques</span>
          <h2 class="titre-section" id="titre-infos">Nous trouver, nous joindre.</h2>
        </div>
        <div class="infos__grille">
          <div class="infos__bloc">
            <a class="infos__tel" href="tel:{TEL_LIEN}">{TEL}</a>
            <dl class="coordonnees">
              <div><dt>Adresse</dt><dd>6500, boul. Pierre-Bertrand, suite 100<br>Québec (Québec) G2J 1R4<br><span class="discret">Secteur Lebourgneuf</span><br><a href="{CARTE}" target="_blank" rel="noopener">Voir sur la carte</a></dd></div>
              <div><dt>Courriel</dt><dd><a href="mailto:{COURRIEL}">{COURRIEL}</a></dd></div>
              <div><dt>Langues</dt><dd>Français et anglais</dd></div>
              <div><dt>Accessibilité</dt><dd>Entrée, stationnement et toilettes accessibles en fauteuil roulant</dd></div>
              <div><dt>Urgences</dt><dd>Reçues pendant les heures d'ouverture : appelez-nous avant de venir.</dd></div>
            </dl>
          </div>
          <div class="infos__bloc">
            <h3>Heures d'ouverture</h3>
            <dl class="heures" data-heures>{heures}</dl>
            <figure class="forme forme--bas-gauche infos__photo">{photo(photos, 'hall-enseigne', "Le hall de la clinique et son enseigne lumineuse « nova ».", '(min-width: 960px) 30vw, 100vw')}</figure>
          </div>
          <div class="infos__bloc">
            <h3>Une question ?</h3>
            <p>Écrivez-nous : il nous fera plaisir de vous répondre dans les prochains jours. Pour toute situation urgente, appelez-nous.</p>
            <form class="formulaire formulaire--simple" action="https://formsubmit.co/{COURRIEL}" method="POST" novalidate data-formulaire>
              <input type="hidden" name="_subject" value="Question (site web)">
              <input type="hidden" name="_template" value="table">
              <input type="hidden" name="_captcha" value="false">
              <input type="hidden" name="_next" value="{DOMAINE}/merci.html" data-retour data-chemin="/merci.html">
              <input class="miel" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
              <p class="erreur" role="alert" data-erreur></p>
              <div class="champ"><label for="c-nom">Nom et prénom</label><input id="c-nom" name="Nom et prénom" type="text" autocomplete="name" required></div>
              <div class="champ"><label for="c-courriel">Courriel</label><input id="c-courriel" name="email" type="email" autocomplete="email" required></div>
              <div class="champ"><label for="c-tel">Téléphone <span>(facultatif)</span></label><input id="c-tel" name="Téléphone" type="tel" autocomplete="tel"></div>
              <div class="champ"><label for="c-message">Votre question</label><textarea id="c-message" name="Question" required></textarea></div>
              <div class="formulaire__pied"><button class="bouton" type="submit" data-envoyer>Envoyer</button></div>
            </form>
          </div>
        </div>
      </div>
    </section>"""


def accueil(contenu, photos):
    titre = "Nova Clinique Vétérinaire | Animaux domestiques et exotiques, Québec (Lebourgneuf)"
    desc = ("Clinique vétérinaire indépendante et familiale à Québec, secteur Lebourgneuf : chiens, chats et animaux exotiques "
            "(lapins, furets, oiseaux, reptiles, rongeurs). Dentisterie des lapins et des rongeurs. 4,8/5 sur 345 avis Google.")
    return tete(titre, desc, "/", schema=schema(contenu)) + entete() + f"""
  <main id="contenu">

    <!-- Héros -->
    <section class="hero" aria-labelledby="titre-principal">
      <div class="page hero__grille">
        <div class="hero__texte">
          <span class="etiquette">Clinique vétérinaire indépendante et familiale</span>
          <h1 id="titre-principal">Des poils, des plumes ou des écailles.</h1>
          <p class="chapeau">Nova soigne vos animaux de compagnie domestiques et exotiques, à Québec, dans le secteur Lebourgneuf.</p>
          <a class="preuve" href="#avis">
            <span class="preuve__icone" aria-hidden="true"><span class="quartier quartier--vert"></span><span class="quartier quartier--sauge"></span><span class="quartier quartier--moutarde"></span><span class="quartier quartier--orange"></span></span>
            <span class="preuve__note">4,8<small>/5</small></span>
            <span class="preuve__texte">345 avis Google</span>
          </a>
          <div class="hero__actions">
            {bouton_rdv()}
            <a class="bouton bouton--trait" href="tel:{TEL_LIEN}">{TEL}</a>
          </div>
        </div>
        <figure class="hero__photo forme forme--haut-gauche">
          {photo(photos, 'hero-catherine-pogona', 'Catherine Dubé, vétérinaire propriétaire, examine un pogona.', '(min-width: 960px) 52vw, 100vw', charge='eager')}
          <figcaption>Catherine Dubé, vétérinaire, et un patient pogona</figcaption>
        </figure>
      </div>
    </section>
{section_especes(contenu)}
{section_bande(contenu)}
{section_services(contenu, photos)}
{section_parcours()}
{section_apropos(contenu, photos)}
{section_equipe(photos)}
{section_avis(contenu)}
{section_fin_de_vie()}
{section_infos(contenu, photos)}
  </main>
""" + pied(contenu) + scripts("page", "especes", "formulaires")


def page_simple(contenu, titre, h1, texte, chemin):
    return tete(titre, texte, chemin, index=False) + entete("/") + f"""
  <main id="contenu" class="page simple">
    <span class="etiquette">Nova Clinique Vétérinaire</span>
    <h1>{h1}</h1>
    <p class="chapeau" data-message-merci>{texte}</p>
    <div class="simple__actions"><a class="bouton" href="/">Retour à l'accueil</a><a class="bouton bouton--trait" href="tel:{TEL_LIEN}">{TEL}</a></div>
  </main>
""" + pied(contenu, "/") + scripts("page", "merci")


def ecrire(chemin, texte):
    (RACINE / chemin).write_text(texte, encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    contenu, photos = charger()
    ecrire("index.html", accueil(contenu, photos))
    ecrire("merci.html", page_simple(contenu, "Merci | Nova Clinique Vétérinaire", "Merci, votre message est bien reçu.",
                                     "Nous vous répondrons dans les prochains jours. Pour toute situation urgente, appelez-nous.", "/merci.html"))
    ecrire("404.html", page_simple(contenu, "Page introuvable | Nova Clinique Vétérinaire", "Cette page n'existe plus.",
                                   "Le site a été refait : services, équipe, renouvellement de prescription et infos pratiques sont maintenant réunis sur l'accueil.", "/404.html"))
    ecrire("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{DOMAINE}/</loc></url>\n</urlset>\n')
    print("index.html, merci.html, 404.html et sitemap.xml générés.")


if __name__ == "__main__":
    main()
