# Structure générale du module

## Logique générale

- un dossier pour la base de données (`base_de_donnees/`) ;
- un dossier pour le site internet (`site_internet/`) ;
- une séparation claire entre ce qui est public et ce qui est privé ;
- une séparation claire entre code, données, documentation, logs, configuration, sécurité, RGPD et maintenance ;
- aucune technologie imposée ;
- aucun secret dans le dépôt ;
- aucune donnée personnelle réelle.

## Règle commune à tout le module

Chaque dossier important contient au minimum trois fichiers :

- `README.md` : explique à quoi sert le dossier ;
- `STRUCTURE_*.md` : décrit automatiquement la structure du dossier et sert d’inventaire technique lisible lorsqu’une structure locale est générée ;
- `ARCHITECTURE_DOCS_MODULE.md` : explique l'organisation interne et les règles à respecter.

## Pourquoi cette séparation

- pour qu'une personne qui reprend le projet plus tard comprenne immédiatement où chercher ;
- pour qu'un problème de sécurité, de logs ou de RGPD ne soit jamais « oublié faute de dossier prévu » ;
- pour que le passage d'une idée à un vrai développement se fasse sans tout redécouper.

## Ce qui n'est pas figé

Rien dans ce module n'est obligatoire à 100 %. Un petit projet peut :

- ne pas utiliser certains dossiers (ils resteront simplement vides, avec leurs trois fichiers) ;
- fusionner certains dossiers si cela reste clair ;
- adapter les noms au vocabulaire du projet final.

Ce qui ne doit pas changer, c'est l'esprit : rien d'essentiel ne doit être oublié faute d'un endroit prévu pour l'écrire.
