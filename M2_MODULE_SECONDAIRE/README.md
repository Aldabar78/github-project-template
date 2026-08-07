# M2_MODULE_SECONDAIRE

> Module secondaire : deuxième bloc fonctionnel important, distinct du cœur.

---

## Rôle

`M2_MODULE_SECONDAIRE/` accueille un module **important mais non central** :
une responsabilité fonctionnelle qui mérite d'être isolée du module
principal, sans être elle-même le cœur du projet. Exemples possibles selon le
projet dérivé : synchronisation, import/export, interface secondaire,
traitement complémentaire, couche de gestion, module d'administration.

## Quand utiliser ce dossier

Quand un projet comporte un deuxième bloc structurant, suffisamment
substantiel pour mériter son propre espace plutôt que d'être ajouté au
module principal.

## Ce que ce dossier ne doit pas contenir

- le cœur fonctionnel du projet (→ `M1_MODULE_PRINCIPAL/`) ;
- des fonctions complémentaires mineures (→ `M3_MODULE_COMPLEMENTAIRE/`) ;
- des plugins optionnels purs (→ `M4_PLUGINS/`) ;
- la documentation générale (→ `docs/`).

Ce dossier ne doit pas devenir un fourre-tout : s'il accumule des éléments
sans lien évident entre eux, c'est le signe qu'il faut soit le découper, soit
reclasser une partie de son contenu ailleurs.

## État actuel dans ce dépôt

Ce dossier est un **emplacement modèle** : squelette documentaire uniquement,
aucun contenu applicatif réel. Voir `STRUCTURE_M2_MODULE_SECONDAIRE.md`.

## Fichiers de repère

- `README.md` : ce fichier — rôle du dossier.
- `GUIDE_DE_RANGEMENT_M2_MODULE_SECONDAIRE.md` : structure et composition du dossier.
- `STRUCTURE_M2_MODULE_SECONDAIRE.md` : structure et inventaire du dossier.

