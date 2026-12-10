# État du projet : ADN Pied-Noir

Dernière mise à jour : 10/12/2026.

## Phase actuelle

Phase 0 (audit, accès) et phase 1 (contexte) : terminées dans la mesure des sources disponibles. Reprise possible à la phase 2 (recherche Inspo).

## Terminé et vérifié

- Inspo MCP : outils `mcp__inspo__*` visibles dans la session, appel `recommend` réel réussi.
- Notion MCP : base de suivi lue en entier (25 lignes) ; 3 pages détaillées lues (vides, propriétés seulement).
- Site public : HTTP 200, WordPress, thème et extensions détectés (voir PROJECT_CONTEXT.md).
- Dépôt Git : branche claude/stoic-curie-ca6i5o, historique de 2 commits (passes SEO).

## Blocages

| Blocage | Cause constatée | Ce qu'il faut |
|---|---|---|
| Autorisation de déploiement | Non donnée | Accord explicite du propriétaire sur le périmètre (voir ci-dessous) |
| Accès WordPress API | RÉSOLU en lecture : mot de passe d'application valide (compte administrateur, id 1), testé le 10/12/2026 sur l'API REST en HTTPS, lecture seule. Secret non stocké dans le dépôt | Révoquer ou régénérer le mot de passe à la fin du projet (il a été transmis dans la conversation) |
| Accès SSH / SFTP / WP-CLI | Aucune variable SSH_*, SFTP_*, aucune clé SSH ; outils ssh, sftp, rsync, lftp, wp-cli absents du conteneur | L'API REST ne permet pas d'envoyer les fichiers d'un thème personnalisé (seulement des extensions du répertoire officiel). Il faut SFTP/SSH, ou un téléversement du thème par l'administration WordPress |
| Logo officiel | Image reçue dans la conversation (10/12/2026) mais pas de fichier sur disque : je ne peux pas l'enregistrer depuis le chat | Envoyer le fichier d'origine (PNG haute définition, idéalement avec fond transparent) à placer dans assets/logo/, et si possible une variante horizontale ou compacte |
| Textes éditoriaux | Aucun texte validé | Texte "Notre histoire" et validation du ton |
| Mentions légales | Éditeur, contact, adresse non fournis | Informations de l'éditeur |
| Marque | Disponibilité juridique non confirmée (EUIPO, classes) | Décision du propriétaire sur la publication publique |

## Périmètre de déploiement proposé (à valider)

- Cible : https://www.adnpiednoir.fr/ uniquement, aucun autre site de l'hébergement.
- Actions : installation d'un thème bloc personnalisé, création des pages et menus, réglages de lecture et de permaliens, installation d'extensions gratuites (SEO, cache, sauvegarde) après validation de la liste.
- Avant toute écriture : sauvegarde complète (base et fichiers) hors du répertoire web, rollback documenté.
- Hors périmètre : DNS, certificats, comptes administrateurs existants, extension cookieadmin-pro (licence), dépenses.
- Indexation : site non indexable tant que la marque et les mentions légales ne sont pas validées.

## Décisions prises (réversibles)

- Architecture visée : thème bloc personnalisé (theme.json, templates, patterns), sans constructeur ni framework frontend. À confirmer par audit de l'hébergement.
- Palette : 6 couleurs contractuelles. Rose #C51B4D écarté pour l'instant.
- Polices : Cormorant Garamond, Montserrat, Lobster (validées dans Notion), hébergées localement.

## Prochaines actions

1. Obtenir l'autorisation de déploiement, le mode d'accès et le logo.
2. Phase 2 : recherche Inspo (8 à 15 références, DESIGN_RESEARCH.md).
3. Phase 3 : DESIGN.md avec contrastes WCAG calculés.
4. Phase 5 : prototype local de la page d'accueil, rendu et captures Playwright.

## Risques

- Publier un nom de marque non sécurisé juridiquement.
- Site vitrine sans photographies autorisées : risque de rendu générique.
- Faible demande marchande sur Google : le site doit surtout porter l'éditorial (voir docs/seo-passe2-synthese.md).
