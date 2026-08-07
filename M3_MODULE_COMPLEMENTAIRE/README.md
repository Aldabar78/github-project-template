# M3_MODULE_COMPLEMENTAIRE

> Module complémentaire : fonctions utiles mais non indispensables au cœur.

---

## Rôle

`M3_MODULE_COMPLEMENTAIRE/` accueille des fonctions **utiles mais moins
centrales** que le module principal ou le module secondaire. Exemples
possibles : exports avancés, génération de rapports, outils complémentaires,
automatisations, connecteurs non essentiels.

## Quand utiliser ce dossier

Quand une fonctionnalité apporte une réelle valeur au projet, sans faire
partie de son cœur ni constituer un deuxième bloc structurant au niveau de
`M2_MODULE_SECONDAIRE/`.

## Différence avec un plugin (`M4_PLUGINS/`)

- Un élément de `M3_MODULE_COMPLEMENTAIRE/` fait partie du projet tel qu'il
  est pensé, même s'il n'est pas indispensable.
- Un plugin (`M4_PLUGINS/`) est conçu pour être ajouté, retiré ou remplacé
  librement, sans lien de conception avec le reste du projet.

En cas de doute : si l'élément peut être totalement absent sans que cela
change la conception du projet, c'est un plugin, pas un module complémentaire.

## Ce que ce dossier ne doit pas contenir

- le cœur fonctionnel (→ `M1_MODULE_PRINCIPAL/`) ;
- un deuxième bloc structurant important (→ `M2_MODULE_SECONDAIRE/`) ;
- des plugins optionnels purs (→ `M4_PLUGINS/`) ;
- la documentation générale du projet (→ `docs/`).

## État actuel dans ce dépôt

Ce dossier est un **emplacement modèle** : squelette documentaire uniquement,
aucun contenu applicatif réel. Voir
`STRUCTURE_M3_MODULE_COMPLEMENTAIRE.md`.

## Fichiers de repère

- `README.md` : ce fichier — rôle du dossier.
- `GUIDE_DE_RANGEMENT_M3_MODULE_COMPLEMENTAIRE.md` : structure et composition du dossier.
- `STRUCTURE_M3_MODULE_COMPLEMENTAIRE.md` : structure et inventaire du dossier.

