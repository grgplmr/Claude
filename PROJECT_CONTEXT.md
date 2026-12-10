# Contexte projet : ADN Pied-Noir

Dernière mise à jour : 10/12/2026 (phase 0 et 1).

## Faits confirmés (sources lues)

Source Notion : base "ADN Pied-Noir - Suivi du projet" (25 lignes, aucune sous-page avec contenu, pas de pièce jointe).

- Marque textile : produits dérivés (t-shirts, mugs, casquettes, sweats) vendus via Spreadshirt (priorité) et Amazon Merch on Demand (compte suspendu, réactivation demandée le 10/12/2026, relance proposée le 17/12/2026). Redbubble reporté.
- Nom "ADN Pied-Noir" retenu. Disponibilité juridique NON confirmée : INPI vérifié par le porteur le 10/12/2026 (marque non enregistrée), EUIPO et classes pertinentes non confirmés.
- Domaine adnpiednoir.fr acheté. Hébergement O2Switch, WordPress vierge installé par le propriétaire.
- Signature : "Les racines en héritage".
- Charte validée (Notion, ordre 5) : héritage méditerranéen vintage. Polices Cormorant Garamond, Montserrat, Lobster. Vectorisation fidèle et déclinaisons techniques du logo restant à faire.
- Logo retenu : "logo original familial avec silhouettes, Méditerranée et racines", choisi parmi 10 propositions. Bibliothèque hébergée dans ChatGPT (lien dans Notion, non accessible depuis ici).
- Décision du 10/12/2026 (dépôt, docs/site-vitrine-plan.md) : démarrer par une vitrine, galerie plus tard, boutique indépendante ultérieure.

## Site existant (audit lecture seule, 10/12/2026)

- HTTP 200, serveur o2switch-PowerBoost-v3, WordPress 7.2 (balise generator).
- Titre "My Blog - My WordPress Blog", un seul article "Hello world!".
- Thème actif détecté : "ipsum". Extensions détectées dans le HTML : cookieadmin, cookieadmin-pro.
- /wp-json/ répond 404 ; l'API REST répond via ?rest_route=/ (permaliens simples).
- robots.txt, sitemap.xml et wp-sitemap.xml : 404.
- Audit API (compte administrateur, lecture seule) : thèmes ipsum (actif), twentytwentyfive, twentytwentyfour, twentytwentythree ; extensions cookieadmin et cookieadmin-pro (actives, v1.2.7) ; 1 page, 1 article, 0 média, 1 utilisateur ; langue fr_FR ; accueil = derniers articles (aucune page d'accueil statique).
- Conclusion : site pratiquement vide, rien d'évident à préserver, à confirmer par audit admin (utilisateurs, extensions, réglages).

## Contradictions et écarts à trancher

1. Palette : la consigne du projet fixe 6 couleurs contractuelles. Notion en valide 7 (ajout du rose #C51B4D, que docs/site-vitrine-plan.md reprend aussi). Le logo reçu le 10/12/2026 montre ce rose : c'est celui des fleurs de bougainvillier. Position retenue : les 6 couleurs structurent le site ; le rose n'est utilisé qu'en accent ponctuel, à confirmer par le propriétaire.

## Logo officiel reçu (analyse visuelle du 10/12/2026)

- Format : image carrée raster, style aquarelle, fond crème proche de #FAF4E7. Pas de fichier disponible sur disque à ce jour.
- Composition : de gauche à droite, une maison blanche à toit de tuiles terracotta, volets bleus et bougainvillier rose ; trois silhouettes de générations (homme à casquette plate, femme au chignon, enfant) en dégradé terracotta vers ocre ; une baie avec une ville à flanc de colline surmontée d'une église, mer bleue et soleil couchant ; un grand arc doré au-dessus.
- Texte : "ADN" en terracotta et "Pied-Noir" en brun profond, serif italique à fort contraste ; filet courbe brun-orangé ; signature italique "Les racines en héritage" ; en bas, branches d'olivier avec olives et racines.
- Symbolique : transmission entre générations, maison, Méditerranée, racines.
- Écart avec Notion : le logotype est un serif italique, proche de Cormorant Garamond ; Montserrat et Lobster ne figurent pas dans le logo.
- Limites techniques : logo très détaillé et carré, donc illisible à petite taille dans un en-tête. Il faut soit une variante horizontale ou compacte fournie par le propriétaire, soit un recadrage du seul emblème, sans redessiner ni déformer le logo.
2. Calendrier : Notion classe "Créer un site WordPress" en priorité basse, "boutique reportée". Le dépôt (même date) décide de démarrer une vitrine. Position retenue : la vitrine est dans le périmètre, pas la boutique.
3. Les mentions "ADN Pied-Noir" et textes de marque : le plan du dépôt recommande la prudence avant publication publique tant que la disponibilité de la marque n'est pas vérifiée.

## Informations manquantes

- Fichier du logo officiel (SVG ou PNG haute définition) et ses variantes. Absent de Notion et du dépôt.
- Textes de la page "Notre histoire" (à fournir ou valider par le propriétaire). Aucun texte validé dans Notion.
- Éditeur du site, adresse, contact, hébergeur : pour les mentions légales (hébergeur O2Switch indiqué, reste à fournir).
- Photographies autorisées et leur provenance : aucune disponible.
- Liens Spreadshirt de la boutique à citer.
- Accès techniques (voir PROJECT_STATE.md).

## Hypothèses (non validées)

- Public : personnes d'origine pied-noire et leurs descendants, curieux de culture et de cuisine, acheteurs de cadeaux. Basé sur la synthèse SEO (docs/seo-passe2-synthese.md), pas sur un document de stratégie.
- Les "3 piliers : mémoire, transmission, humour" du plan sont une proposition du dépôt, pas une décision Notion.

## Boutique Spreadshop (information fournie par le porteur du projet, 10/12/2026)

- Identifiant de boutique Spreadshop : 1603236 (information publique, non secrète).
- URL : https://adn-pied-noir.myspreadshop.fr/
- Intégration prévue : plugin WordPress officiel Spreadshop (gratuit) avec le shortcode [spreadshop] sur la page Boutique. À tester sur WordPress 7.2 avant toute installation en production (les sources consultées datent en partie de 2019).
- Non vérifié depuis le conteneur : l'URL de la boutique répond HTTP 403 aux requêtes automatisées (protection côté hébergeur ou proxy). Existence, contenu et réglages de la boutique à confirmer par le porteur du projet.
- À confirmer : vendeur de référence, conditions générales de vente et retours fournis par Spreadshirt ou à rédiger, déclaration des cookies tiers dans CookieAdmin.
