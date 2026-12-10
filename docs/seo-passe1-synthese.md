# Passe 1 SEO : synthèse (10/12/2026)

Données : DataForSEO, Google France, langue fr. Fichiers : `data/seo/raw/` (brut condensé) et `data/seo/processed/2026-12-10_mots-cles_passe1.csv` (tableau fusionné, champ vide = pas de donnée).

## Ce que disent les données

- 45 requêtes testées. 9 seulement ont un volume mesuré. Les 36 autres, dont toutes les requêtes produit exactes (t-shirt, sweat, mug, casquette pied-noir), sont sous le seuil de mesure de Google.
- Demande mesurée :
  - "pied noir" : 8 100 recherches par mois, intention informationnelle (98 %). Terme ambigu, il ne vise pas que la communauté.
  - "origine pied noir" : 720 par mois, informationnel.
  - "pataouète" : 260 par mois, informationnel.
  - "cadeau pied noir" : 30 par mois, CPC 0,61 EUR, le seul signal d'achat chiffré.
  - "humour pied noir" : 20 par mois, difficulté 52.
- "kémia" (1 900) et "calentita" (260) sont détectés en hongrois et en espagnol. À ne pas utiliser comme signal pied-noir sans vérification de la SERP.
- La difficulté renvoyée (0 pour "pied noir", "pataouète") est incohérente avec une vraie SERP. Ne pas la lire comme "facile".
- Les intentions "transactionnelles" sur des requêtes sans volume sont des probabilités de modèle, pas de la demande réelle.

## Lecture critique

1. Google ne mesure pas la demande produit sur ce créneau. Cela ne prouve pas qu'elle est nulle : elle peut passer par la recherche interne Amazon et Spreadshirt, par les réseaux et par le bouche-à-oreille.
2. Les volumes mesurés sont culturels (origine, langage, humour). Cela favorise un site vitrine éditorial plutôt qu'un catalogue.
3. Ne pas décider les 10 premiers designs sur ces seules données. Les croiser avec l'étude concurrentielle et la recherche interne des plateformes.

## Suites proposées (budget restant estimé 4,87 USD)

- Passe 2 : suggestions longue traîne autour de "pied noir", "pataouète", "origine pied noir" (Labs keyword suggestions, quelques centimes).
- Volumes Amazon France, si la localisation est supportée par l'endpoint Amazon de DataForSEO. À tester sur un petit lot.
- Contrôle manuel de la SERP "t shirt pied noir" pour identifier les acteurs en place (une requête SERP live, coût faible).
