# Structure générale du projet

Cette structure présente l’arborescence du projet.

<!-- STRUCTURE_AUTO_DEBUT -->

## Résumé

- **Taille totale :** 3.22 Mo
- **Fichiers :** 311
- **Répertoires :** 111
- **Dernière modification :** 07/08/2026 15:11

## Arborescence

```text
fondation/
                                                             TAILLE    MODIFIÉ
├── .github/                                                15.9 Ko    07/08/2026 15:11
│   ├── ISSUE_TEMPLATE/                                     3.17 Ko    07/08/2026 15:11
│   ├── CODE_OF_CONDUCT.md                                  1.62 Ko    07/08/2026 15:11
│   ├── CONTRIBUTING.md                                     3.66 Ko    07/08/2026 15:11
│   ├── pull_request_template.md                            1.52 Ko    07/08/2026 15:11
│   ├── README.md                                           2.22 Ko    07/08/2026 15:11
│   ├── SECURITY.md                                         2.18 Ko    07/08/2026 15:11
│   └── SUPPORT.md                                          1.51 Ko    07/08/2026 15:11
├── archives/                                               20.5 Ko    07/08/2026 15:11
│   ├── fondation/                                          19.2 Ko    07/08/2026 15:11
│   ├── INVENTAIRE_ARCHIVES.md                                535 o    07/08/2026 15:11
│   └── README.md                                             799 o    07/08/2026 15:11
├── docs/                                                   1.20 Mo    07/08/2026 15:11
│   ├── foundation_docs/                                    1011 Ko    07/08/2026 15:11
│   ├── LEGAL_ET_CONFORMITE/                                 136 Ko    07/08/2026 15:11
│   ├── livre_blanc/                                        45.3 Ko    07/08/2026 15:11
│   ├── livre_technique/                                    4.12 Ko    07/08/2026 15:11
│   ├── suivi_projet/                                       3.62 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        2.09 Ko    07/08/2026 15:11
│   ├── METHODOLOGIE_DOCS.md                                1.64 Ko    07/08/2026 15:11
│   ├── README.md                                           1.75 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.92 Ko    07/08/2026 15:11
│   ├── SUIVI_ADAPTATION_PROJET.md                          7.69 Ko    07/08/2026 15:11
│   ├── SUIVI_FINALISATION_FONDATION.md                     8.72 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.56 Ko    07/08/2026 15:11
├── guide_utilisateur/                                      1.75 Mo    07/08/2026 15:11
│   ├── 01_PAR_OU_COMMENCER.md                              1.96 Ko    07/08/2026 15:11
│   ├── 02_ADAPTER_FONDATION_A_MON_PROJET.md                2.89 Ko    07/08/2026 15:11
│   ├── 03_FICHIERS_A_COMPLETER.md                          2.13 Ko    07/08/2026 15:11
│   ├── 04_GITIGNORE.md                                     5.37 Ko    07/08/2026 15:11
│   ├── 05_LICENCE_ET_SIGNATURE.md                          2.12 Ko    07/08/2026 15:11
│   ├── 06_UTILISER_AVEC_CLAUDE_OU_IA.md                    1.88 Ko    07/08/2026 15:11
│   ├── 07_CHECKLIST_AVANT_PREMIER_COMMIT.md                1.36 Ko    07/08/2026 15:11
│   ├── 08_FAQ.md                                           2.73 Ko    07/08/2026 15:11
│   ├── README.md                                           2.92 Ko    07/08/2026 15:11
│   └── schema_fondation.png                                1.73 Mo    07/08/2026 15:11
├── logs/                                                   6.69 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.17 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_LOGS.md                          1.16 Ko    07/08/2026 15:11
│   ├── README.md                                           1.30 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.48 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.58 Ko    07/08/2026 15:11
├── M1_MODULE_PRINCIPAL/                                    7.22 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.20 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_M1_MODULE_PRINCIPAL.md           1.33 Ko    07/08/2026 15:11
│   ├── README.md                                           1.58 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.52 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.60 Ko    07/08/2026 15:11
├── M2_MODULE_SECONDAIRE/                                   7.25 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.22 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_M2_MODULE_SECONDAIRE.md          1.29 Ko    07/08/2026 15:11
│   ├── README.md                                           1.56 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.56 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.63 Ko    07/08/2026 15:11
├── M3_MODULE_COMPLEMENTAIRE/                               7.53 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.23 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_M3_MODULE_COMPLEMENTAIRE.md      1.30 Ko    07/08/2026 15:11
│   ├── README.md                                           1.75 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.57 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.68 Ko    07/08/2026 15:11
├── M4_PLUGINS/                                             6.86 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.18 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_M4_PLUGINS.md                    1.15 Ko    07/08/2026 15:11
│   ├── README.md                                           1.44 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.51 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.58 Ko    07/08/2026 15:11
├── M_poste_de_pilotage/                                    7.13 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.20 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_M_POSTE_DE_PILOTAGE.md           1.14 Ko    07/08/2026 15:11
│   ├── README.md                                           1.65 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.52 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.62 Ko    07/08/2026 15:11
├── structure_site_internet/                                85.5 Ko    07/08/2026 15:11
│   ├── base_de_donnees/                                    12.5 Ko    07/08/2026 15:11
│   ├── site_internet/                                      47.2 Ko    07/08/2026 15:11
│   ├── ARCHITECTURE_STRUCTURE_SITE_INTERNET.md             1.80 Ko    07/08/2026 15:11
│   ├── CHECKLIST_AVANT_MISE_EN_LIGNE.md                    2.01 Ko    07/08/2026 15:11
│   ├── DECISIONS_A_PRENDRE_PLUS_TARD.md                    1.35 Ko    07/08/2026 15:11
│   ├── GLOSSAIRE_SIMPLE.md                                 2.56 Ko    07/08/2026 15:11
│   ├── GUIDE_DEMARRAGE_DEBUTANT.md                         2.49 Ko    07/08/2026 15:11
│   ├── MODELE_GITIGNORE_A_ADAPTER.md                         774 o    07/08/2026 15:11
│   ├── README.md                                           3.83 Ko    07/08/2026 15:11
│   ├── README_DOUBLONS_INTENTIONNELS.md                    2.12 Ko    07/08/2026 15:11
│   ├── REGLES_GENERALES_LOGS_ERREURS.md                    2.45 Ko    07/08/2026 15:11
│   ├── REGLES_GENERALES_RGPD.md                            2.27 Ko    07/08/2026 15:11
│   ├── REGLES_GENERALES_SECURITE.md                        1.63 Ko    07/08/2026 15:11
│   └── SYNTHESE_MODULE_SITE_BD.md                          2.55 Ko    07/08/2026 15:11
├── templates/                                              10.9 Ko    07/08/2026 15:11
│   └── foundation_project.yaml                             10.9 Ko    07/08/2026 15:11
├── tests/                                                  6.48 Ko    07/08/2026 15:11
│   ├── CHANGELOG.md                                        1.16 Ko    07/08/2026 15:11
│   ├── GUIDE_DE_RANGEMENT_TESTS.md                           998 o    07/08/2026 15:11
│   ├── README.md                                           1.35 Ko    07/08/2026 15:11
│   ├── ROADMAP.md                                          1.44 Ko    07/08/2026 15:11
│   └── TESTS.md                                            1.54 Ko    07/08/2026 15:11
├── .gitignore                                              3.00 Ko    07/08/2026 15:11

├── AGENTS.md                                               3.70 Ko    07/08/2026 15:11

├── CHANGELOG.md                                              269 o    07/08/2026 15:11

├── CLAUDE.md                                               4.54 Ko    07/08/2026 15:11

├── foundation_project.yaml                                 10.9 Ko    07/08/2026 15:11

├── LICENSE                                                 11.1 Ko    07/08/2026 15:11

├── NOTICE                                                  2.81 Ko    07/08/2026 15:11

├── ORGANISATION_DU_PROJET.md                               19.0 Ko    07/08/2026 15:11

├── README.md                                               2.68 Ko    07/08/2026 15:11

├── ROADMAP.md                                              1.87 Ko    07/08/2026 15:11

├── SIGNATURE_ALDABAR.md                                      705 o    07/08/2026 15:11

├── START_HERE.md                                           2.53 Ko    07/08/2026 15:11

└── update_structures_inventaires.py                        28.5 Ko    07/08/2026 15:11
```

<!-- STRUCTURE_AUTO_FIN -->
