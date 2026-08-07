# STRUCTURE — M2_MODULE_SECONDAIRE
> Composition et structure du module secondaire

---

## Principe

Ce module isole une responsabilité fonctionnelle importante mais distincte du
cœur du projet, pour ne pas surcharger `M1_MODULE_PRINCIPAL/`.

## À placer ici

- le code et la logique propres à cette responsabilité secondaire ;
- la configuration et la documentation interne spécifiques à ce module.

## À ne pas placer ici

- le cœur fonctionnel du projet (→ `M1_MODULE_PRINCIPAL/`) ;
- des fonctions utiles mais mineures (→ `M3_MODULE_COMPLEMENTAIRE/`) ;
- des extensions optionnelles (→ `M4_PLUGINS/`).

## Critères pour décider qu'un élément appartient à ce module

- il constitue un deuxième bloc structurant du projet, pas une simple
  fonction annexe ;
- il pourrait, en théorie, être développé ou remplacé indépendamment du
  module principal ;
- il n'est pas optionnel au point de pouvoir être désactivé sans affecter le
  fonctionnement attendu du projet (sinon, c'est un plugin).

## Dépendances

Éviter les dépendances circulaires avec `M1_MODULE_PRINCIPAL/` : ce module
peut dépendre du module principal, mais l'inverse doit rester exceptionnel et
justifié.

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble.

