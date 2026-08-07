# Sécurité

Ce fichier explique comment gérer la sécurité et les données sensibles dans un
dépôt basé sur Fondation.

## Ne jamais publier de secrets

Ne jamais committer, même par erreur :

- clés API ou jetons d'accès ;
- mots de passe ;
- fichiers `.env` ou toute variable d'environnement sensible ;
- exports privés de base de données ;
- données personnelles réelles (voir aussi `docs/LEGAL_ET_CONFORMITE/`) ;
- logs contenant des informations sensibles ;
- documents administratifs ou financiers privés.

## Rôle de `.gitignore`

Le fichier `.gitignore` à la racine du dépôt doit exclure ces éléments avant
tout commit. Vérifier régulièrement qu'il couvre bien les répertoires
susceptibles de contenir des données réelles (`logs/`,
`structure_site_internet/` si un projet dérivé y stocke des données, exports
locaux, fichiers de configuration locaux).

## Ce qui doit être exclu du dépôt public

- tout secret listé ci-dessus ;
- toute donnée personnelle réelle non anonymisée ;
- toute copie de conversation, note interne ou brouillon non destiné à la
  publication ;
- tout fichier de configuration contenant des identifiants réels.

## Avant publication GitHub

Avant de rendre un dépôt public :

- relire `.gitignore` et vérifier qu'il est à jour ;
- vérifier qu'aucune donnée personnelle réelle ne subsiste ;
- vérifier l'historique Git lui-même (un secret supprimé dans un commit
  ultérieur reste visible dans l'historique tant qu'il n'est pas purgé) ;
- vérifier que les documents légaux de `docs/LEGAL_ET_CONFORMITE/` sont
  cohérents avec ce qui sera réellement publié.

## Signaler une faille

- Adresse de contact sécurité : à compléter.

Ce fichier ne promet aucun délai de traitement et ne présuppose pas
l'existence d'une équipe de sécurité dédiée : chaque projet dérivé de
Fondation doit adapter cette section à son contexte réel avant publication.

## Rappel pour les projets dérivés

Ce fichier décrit des principes généraux. Un projet construit sur Fondation
doit le compléter avec ses propres règles spécifiques : type de données
traitées, hébergement, obligations réglementaires éventuelles, canal de
signalement réel.
