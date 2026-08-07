# logs

> Journaux d'exécution, rapports techniques et traces temporaires.

---

## Rôle

`logs/` est l'emplacement prévu pour les journaux produits par un projet
dérivé de Fondation lors de son exécution : traces techniques, rapports
d'erreurs, journaux d'activité.

## Ce que ce dossier ne doit jamais contenir

- des secrets (clés, mots de passe, jetons) ;
- des données personnelles réelles non anonymisées ;
- tout contenu sensible qui ne devrait pas se retrouver dans un dépôt publié.

Voir `.github/SECURITY.md` pour les règles générales de gestion des données
sensibles.

## Publication

Les **vrais** fichiers de logs ne doivent pas nécessairement être publiés sur
GitHub. Ce dossier peut contenir des modèles ou exemples de format de log,
mais les journaux réels d'un projet en fonctionnement doivent être exclus via
`.gitignore`. Vérifier la cohérence entre ce dossier et `.gitignore` avant
toute publication.

## État actuel dans ce dépôt

Ce dossier est un **emplacement modèle** : squelette documentaire uniquement,
aucun journal réel n'est présent. Voir `STRUCTURE_LOGS.md`.

## Fichiers de repère

- `README.md` : ce fichier — rôle du dossier.
- `GUIDE_DE_RANGEMENT_LOGS.md` : règles humaines de rangement du dossier.
- `STRUCTURE_LOGS.md` : structure et inventaire du dossier.

