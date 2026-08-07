# M1_MODULE_PRINCIPAL

> Module principal du projet : point d'entrée du cœur fonctionnel.

---

## Rôle

`M1_MODULE_PRINCIPAL/` accueille le **module principal** d'un projet construit
avec Fondation : la partie centrale, celle sans laquelle le projet n'a pas
vraiment de sens. C'est ici que se place le cœur applicatif ou fonctionnel —
moteur principal, logique métier, contenu essentiel du projet, selon la
nature du projet dérivé.

## Quand utiliser ce dossier

Dès qu'un projet dérivé de Fondation a un cœur fonctionnel identifiable :
c'est ici qu'il se place, avant tout découpage en modules secondaires ou
complémentaires.

## Ce que ce dossier contient (dans un projet réel)

- le moteur ou la logique principale du projet ;
- le code central ;
- la configuration strictement nécessaire à ce cœur.

## Ce que ce dossier ne doit pas contenir

- les plugins ou extensions optionnelles (→ `M4_PLUGINS/`) ;
- la documentation générale du projet (→ `docs/`) ;
- les logs d'exécution (→ `logs/`) ;
- les tests globaux du projet (→ `tests/`) ;
- l'interface utilisateur ou le tableau de bord (→ `M_poste_de_pilotage/`).

## État actuel dans ce dépôt

Ce dossier est un **emplacement modèle** : squelette documentaire uniquement,
aucun contenu applicatif réel. Voir `STRUCTURE_M1_MODULE_PRINCIPAL.md` pour
le détail exact de ce qui est présent.

## Fichiers de repère

- `README.md` : ce fichier — rôle du dossier.
- `GUIDE_DE_RANGEMENT_M1_MODULE_PRINCIPAL.md` : structure et composition du dossier.
- `STRUCTURE_M1_MODULE_PRINCIPAL.md` : structure et inventaire du dossier.

