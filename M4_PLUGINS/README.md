# M4_PLUGINS

> Extensions optionnelles, activables selon les besoins du projet.

---

## Rôle

`M4_PLUGINS/` contient les plugins ou extensions du projet. Un plugin, par
définition, n'est **jamais indispensable** au fonctionnement de base : le
projet doit continuer à fonctionner si un plugin est absent ou désactivé.

## Quand utiliser ce dossier

Pour toute fonctionnalité conçue dès le départ pour être ajoutée, retirée ou
remplacée librement, sans lien de conception obligatoire avec le reste du
projet (voir la distinction avec `M3_MODULE_COMPLEMENTAIRE/` dans son propre
README).

## Ce que ce dossier contient (dans un projet réel)

- un sous-dossier par plugin, si plusieurs plugins existent ;
- pour chaque plugin : son rôle, ses dépendances propres, sa méthode
  d'activation.

## Ce que ce dossier ne doit pas contenir

- le cœur fonctionnel du projet (→ `M1_MODULE_PRINCIPAL/`) ;
- un module important mais non optionnel (→ `M2_MODULE_SECONDAIRE/` ou
  `M3_MODULE_COMPLEMENTAIRE/`) ;
- la documentation générale du projet (→ `docs/`).

## État actuel dans ce dépôt

Ce dossier est un **emplacement modèle** : squelette documentaire uniquement,
aucun plugin réel n'existe encore. Voir `STRUCTURE_M4_PLUGINS.md`.

## Fichiers de repère

- `README.md` : ce fichier — rôle du dossier.
- `GUIDE_DE_RANGEMENT_M4_PLUGINS.md` : structure et composition du dossier.
- `STRUCTURE_M4_PLUGINS.md` : structure et inventaire du dossier.

