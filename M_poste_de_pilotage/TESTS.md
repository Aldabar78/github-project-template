# Tests — M_poste_de_pilotage

> Stratégie de tests locale pour l'interface utilisateur ou le tableau de bord du projet.

---

## Objectif des tests

Vérifier que l'interface utilisateur ou le tableau de bord du projet se comporte comme attendu, séparément de la stratégie
de tests générale du projet (voir `tests/` à la racine et
`docs/foundation_docs/15_TESTS_0.md` si applicable).

## Types de tests possibles

- tests unitaires (une fonction ou un composant isolé) ;
- tests d'intégration (interaction avec d'autres dossiers du projet) ;
- tests de non-régression (une évolution ne casse pas un comportement déjà
  validé).

## Tests à prévoir (spécifiques à ce dossier)

- L'interface affiche correctement l'état réel du projet.
- L'interface ne modifie jamais silencieusement des données sans action explicite de l'utilisateur.

## Tests déjà existants

Aucun à ce stade : ce dossier est un emplacement modèle, sans contenu
applicatif réel (voir l'inventaire de ce dossier).

## Critères de validation

- [ ] Le résultat attendu est écrit avant l'exécution du test, pas après
      coup pour justifier un résultat obtenu.
- [ ] Un test qui échoue produit une trace claire (attendu / obtenu /
      conditions).

## Limites

Ce fichier ne prescrit aucun framework de test : le choix reste au projet
dérivé, selon son langage et ses besoins réels.

---

## Consigne pour Claude ou l'utilisateur

Avant de compléter ce fichier :

- relire `README.md` de ce dossier ;
- relire l'inventaire de ce dossier pour connaître le contenu réel à
  tester ;
- ne pas inventer de test sur un contenu qui n'existe pas encore.
