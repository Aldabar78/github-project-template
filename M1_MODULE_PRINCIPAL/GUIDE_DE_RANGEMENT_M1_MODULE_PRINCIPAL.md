# STRUCTURE — M1_MODULE_PRINCIPAL
> Composition et structure du module principal

---

## Principe

Ce dossier reste centré sur le cœur fonctionnel du projet. Il ne doit jamais
devenir un fourre-tout qui accumule des éléments relevant d'autres
responsabilités.

## À placer ici

- le moteur ou la logique principale du projet ;
- le code central et sa configuration propre ;
- la documentation interne strictement liée au fonctionnement du module
  principal (pas la documentation générale du projet).

## À ne pas placer ici

- les plugins ou extensions optionnelles (→ `M4_PLUGINS/`) ;
- un deuxième bloc fonctionnel important mais non central (→
  `M2_MODULE_SECONDAIRE/`) ;
- des fonctions utiles mais non indispensables (→
  `M3_MODULE_COMPLEMENTAIRE/`) ;
- l'interface utilisateur ou le tableau de bord (→ `M_poste_de_pilotage/`) ;
- les logs d'exécution réels (→ `logs/`) ;
- les tests globaux du projet (→ `tests/`).

## Dépendances avec les autres modules

Le module principal peut être utilisé par les autres modules, mais ne doit
pas dépendre fortement d'eux : un module secondaire, complémentaire ou un
plugin désactivé ne doit jamais empêcher le module principal de fonctionner.

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble du rangement
de tout le dépôt.

