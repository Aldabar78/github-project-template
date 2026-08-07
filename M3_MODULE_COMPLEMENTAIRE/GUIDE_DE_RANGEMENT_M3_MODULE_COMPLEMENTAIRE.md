# STRUCTURE — M3_MODULE_COMPLEMENTAIRE
> Composition et structure du module complémentaire

---

## Principe

Ce module accueille des fonctions utiles mais non indispensables, sans les
mélanger ni avec le cœur du projet ni avec les plugins optionnels purs.

## À placer ici

- exports avancés, rapports, automatisations, connecteurs non essentiels ;
- toute fonction qui apporte de la valeur sans faire partie de la conception
  centrale du projet.

## À ne pas placer ici

- le cœur fonctionnel (→ `M1_MODULE_PRINCIPAL/`) ;
- un deuxième bloc structurant important (→ `M2_MODULE_SECONDAIRE/`) ;
- une extension conçue pour être ajoutée/retirée librement (→ `M4_PLUGINS/`).

## Distinction complémentaire / plugin

Un module complémentaire fait partie de la conception du projet, même s'il
n'est pas indispensable. Un plugin n'a, par conception, aucun lien
obligatoire avec le reste : il peut être totalement absent sans changer la
façon dont le projet a été pensé.

## Dépendances

Un module complémentaire peut dépendre du module principal ou du module
secondaire. L'inverse doit rester exceptionnel : le cœur du projet ne doit
pas dépendre d'une fonction complémentaire pour fonctionner.

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble.

