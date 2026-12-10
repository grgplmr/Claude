# Journal des interventions en production

Site : https://www.adnpiednoir.fr/ . Méthode : API REST WordPress en HTTPS, compte administrateur, mot de passe d'application (non stocké ici).

## 10/12/2026 : mise en place du logo (demande explicite du propriétaire)

État initial relevé avant écriture :
- Réglage `site_logo` : vide. Réglage `site_icon` : 0.
- Pièce d'en-tête `ipsum//header` : version d'origine du thème, aucune copie utilisateur.
- Médiathèque : 1 fichier, `logo-adn-pied-noir.jpg` (id 7, JPEG 1000 x 1000 px, fond crème, sans transparence), téléversé par le propriétaire.

Modifications effectuées :
1. Texte alternatif ajouté au média 7 : "ADN Pied-Noir, les racines en héritage : trois générations devant une maison à bougainvillier, face à la Méditerranée".
2. Nouveau média 8 : `favicon-adn-pied-noir-512.png` (512 x 512 px), recadrage de l'emblème du logo (maison, trois générations, arc solaire), sans retouche ni redessin. Texte alternatif "Icône ADN Pied-Noir".
3. Réglages : `site_logo` = 7, `site_icon` = 8.
4. Pièce d'en-tête `ipsum//header` : ajout du bloc `site-logo` (largeur 96 px, sans synchronisation d'icône) avant le titre du site.

Vérification (Playwright, site public non connecté) : logo affiché en 96 x 96 px, chargé, sur 390 px, 768 px et 1440 px. Des échecs de chargement intermittents ont été observés sur certaines requêtes du test (polices, scripts), absents au nouvel essai. Un essai a échoué avant de réussir au suivant, ce qui ne permet pas d'exclure un défaut intermittent côté serveur.

Constat : à 96 px, le texte du logo n'est pas lisible. Le titre du site reste affiché à côté. Une variante horizontale ou compacte du logo est recommandée.

## Retour arrière

- Logo et icône : réglages `site_logo` = null et `site_icon` = 0 (API REST, `POST /wp/v2/settings`), ou Apparence puis Éditeur.
- En-tête : supprimer la personnalisation de la pièce `header` (Éditeur, Pièces de modèle, Entête, "Effacer les personnalisations"), ce qui restaure le fichier du thème.
- Médias 7 et 8 : conservés (le 7 appartient au propriétaire).

## 10/12/2026 - Activation du thème adn-pied-noir 0.1.0

Autorisation explicite de l'utilisateur : activation du thème, création des pages, réglage de la page d'accueil, sur adnpiednoir.fr uniquement.

- Thème téléversé par l'utilisateur (wp-admin). Présence vérifiée (style.css servi, version 0.1.0).
- Pages créées : Accueil (ID 12, publiée), Journal (13, publiée), Notre histoire (14), Nos produits (15), Contact (16) en brouillon, sans contenu.
- Réglages : page_on_front = 12, page_for_posts = 13, show_on_front = page. Permaliens déjà en /%postname%/ (non modifiés).

### Incident (panne d'environ 20 minutes)

- Cause : j'ai modifié les options template et stylesheet via l'outil MCP, six appels lancés en parallèle. Seul template est passé (adn-pied-noir) tandis que stylesheet restait ipsum : erreur critique WordPress, MCP injoignable.
- Correction : requête SQL par l'utilisateur dans phpMyAdmin (base du site, table wpog_options), template remis à ipsum. Site de retour en 200.
- Activation refaite par le bouton Activer de wp-admin (opération atomique), après un aperçu en direct sans erreur.
- Règle retenue : ne jamais changer template et stylesheet un par un via les outils. Activer un thème uniquement par wp-admin.
- Pas de sauvegarde complète faite avant ces écritures (aucun outil disponible pour cela) : le site ne contenait qu'un article et une page d'exemple.

### Vérifications après activation

Accueil, Journal, article : HTTP 200. Accueil à 1440, 768 et 390 px : pas de débordement horizontal, pas d'erreur JavaScript, polices locales chargées (le test 768 px n'a pas confirmé le chargement des polices, à reprendre). Un 429 temporaire (limitation de débit) a faussé une première mesure à 390 px, refaite ensuite.

### Reste à faire

Titre et slogan du site ("My Blog" toujours affiché), liens du menu et du pied de page vers des pages inexistantes ou en brouillon (notre-histoire, nos-produits, contact, pages légales), exemples WordPress (Hello world!, Sample Page).
