# DESIGN.md : système graphique ADN Pied-Noir

Source : logo officiel, palette contractuelle, charte validée dans Notion (polices, signature), recherche Inspo (DESIGN_RESEARCH.md).

## Piste retenue : "Livre de famille"

Deux pistes comparées :
- A. "Livre de famille" : crème, serif italique, filets terracotta, asymétrie éditoriale.
- B. "Affiche vintage" : aplats de couleurs, typographie script (Lobster) en grand, ambiance étiquette rétro.

| Critère | A | B |
|---|---|---|
| Fidélité au logo (serif italique, aquarelle) | forte | faible : le script entre en conflit avec le logotype |
| Public (descendants, curiosité culturelle) | adaptée, sobre | risque de folklore et de cliché |
| Singularité | moyenne à forte (à contre-courant du sans-serif dominant) | forte mais datée |
| Lisibilité et accessibilité | très bonne | moyenne |
| Mobile, maintenance | simple | plus lourde |

Retenue : A. Lobster, validée dans Notion, est conservée en accent rare (étiquettes courtes), pas en titres.

## Couleurs

Valeurs officielles (inchangées) :

| Jeton | Valeur | Rôle |
|---|---|---|
| --color-terracotta | #AC391B | Identité, liens, boutons, filets |
| --color-brown | #542B13 | Texte, structure, pied de page |
| --color-blue | #287A9D | Respiration, grands aplats, éléments décoratifs |
| --color-gold | #EFA327 | Accents lumineux, fonds de mise en avant (jamais en texte) |
| --color-olive | #737B32 | Éléments secondaires, filets, fonds |
| --color-cream | #FAF4E7 | Fond principal |
| --color-rose | #C51B4D | Accent ponctuel, validé dans Notion, présent dans le logo (bougainvillier) ; à confirmer |

Contrastes mesurés (WCAG 2.2, rapport de luminance) :

| Combinaison | Rapport | Texte courant (4,5) | Grand texte et interface (3) |
|---|---|---|---|
| Brun sur crème | 11,06 | oui | oui |
| Terracotta sur crème | 5,71 | oui | oui |
| Rose sur crème | 5,27 | oui | oui |
| Crème sur terracotta | 5,71 | oui | oui |
| Brun sur ocre | 5,74 | oui | oui |
| Bleu sur crème | 4,39 | non | oui |
| Olive sur crème | 4,16 | non | oui |
| Ocre sur crème | 1,93 | non | non |
| Brun sur terracotta | 1,94 | non | non |
| Brun sur bleu | 2,52 | non | non |

Variantes tonales ajoutées pour l'accessibilité (documentées, hors palette officielle) :

| Jeton | Valeur | Usage | Rapport sur crème |
|---|---|---|---|
| --color-blue-text | #1F6180 | Bleu en texte courant | 6,22 |
| --color-olive-text | #5C6327 | Olive en texte courant | 5,86 |
| --color-terracotta-deep | #8F2F16 | Survol et focus des liens terracotta | 7,41 |

Règles : jamais de texte ocre sur crème ; jamais de brun sur terracotta ou sur bleu ; le bleu et l'olive en texte courant passent par leurs variantes.

Jetons sémantiques : background = crème ; surface = blanc cassé #FFFBF2 ; primary = terracotta ; secondary = brun ; accent = ocre ; text = brun ; muted = #6E5846 (contraste calculé sur crème : 6,09, conforme) ; border = brun à 20 % d'opacité ; focus = bleu-text avec contour 3 px ; success = olive-text ; warning = #8A5A00 (5,41) ; error = terracotta-deep.

## Typographie

- Titres : Cormorant Garamond, italique pour les titres de section et les citations, romain pour les très grands titres. Proche du logotype.
- Texte courant et interface : Montserrat.
- Accent : Lobster, usage rare et court.
- Polices hébergées localement (RGPD, performance), sous-ensemble latin avec accents français complets.
- Échelle fluide : base 18 px, rapport environ 1,25 ; titre d'accueil jusqu'à 5,5 rem, 2 à 3 lignes dans la première fenêtre.
- Interlignage : 1,6 pour le texte, 1,05 à 1,15 pour les grands titres.

## Espacement, grille, formes

- Rythme vertical unique entre sections : clamp(72px, 10vw, 140px). Marge latérale minimale 24 px sur mobile.
- Largeur de contenu : 1200 px ; texte : 68 caractères.
- Coins : 2 à 4 px (pas de grands arrondis). Pas d'ombres lourdes. Bordures par filets fins.
- Filet signature : trait terracotta fin, légèrement courbé à la manière du filet du logo, pour séparer les sections.
- Boutons : plein terracotta avec texte crème ; secondaire en contour brun ; taille tactile 44 px minimum.
- Mouvement : transitions de 150 à 250 ms, respect de prefers-reduced-motion.

## Logo

- Logo officiel conservé tel quel (JPEG 1000 x 1000 px, fond crème). Pas de redessin, pas de recoloration.
- En-tête : 96 px de large, avec le titre du site en texte à côté. Pied de page et accueil : grande taille.
- Favicon : recadrage de l'emblème, sans retouche.
- Besoin : variante horizontale ou compacte, et version à fond transparent.

## Photographie

Aucune photographie autorisée disponible à ce jour. Pas d'image de banque ni d'image générée présentée comme archive. Les mises en page prévoient des emplacements pour des documents fournis par le propriétaire, avec légende et provenance.

## Composition des pages

- Accueil : titre typographique, signature, logo, trois entrées (histoire, journal, produits).
- Contenu : colonne centrée, titres asymétriques (titre à gauche, texte à droite) pour les pages éditoriales.
- Journal : liste éditoriale par lignes, pas de grille de cartes identiques.
