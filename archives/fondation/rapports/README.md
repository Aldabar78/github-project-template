# rapports

Statut : rempli.

Ce dossier contient les **rapports de chantier** produits pendant les
différentes passes de construction, nettoyage, migration et réconciliation
de Fondation.

## Ce que ces fichiers sont

- des comptes-rendus techniques d'une passe de travail donnée (ce qui a été
  trouvé, modifié, créé, laissé intact, vérifié) ;
- la trace détaillée qui justifie les décisions résumées dans
  `CHANGELOG.md` et dans le registre ADR
  (`docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`).

## Ce que ces fichiers ne sont pas

- **Ils ne constituent pas la documentation utilisateur principale.** Pour
  comprendre et utiliser Fondation, commencer par `README.md` et
  `START_HERE.md` à la racine du dépôt, pas par ce dossier.
- Ils ne remplacent pas les documents d'autorité (`docs/foundation_docs/`,
  `docs/LEGAL_ET_CONFORMITE/`, le registre ADR) : en cas de doute entre un
  rapport et un document d'autorité, le document d'autorité fait foi.

## Pourquoi ils sont conservés plutôt que supprimés

Un rapport supprimé fait perdre la raison d'une décision, pas seulement sa
trace. Ces 14 rapports servent uniquement à conserver la traçabilité des
passes de nettoyage, de migration et de réconciliation qui ont amené
Fondation à son état actuel — ils sont déplacés hors de la lecture
principale du dépôt, pas effacés.

## Rappel

Le nom public actif du projet reste **Fondation**. Certains de ces rapports
mentionnent des noms hérités (Gesyra, Gesyni, OpenMemo,
PROJECT_FOUNDATION_COMMON) parce qu'ils documentent des passes de
généricisation ou de clarification portant précisément sur ces noms — ce
sont des mentions historiques ou descriptives d'un travail déjà fait, pas
une indication que le projet actif porterait l'un de ces autres noms.

## Contenu

| Fichier | Passe documentée |
|---|---|
| `RAPPORT_COHERENCE_FONDATION.md` | Cohérence structure/nommage |
| `RAPPORT_REGLE_DOCUMENTAIRE.md` | Règle README/ORGANISATION/INVENTAIRE |
| `RAPPORT_CORRECTION_LIVRE_BLANC_ADR_FONDATION.md` | Livre blanc, ADR-0026, filiation PROJECT_FOUNDATION_COMMON |
| `RAPPORT_RENOMMAGE_MODULES.md` | Renommage réel des modules M1-M4 |
| `RAPPORT_AJOUT_MD_COMPLEMENTAIRES.md` | Fichiers communautaires GitHub, livre technique |
| `RAPPORT_MISE_A_JOUR_README_INVENTAIRES_ORGANISATION.md` | Mise à jour README/inventaires/organisation |
| `RAPPORT_REMPLISSAGE_README_ORGANISATION_INVENTAIRES.md` | Remplissage README/ORGANISATION/INVENTAIRE par dossier |
| `RAPPORT_VERIFICATION_FICHIERS_LEGAUX.md` | Vérification des clauses de non-responsabilité légales |
| `RAPPORT_GENERICISATION_DOCUMENTS_LEGAUX.md` | Généricisation des documents légaux Gesyra vers Fondation |
| `RAPPORT_LICENCE_APACHE2_ET_GUIDE_LICENCES.md` | Licence Apache-2.0 et guide de choix de licence |
| `RAPPORT_CLARIFICATION_PERIMETRE_LICENCE.md` | Périmètre de licence Fondation / Core Gesyra |
| `RAPPORT_BASE_MINIMALE_MD.md` | Base minimale pour les fichiers Markdown à compléter |
| `RAPPORT_CORRECTION_FINALE_COHERENCE_PUBLICATION.md` | Correction finale de cohérence avant publication |
| `RAPPORT_ANALYSE_FINALE_PUBLICATION.md` | Analyse finale, vérification et améliorations légères |
| `RAPPORT_DEPLACEMENT_RAPPORTS_VERIFICATION_PUBLIQUE.md` | Déplacement des rapports vers ce dossier et vérification des mentions publiques |
