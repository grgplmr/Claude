# CLAUDE.md : ADN Pied-Noir

Site vitrine WordPress de la marque textile ADN Pied-Noir, https://www.adnpiednoir.fr/ (hébergement O2Switch). Signature : "Les racines en héritage".

## Fichiers de référence

- PROJECT_CONTEXT.md : faits, contradictions, manques.
- PROJECT_STATE.md : phase, blocages, prochaines actions. Mettre à jour après chaque phase.
- docs/site-vitrine-plan.md : plan et arborescence v1.
- docs/seo-passe1-synthese.md et docs/seo-passe2-synthese.md : données SEO.

## Règles

- Aucun secret dans le dépôt, Notion, les rapports ou les captures. Variables attendues : WP_URL, WP_USERNAME, WP_APP_PASSWORD, SSH_HOST, SSH_PORT, SSH_USER, SSH_KEY_PATH, WP_INSTALL_PATH (voir .env.example quand il existera).
- Palette contractuelle : #AC391B, #542B13, #287A9D, #EFA327, #737B32, #FAF4E7. Ne pas modifier le logo officiel.
- Notion en lecture seule. Aucune écriture en production sans autorisation explicite et sauvegarde vérifiée.
- Ne rien inventer : histoire, témoignages, chiffres, mentions légales.
- Style des textes : français avec accents complets, pas de tirets cadratins, pas d'emoji.

## Outils

- Inspo MCP : `recommend`, `search_screens`, `get_screen`, `get_design_system`. Budget conseillé : un `recommend`, une ou deux recherches, `get_screen` sur 3 à 5 références.
- Branche de développement : claude/stoic-curie-ca6i5o.
