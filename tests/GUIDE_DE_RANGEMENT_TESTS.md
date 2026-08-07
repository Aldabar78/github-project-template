# GUIDE DE RANGEMENT — tests

> Règles de rangement internes des tests généraux.

---

## Principe

Ce dossier accueille les tests qui couvrent le projet dans son ensemble, pas
les tests déjà pris en charge par un sous-dossier de test propre à un module
(par exemple ceux de `structure_site_internet/`).

## À placer ici

- tests unitaires et d'intégration généraux ;
- tests de cohérence documentaire (inventaires exacts, liens valides) ;
- scénarios de validation transverses au projet.

## À ne pas placer ici

- des tests déjà couverts par le sous-dossier de test propre d'un module
  spécifique ;
- de la documentation générale (→ `docs/`) ;
- des données de test sensibles ou réelles.

## Règles de nommage

Un projet dérivé choisit sa propre convention de nommage de fichiers de test
selon le langage et le framework retenus — non imposée par Fondation.

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble.

