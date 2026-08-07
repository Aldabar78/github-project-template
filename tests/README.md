# tests

> Tests du projet : scénarios de validation et fichiers de vérification.

---

## Rôle

`tests/` accueille les tests généraux d'un projet dérivé de Fondation : ce
qui vérifie qu'un comportement produit le résultat attendu.

## Types de tests possibles

- **tests unitaires** — vérifient une fonction ou un module isolé ;
- **tests d'intégration** — vérifient que plusieurs modules fonctionnent
  correctement ensemble ;
- **tests de validation documentaire** — vérifient la cohérence de la
  documentation elle-même (liens, inventaires exacts, absence de doublon).

Ce dossier n'impose aucun framework de test : le choix reste au projet
dérivé, selon son langage et ses besoins réels.

## Ce que ce dossier ne doit pas contenir

- les tests propres à un module spécifique déjà couverts par ce module lui-même
  (par exemple `structure_site_internet/site_internet/10_TESTS/` pour les
  tests spécifiques au site) ;
- de la documentation générale (→ `docs/`).

## État actuel dans ce dépôt

Ce dossier est un **emplacement modèle** : squelette documentaire uniquement,
aucun test réel n'est présent. Voir `STRUCTURE_TESTS.md`.

## Fichiers de repère

- `README.md` : ce fichier — rôle du dossier.
- `GUIDE_DE_RANGEMENT_TESTS.md` : règles humaines de rangement du dossier.
- `STRUCTURE_TESTS.md` : structure et inventaire du dossier.

