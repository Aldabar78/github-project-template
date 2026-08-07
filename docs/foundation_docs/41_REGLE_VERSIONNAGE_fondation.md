# RÈGLE_VERSIONNAGE_DOCUMENTAIRE.md

# Règle universelle de versionnage documentaire — Fondation

**Date d’entrée en vigueur :** 6 août 2026
**Autorité :** Pilotage du projet Fondation
**Portée :** Fondation et tous les projets créés ou structurés à partir de Fondation

---

## Objectif

Cette règle définit la manière de nommer et de versionner les fichiers documentaires dans Fondation et dans les projets dérivés.

Elle poursuit quatre objectifs :

* conserver des points d’entrée stables ;
* identifier immédiatement les documents encore à adapter ;
* suivre l’évolution des documents sans ambiguïté ;
* éviter la multiplication de fichiers comme `FINAL`, `NOUVEAU`, `CORRIGE` ou `BONNE_VERSION`.

---

## Principe fondamental

Fondation distingue deux grandes catégories de fichiers :

1. les **fichiers de pilotage**, dont le nom reste stable ;
2. les **documents de contenu**, qui peuvent recevoir un suffixe de version.

```text
Fichiers de pilotage  → nom stable, sans suffixe numérique
Documents de contenu → suffixe de version : _0, _1, _2, etc.
```

Le suffixe est placé immédiatement avant l’extension :

```text
01_CONSTITUTION_0.md
01_CONSTITUTION_1.md
01_CONSTITUTION_2.md
```

---

# 1. Fichiers de pilotage

## 1.1 Définition

Un fichier de pilotage sert à :

* présenter le projet ;
* orienter la lecture ;
* inventorier les fichiers ;
* décrire la structure ;
* organiser le travail ;
* indiquer la version active ;
* fournir des instructions permanentes ;
* piloter l’évolution du projet.

Son nom doit rester prévisible et stable.

Le contenu du fichier peut évoluer, mais son nom ne doit pas changer à chaque mise à jour.

---

## 1.2 Fichiers de pilotage à nom stable

Les familles suivantes ne reçoivent aucun suffixe numérique :

| Fichier ou famille          | Fonction                                        |
| --------------------------- | ----------------------------------------------- |
| `README.md`                 | Présentation d’un projet ou d’un dossier        |
| `README_*.md`               | Présentation spécialisée d’un dossier ou module |
| `START_HERE.md`             | Point de départ rapide                          |
| `README_START_HERE.md`      | Guide d’entrée détaillé                         |
| `LIRE_DABORD.txt`           | Instruction de première lecture                 |
| `00_INDEX.md`               | Index principal                                 |
| `ORDRE_DE_LECTURE.md`       | Parcours documentaire                           |
| `STRUCTURE_GENERALE.md`     | Structure générale et inventaire technique lisible |
| `STRUCTURE_*.md`            | Structure locale et inventaire technique lisible   |
| `REGLES_BASE_DE_DONNEES.md` | Description de structure                           |
| `ORGANISATION_DU_PROJET.md` | Règles de rangement                             |
| `ORGANISATION_*.md`         | Organisation d’un module                        |
| `MANIFEST.md`               | Manifeste actif                                 |
| `MANIFEST_*.md`             | Manifeste spécialisé                            |
| `ROADMAP.md`                | Feuille de route active                         |
| `CHANGELOG.md`              | Historique actif des changements                |
| `PARKING.md`                | Liste active des idées différées                |
| `SUIVI_*.md`                | Document de suivi actif                         |
| `CLAUDE.md`                 | Instructions permanentes pour Claude            |
| `AGENTS.md`                 | Instructions permanentes pour les agents        |
| `CONTRIBUTING.md`           | Règles de contribution                          |
| `CODE_OF_CONDUCT.md`        | Code de conduite                                |
| `SECURITY.md`               | Politique de sécurité                           |
| `SUPPORT.md`                | Politique de support                            |

Cette liste n’est pas limitée aux noms exacts indiqués.

La règle de décision est :

> Si le fichier doit toujours pouvoir être retrouvé sous un nom prévisible pour piloter, orienter ou décrire l’état du projet, son nom reste stable.

---

## 1.3 Exemples corrects

```text
README.md
00_INDEX.md
STRUCTURE_GENERALE.md
STRUCTURE_FOUNDATION_DOCS.md
METHODOLOGIE_FOUNDATION_DOCS.md
STRUCTURE_DOCUMENTAIRE_DETAILLEE.md
ORDRE_DE_LECTURE.md
ORGANISATION_DU_PROJET.md
ROADMAP.md
CHANGELOG.md
```

---

## 1.4 Exemples interdits

```text
README_0.md
README_1.md
README_FINAL.md
00_INDEX_0.md
00_INDEX_1.md
STRUCTURE_GENERALE_0.md
STRUCTURE_PROJET_1.md
STRUCTURE_DOCUMENTAIRE_0.md
STRUCTURE_DOCUMENTAIRE_FINAL.md
ORDRE_DE_LECTURE_2.md
ROADMAP_FINAL.md
CHANGELOG_1.md
```

Ces variantes créent plusieurs points d’entrée concurrents et rendent difficile l’identification du fichier actif.

---

# 2. Documents de contenu

## 2.1 Définition

Un document de contenu décrit, encadre ou spécifie le projet.

Il peut notamment concerner :

* la constitution ;
* le résultat attendu ;
* l’architecture ;
* les données ;
* la sécurité ;
* les interfaces ;
* les dépendances ;
* les tests ;
* les décisions ;
* les licences ;
* la gouvernance ;
* la conformité ;
* la modération ;
* la cessation ;
* les priorités ;
* les modules ;
* les règles métier.

Lorsqu’il est fourni par Fondation comme modèle à adapter, il commence normalement en version `_0`.

---

## 2.2 Signification des versions

| Suffixe           | Signification                                                   |
| ----------------- | --------------------------------------------------------------- |
| `_0`              | Document prérempli fourni par Fondation, à adapter et à valider |
| `_1`              | Première version adaptée au projet                              |
| `_2`              | Deuxième version après modification importante                  |
| `_3` et suivantes | Évolutions successives du document                              |

La formulation canonique est :

```text
V0 = prérempli, non encore validé pour le projet
V1 = première version adaptée
V2+ = évolutions successives
```

---

## 2.3 Exemples

```text
01_CONSTITUTION_0.md
03_RESULTAT_ATTENDU_0.md
04_ARCHITECTURE_0.md
05_MODELES_DE_DONNEES_0.md
12_SECURITY_0.md
20_CHARTE_IA_0.md
32_CHARTE_DONNEES_0.md
35_GOUVERNANCE_0.md
```

Après adaptation :

```text
01_CONSTITUTION_1.md
03_RESULTAT_ATTENDU_1.md
04_ARCHITECTURE_1.md
```

Après une modification importante :

```text
01_CONSTITUTION_2.md
04_ARCHITECTURE_2.md
```

---

# 3. Documents de référence permanents

Tous les documents numérotés ne doivent pas automatiquement recevoir `_0`.

Certains documents décrivent la méthode Fondation elle-même et doivent simplement être consultés.

Ils conservent alors un nom stable.

Exemples :

```text
21_ANTI_PATTERNS.md
22_DECISION_TREE.md
26_GLOSSAIRE.md
34_CONCEPTS_ET_METAPHORES.md
99_PHILOSOPHIE_DE_LA_CONNAISSANCE.md
```

La règle est :

```text
Document décrivant le projet utilisateur → versionnable
Document expliquant la méthode Fondation → nom stable
```

---

# 4. Guides utilisateur

Les fichiers du guide utilisateur restent stables.

L’utilisateur doit les lire et les appliquer, pas les versionner comme des documents propres à son projet.

Exemples :

```text
guide_utilisateur/01_PAR_OU_COMMENCER.md
guide_utilisateur/02_ADAPTER_FONDATION_A_MON_PROJET.md
guide_utilisateur/03_FICHIERS_A_COMPLETER.md
guide_utilisateur/04_GITIGNORE.md
guide_utilisateur/05_LICENCE_ET_SIGNATURE.md
guide_utilisateur/06_UTILISER_AVEC_CLAUDE_OU_IA.md
guide_utilisateur/07_CHECKLIST_AVANT_PREMIER_COMMIT.md
guide_utilisateur/08_FAQ.md
```

---

# 5. Mise à jour des fichiers de pilotage

## 5.1 Principe

Un fichier de pilotage conserve son nom, mais son contenu peut être mis à jour.

Il peut notamment être modifié pour :

* référencer une nouvelle version ;
* indiquer la version active ;
* corriger un chemin ;
* ajouter un document ;
* modifier un statut ;
* actualiser une structure ;
* retirer une référence devenue obsolète.

---

## 5.2 Exemple

### Avant adaptation

```markdown
# 00_INDEX.md

| Document | Version active | Statut |
|---|---|---|
| Constitution | `01_CONSTITUTION_0.md` | À adapter |
| Architecture | `04_ARCHITECTURE_0.md` | À adapter |
```

### Après adaptation

```markdown
# 00_INDEX.md

| Document | Version active | Statut |
|---|---|---|
| Constitution | `01_CONSTITUTION_1.md` | Adaptée |
| Architecture | `04_ARCHITECTURE_1.md` | À valider |
```

Le fichier de pilotage conserve toujours son nom :

```text
00_INDEX.md
```

Il ne devient jamais :

```text
00_INDEX_1.md
```

---

# 6. Version active

Lorsqu’un document possède plusieurs versions, une seule version active doit être clairement identifiable.

Cette information doit apparaître dans au moins un fichier de pilotage :

* `00_INDEX.md` ;
* `MANIFEST.md` ;
* `REGISTRE.md` ;
* un tableau de suivi documentaire.

Exemple :

```markdown
| Document | Version active | Ancienne version | Statut |
|---|---|---|---|
| Constitution | `01_CONSTITUTION_2.md` | `01_CONSTITUTION_1.md` | Validée |
| Architecture | `04_ARCHITECTURE_1.md` | — | À vérifier |
```

La présence de plusieurs versions sans identification de la version active est interdite.

---

# 7. Anciennes versions

Les anciennes versions peuvent être :

* conservées temporairement à côté de la version active ;
* déplacées dans `archives/` ;
* conservées uniquement dans Git ;
* supprimées si la politique documentaire du projet l’autorise.

Fondation recommande :

```text
Dossier actif = version active et documents nécessaires
Archives      = anciennes versions utiles à la traçabilité
Git           = historique technique complet
```

Il faut éviter de conserver indéfiniment dans le dossier actif :

```text
01_CONSTITUTION_0.md
01_CONSTITUTION_1.md
01_CONSTITUTION_2.md
01_CONSTITUTION_3.md
01_CONSTITUTION_FINAL.md
```

sans indiquer clairement la version utilisée.

---

# 8. Fichiers techniques et noms imposés

Les fichiers dont le nom est attendu par Git, GitHub, un langage ou un outil ne doivent jamais recevoir de suffixe documentaire.

Exemples :

```text
.gitignore
.gitattributes
.editorconfig
.env.example
LICENSE
NOTICE
Dockerfile
docker-compose.yml
package.json
composer.json
pyproject.toml
requirements.txt
robots.txt
sitemap.xml
```

Le même principe s’applique à tout le dossier :

```text
.github/
```

Exemples :

```text
.github/README.md
.github/CONTRIBUTING.md
.github/CODE_OF_CONDUCT.md
.github/SECURITY.md
.github/SUPPORT.md
.github/pull_request_template.md
.github/ISSUE_TEMPLATE/
.github/workflows/
```

---

# 9. Archives et rapports terminés

Les fichiers déjà placés dans :

```text
archives/
```

conservent leur nom historique.

Le versionnage `_0`, `_1` ou `_2` ne doit pas être appliqué rétroactivement aux archives.

Les rapports retraçant un travail terminé conservent également leur nom, sauf règle contraire définie par le projet.

Exemples :

```text
RAPPORT_FINALISATION_FONDATION.md
RAPPORT_APPLICATION_VERSIONNAGE_V0.md
RAPPORT_AJOUT_SCHEMAS_MERMAID.md
VERDICT_FINAL.md
AUDIT_DOCUMENTAIRE.md
```

Ces fichiers sont des traces ou des livrables, pas des modèles à compléter.

---

# 10. Documents juridiques

Les modèles juridiques à adapter peuvent recevoir `_0`.

Exemples :

```text
MENTIONS_LEGALES_0.md
POLITIQUE_CONFIDENTIALITE_0.md
CHARTE_RGPD_0.md
CONDITIONS_GENERALES_0.md
```

Les fichiers standard suivants conservent leur nom :

```text
LICENSE
NOTICE
SECURITY.md
```

Tous les modèles juridiques sont fournis à titre indicatif.

Ils doivent être :

* contrôlés ;
* adaptés au projet réel ;
* mis à jour selon le droit applicable ;
* validés par une personne compétente lorsque le contexte l’exige ;
* vérifiés avant publication ou utilisation.

---

# 11. Roadmap, changelog et parking

Par défaut, les fichiers actifs suivants conservent un nom stable :

```text
ROADMAP.md
CHANGELOG.md
PARKING.md
```

Leur contenu évolue au fil du projet.

En revanche, un document expliquant comment construire une roadmap ou un changelog peut être versionné :

```text
24_ROADMAP_0.md
27_CHANGELOG_SPEC_0.md
```

La distinction est :

```text
ROADMAP.md           = pilotage actif du projet
24_ROADMAP_0.md      = modèle documentaire à adapter

CHANGELOG.md         = historique actif du projet
27_CHANGELOG_SPEC_0.md = spécification du changelog
```

---

# 12. Interdictions

## 12.1 Fichiers de pilotage versionnés

Il est interdit de créer :

```text
README_0.md
README_1.md
00_INDEX_0.md
STRUCTURE_GENERALE_0.md
STRUCTURE_0.md
STRUCTURE_PROJET_1.md
ORDRE_DE_LECTURE_0.md
CLAUDE_0.md
AGENTS_0.md
ROADMAP_0.md
CHANGELOG_0.md
```

---

## 12.2 Suffixes ambigus

Les suffixes suivants sont interdits ou fortement déconseillés :

```text
_FINAL
_FINAL2
_NOUVEAU
_NOUVELLE_VERSION
_CORRIGE
_BON
_BONNE_VERSION
_DERNIER
_OK
_A_GARDER
_BIS
```

Préférer :

```text
01_CONSTITUTION_1.md
01_CONSTITUTION_2.md
01_CONSTITUTION_3.md
```

---

## 12.3 Versions parallèles non déclarées

Exemple interdit :

```text
04_ARCHITECTURE_1.md
04_ARCHITECTURE_BIS.md
04_ARCHITECTURE_CORRIGEE.md
04_ARCHITECTURE_FINALE.md
```

Exemple conforme :

```text
04_ARCHITECTURE_1.md — ancienne version
04_ARCHITECTURE_2.md — version active
```

---

# 13. Application à Fondation

## 13.1 Fichiers stables

Dans Fondation, les fichiers suivants conservent notamment leur nom :

```text
README.md
START_HERE.md
README_START_HERE.md
00_INDEX.md
STRUCTURE_GENERALE.md
STRUCTURE_FOUNDATION_DOCS.md
METHODOLOGIE_FOUNDATION_DOCS.md
ORGANISATION_DU_PROJET.md
ORDRE_DE_LECTURE.md
SUIVI_FINALISATION_FONDATION.md
SUIVI_ADAPTATION_PROJET.md
ROADMAP.md
CHANGELOG.md
CLAUDE.md
AGENTS.md
REGLE_VERSIONNAGE_DOCUMENTAIRE.md
```

---

## 13.2 Documents de contenu V0

Les documents fournis comme modèles à adapter portent `_0`.

Exemples :

```text
01_CONSTITUTION_0.md
03_RESULTAT_ATTENDU_0.md
04_ARCHITECTURE_0.md
05_MODELES_DE_DONNEES_0.md
12_SECURITY_0.md
20_CHARTE_IA_0.md
32_CHARTE_DONNEES_0.md
35_GOUVERNANCE_0.md
40_PRIORITES_STRATEGIQUES_0.md
```

---

## 13.3 Documents méthodologiques stables

Les documents servant de références permanentes conservent leur nom :

```text
21_ANTI_PATTERNS.md
22_DECISION_TREE.md
26_GLOSSAIRE.md
34_CONCEPTS_ET_METAPHORES.md
99_PHILOSOPHIE_DE_LA_CONNAISSANCE.md
```

---

# 14. Application à un projet dérivé

Lorsqu’un projet utilise Fondation :

1. les modèles Fondation sont copiés en version `_0` ;
2. le porteur du projet adapte les documents nécessaires ;
3. la première version adaptée devient `_1` ;
4. les fichiers de pilotage indiquent la version active ;
5. les anciennes versions sont archivées ou conservées selon la politique du projet ;
6. les fichiers inutiles peuvent être retirés si cette décision est documentée ;
7. les guides et références Fondation restent stables ;
8. les fichiers techniques conservent leur nom imposé.

---

# 15. Vérification de conformité

## Fichiers de pilotage

* [ ] `README.md` existe sans suffixe.
* [ ] `00_INDEX.md` existe sans suffixe lorsqu’il est utilisé.
* [ ] `STRUCTURE_GENERALE.md` conserve son nom stable.
* [ ] Aucun `STRUCTURE_*.md` généré ne porte de suffixe de version numérique.
* [ ] `ORDRE_DE_LECTURE.md` conserve son nom stable.
* [ ] `ROADMAP.md` et `CHANGELOG.md` actifs restent stables.
* [ ] Aucun fichier comme `README_FINAL.md` n’existe.

## Documents de contenu

* [ ] Les modèles à adapter commencent en `_0`.
* [ ] La première version adaptée utilise `_1`.
* [ ] Les versions suivantes suivent une progression numérique.
* [ ] La version active est identifiée.
* [ ] Les références internes pointent vers la bonne version.
* [ ] Les anciennes versions sont archivées ou clairement signalées.

## Références permanentes

* [ ] Les guides utilisateur ne portent pas `_0`.
* [ ] Les documents méthodologiques permanents ne portent pas `_0`.
* [ ] Les fichiers de référence juridique stables conservent leur nom.

## Infrastructure

* [ ] `.github/` est intact.
* [ ] Les fichiers techniques n’ont pas été renommés.
* [ ] `LICENSE` et `NOTICE` conservent leur nom.
* [ ] Les archives n’ont pas été renommées rétroactivement.

---

# 16. Règle de décision

Lorsqu’un doute existe, poser successivement les questions suivantes.

### Question 1

Le fichier sert-il à piloter, orienter, inventorier ou organiser le projet ?

* Oui → nom stable.
* Non → passer à la question suivante.

### Question 2

Le nom du fichier est-il imposé par Git, GitHub, un langage ou un outil ?

* Oui → nom stable.
* Non → passer à la question suivante.

### Question 3

Le fichier explique-t-il la méthode Fondation sans devoir être adapté au projet ?

* Oui → nom stable.
* Non → passer à la question suivante.

### Question 4

L’utilisateur doit-il adapter, compléter ou valider le contenu pour son projet ?

* Oui → version `_0`.
* Non → nom stable ou classement spécifique à documenter.

---

# 17. Résumé

```text
Pilotage       = nom stable, contenu actualisé
Infrastructure = nom stable imposé
Méthode        = nom stable
Guide          = nom stable
Contenu projet = _0, _1, _2…
Archives       = noms historiques conservés
```

---

## Formulation canonique

> Les fichiers de pilotage, les guides, les références méthodologiques et les fichiers techniques conservent un nom stable. Les documents de contenu que l’utilisateur doit adapter commencent en version `_0`, puis évoluent en `_1`, `_2` et versions suivantes. Les index et inventaires indiquent toujours la version active.

---

**Règle en vigueur :** 6 août 2026
**Applicable à :** Fondation et tous les projets dérivés
**Statut :** règle officielle de la méthode Fondation
