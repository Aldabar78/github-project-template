# 06_REGISTRE

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** organisation du registre documentaire du projet

## Objectif

Définir le registre documentaire du projet :

* son rôle ;
* son emplacement ;
* les fichiers qui le composent ;
* la responsabilité de chaque fichier ;
* les règles de création et de mise à jour ;
* la séparation entre contenu humain, contenu généré et historique ;
* les conditions permettant de considérer le registre comme cohérent.

Le registre doit fournir une vue d’ensemble fiable du projet sans remplacer les sources, les documents spécialisés ni l’implémentation réelle.

## Périmètre

Ce document décrit :

* l’organisation générale du registre ;
* les fichiers documentaires principaux ;
* leur responsabilité ;
* leurs relations ;
* leurs règles d’autorité ;
* les protections contre les doublons et les contradictions ;
* la gestion des contenus générés ;
* la gestion des contenus humains ;
* les règles d’évolution du registre.

Il ne définit pas :

* le contenu métier détaillé du projet ;
* l’architecture technique complète ;
* les modèles de données ;
* les contrats d’interface ;
* les règles de test ;
* le contenu précis de chaque décision ;
* les procédures d’installation ou d’utilisation.

Ces éléments sont décrits dans leurs documents d’autorité respectifs.

## Principe général

Le registre documentaire organise la connaissance du projet.

Il doit permettre à une personne ou à une IA de comprendre rapidement :

* ce qu’est le projet ;
* où se trouve chaque information ;
* quels documents font autorité ;
* quelles décisions ont été prises ;
* ce qui est réalisé ;
* ce qui reste à faire ;
* ce qui a changé ;
* quelles erreurs ou limites sont connues ;
* dans quel ordre lire les documents.

Le registre n’est pas une copie complète de toute la documentation.

Il constitue :

* un point d’entrée ;
* un système d’orientation ;
* une mémoire structurée ;
* un ensemble de références vers les sources d’autorité.

## Emplacement

Le registre doit être placé dans un emplacement stable et clairement identifiable.

### Emplacement recommandé

```text
/docs/
```

ou, lorsque le projet distingue une documentation fondatrice :

```text
/docs/fondation/
```

L’emplacement exact doit être défini dans `ORGANISATION_DU_PROJET.md` ou dans le document d’organisation équivalent.

### Exemple

```text
/
├── README.md
├── ORGANISATION_DU_PROJET.md
├── STRUCTURE_GENERALE.md
├── docs/
│   ├── 00_INDEX.md
│   ├── 01_CONSTITUTION_0.md
│   ├── 02_ROADMAP_CLAUDE_0.md
│   ├── 03_RESULTAT_ATTENDU_0.md
│   ├── 04_ARCHITECTURE_0.md
│   ├── 05_MODELES_DE_DONNEES_0.md
│   ├── 06_REGISTRE_0.md
│   └── ...
├── src/
├── tests/
└── archive/
```

Le registre ne doit pas être placé dans un dossier dont le nom dépend d’un logiciel particulier, sauf si le projet l’exige explicitement.

## Distinction entre registre, documentation et structure / inventaire technique

### Registre documentaire

Le registre organise la connaissance du projet et indique où trouver l’information.

Il comprend notamment :

* l’index ;
* l’ordre de lecture ;
* les décisions ;
* le changelog ;
* la roadmap ;
* le parking ;
* les erreurs et limites ;
* les documents d’autorité.

### Documentation

La documentation explique :

* le fonctionnement ;
* l’architecture ;
* les règles ;
* les procédures ;
* l’utilisation ;
* la maintenance ;
* les choix du projet.

### Structure / inventaire technique

La structure générée décrit ce qui existe réellement dans le dépôt ou le projet et tient lieu d’inventaire technique lisible.

Il peut contenir :

* les fichiers ;
* les dossiers ;
* leur rôle ;
* leur statut ;
* leur emplacement ;
* les éléments actifs ;
* les éléments historiques.

Ces trois fonctions doivent rester distinctes.

```text
Registre      = organise la connaissance
Documentation = explique le projet
Inventaire    = décrit ce qui existe réellement
```

## Fichiers principaux du registre

Le registre peut contenir les fichiers suivants.

| Fichier                         | Responsabilité principale               |                    Obligatoire |
| ------------------------------- | --------------------------------------- | -----------------------------: |
| `README.md`                     | Présenter le projet au premier niveau   |                            Oui |
| `ORGANISATION_DU_PROJET.md`     | Expliquer le rangement concret          |                     Recommandé |
| `STRUCTURE_GENERALE.md`          | Décrire la structure réelle et l’inventaire technique |           Recommandé |
| `00_INDEX.md`                   | Orienter vers les documents d’autorité  |                            Oui |
| `ORDRE_DE_LECTURE.md`           | Proposer un parcours de lecture         |                     Recommandé |
| `DECISIONS.md` ou dossier dédié | Conserver les décisions validées        | Oui si décisions structurantes |
| `ROADMAP.md`                    | Décrire les étapes prévues              |                            Oui |
| `CHANGELOG.md`                  | Conserver les changements réalisés      |                            Oui |
| `PARKING.md`                    | Conserver les idées reportées           |                     Recommandé |
| `ERREURS_ET_LIMITES.md`         | Signaler les problèmes connus           |                     Recommandé |
| `GLOSSAIRE.md`                  | Définir les termes du projet            |                Selon le besoin |
| `CONTRIBUTING.md`               | Expliquer comment contribuer            |                Selon le projet |
| `LICENSE`                       | Définir les droits d’utilisation        |                Selon le projet |

Le projet peut utiliser des noms ou numéros différents, à condition que les responsabilités restent explicites.

## `README.md`

### Rôle

Le `README.md` est la porte d’entrée publique ou générale du projet.

Il doit permettre de comprendre rapidement :

* ce qu’est le projet ;
* à quel besoin il répond ;
* son état actuel ;
* comment commencer ;
* où trouver la documentation ;
* comment participer ou utiliser le projet.

### Contenu recommandé

* nom du projet ;
* description courte ;
* besoin ou problème ;
* résultat principal ;
* statut ;
* public concerné ;
* démarrage rapide ;
* liens vers la documentation ;
* licence ;
* contribution ;
* avertissements importants.

### Ne doit pas

Le `README.md` ne doit pas :

* répéter toute la documentation ;
* devenir une copie manuelle complète de la structure / de l’inventaire technique ;
* contenir les détails techniques de tous les modules ;
* remplacer la constitution ;
* remplacer la roadmap ;
* devenir le seul endroit où une règle importante est définie.

## `ORGANISATION_DU_PROJET.md`

### Rôle

Décrire le rangement concret du projet.

Il répond à la question :

> Où placer un nouveau fichier ou un nouveau contenu ?

### Contenu recommandé

* rôle des dossiers ;
* fichiers autorisés à la racine ;
* règles de nommage ;
* distinction entre contenu actif et archive ;
* emplacement du code ;
* emplacement des documents ;
* emplacement des tests ;
* emplacement des données ;
* emplacement des exports ;
* emplacement des modèles.

### Ne doit pas

Ce document ne doit pas :

* présenter la vision générale ;
* détailler tout le contenu fichier par fichier ;
* remplacer la structure générée ;
* définir les responsabilités techniques des modules.

## `STRUCTURE_GENERALE.md` et `STRUCTURE_*.md`

### Rôle

Décrire ce qui existe réellement dans le projet à un moment donné.

Il répond à la question :

> Quels fichiers, dossiers, modules ou livrables sont actuellement présents ?

### Contenu possible

| Élément              | Emplacement | Rôle             | Statut                         |
| -------------------- | ----------- | ---------------- | ------------------------------ |
| [Fichier ou dossier] | [Chemin]    | [Responsabilité] | Actif / historique / brouillon |

### Règles

* La structure / l’inventaire technique doit refléter l’état réel.
* Il ne doit pas contenir un élément futur comme s’il existait déjà.
* Un élément supprimé doit être retiré ou déplacé dans une section historique.
* Un élément archivé doit être clairement signalé.

## `00_INDEX.md`

### Rôle

Le `00_INDEX.md` est la carte du registre documentaire.

Il indique :

* les documents existants ;
* leur responsabilité ;
* leur niveau d’autorité ;
* leur statut ;
* leurs relations principales.

### Exemple

| Document                 | Rôle                   | Autorité      | Statut      |
| ------------------------ | ---------------------- | ------------- | ----------- |
| `01_CONSTITUTION_0.md`     | Principes fondateurs   | Supérieure    | Actif       |
| `03_RESULTAT_ATTENDU_0.md` | Définition du livrable | Fondatrice    | Actif       |
| `04_ARCHITECTURE_0.md`     | Organisation générale  | Technique     | À compléter |
| `24_ROADMAP_0.md`          | Étapes prévues         | Planification | Actif       |

### Règle d’autorité

Une règle structurante doit avoir un document d’autorité identifiable.

Les autres documents peuvent la résumer ou y faire référence, mais ne doivent pas la redéfinir différemment.

## `ORDRE_DE_LECTURE.md`

### Rôle

Proposer un parcours de lecture adapté au lecteur.

Tous les lecteurs n’ont pas besoin de lire tous les documents dans le même ordre.

### Parcours possibles

#### Découvrir le projet

```text
README
→ VISION
→ RESULTAT_ATTENDU
→ ROADMAP
```

#### Comprendre l’architecture

```text
CONSTITUTION
→ RESULTAT_ATTENDU
→ ARCHITECTURE
→ MODELES_DE_DONNEES
→ INTERFACES
```

#### Contribuer

```text
README
→ ORGANISATION_DU_PROJET
→ CONTRIBUTING
→ ARCHITECTURE
→ TESTS
→ CHECKLISTS
```

#### Reprendre le projet

```text
README
→ INDEX
→ STRUCTURE_GENERALE
→ DECISIONS
→ ROADMAP
→ CHANGELOG
→ ERREURS_ET_LIMITES
```

L’ordre de lecture doit orienter sans créer une nouvelle source d’autorité.

## Décisions

### Rôle

Conserver les décisions structurantes du projet.

Les décisions peuvent être placées :

* dans un fichier `DECISIONS.md` ;
* dans un registre numéroté ;
* dans un dossier `decisions/` ;
* sous forme d’ADR pour les décisions d’architecture.

### Contenu minimal d’une décision

* identifiant ;
* titre ;
* date ;
* statut ;
* contexte ;
* problème ;
* options envisagées ;
* décision ;
* justification ;
* conséquences ;
* documents concernés.

### Statuts possibles

* proposée ;
* à valider ;
* acceptée ;
* rejetée ;
* remplacée ;
* annulée ;
* historique.

### Règles

* Une proposition n’est pas une décision.
* Une décision validée ne doit pas être modifiée silencieusement.
* Une décision remplacée doit rester consultable.
* La nouvelle décision doit référencer celle qu’elle remplace.
* Une décision technique ne doit pas être confondue avec une décision métier ou de gouvernance.

## `ROADMAP.md`

### Rôle

Décrire les étapes prévues du projet.

La roadmap indique :

* ce qui est envisagé ;
* dans quel ordre ;
* avec quelles priorités ;
* pour quelle version ou période ;
* selon quelles dépendances.

### Règles

* La roadmap décrit le futur prévu.
* Elle ne doit pas présenter une tâche planifiée comme réalisée.
* Les éléments terminés doivent être déplacés ou signalés comme tels.
* Les éléments abandonnés doivent conserver une trace si la décision est importante.
* Une roadmap n’est pas une liste exhaustive de toutes les tâches.

## `CHANGELOG.md`

### Rôle

Conserver la trace des changements effectivement réalisés.

### Catégories possibles

* ajouté ;
* modifié ;
* corrigé ;
* supprimé ;
* déprécié ;
* sécurité ;
* documentation ;
* migration.

### Règles

* Le changelog décrit des changements réels.
* Une intention future appartient à la roadmap.
* Une idée non validée appartient au parking.
* Une décision appartient au registre des décisions.
* Les changements importants doivent référencer les documents ou versions concernés.

## `PARKING.md`

### Rôle

Conserver les idées, fonctions ou sujets intéressants qui ne font pas partie du périmètre actuel.

Le parking évite :

* de perdre une idée ;
* de l’intégrer prématurément ;
* de détourner la roadmap ;
* de confondre une possibilité avec une décision.

### Contenu recommandé

| Idée   | Intérêt              | Raison du report | Condition de réexamen |
| ------ | -------------------- | ---------------- | --------------------- |
| [Idée] | [Bénéfice potentiel] | [Motif]          | [Déclencheur]         |

### Règles

* Un élément placé dans le parking n’est pas validé.
* Il ne doit pas être développé sans décision de réactivation.
* Il peut être supprimé si son intérêt disparaît.
* Son retour dans la roadmap doit être explicite.

## `ERREURS_ET_LIMITES.md`

### Rôle

Conserver les erreurs, anomalies, limitations et points connus du projet.

### Catégories possibles

* erreur bloquante ;
* erreur majeure ;
* erreur mineure ;
* limitation connue ;
* dette technique ;
* comportement non vérifié ;
* risque ;
* incompatibilité ;
* point ouvert.

### Contenu recommandé

| Élément    | Gravité                       | État             | Conséquence | Solution ou suivi |
| ---------- | ----------------------------- | ---------------- | ----------- | ----------------- |
| [Problème] | Bloquante / majeure / mineure | Ouvert / corrigé | [Effet]     | [Action]          |

### Règles

* Une erreur ne doit pas être supprimée uniquement pour présenter un projet propre.
* Une erreur corrigée peut être déplacée dans l’historique ou le changelog.
* Une limitation volontaire doit être distinguée d’un défaut.
* Un point non vérifié ne doit pas être présenté comme fonctionnel.

## `GLOSSAIRE.md`

### Rôle

Définir les termes importants, ambigus ou propres au projet.

### Contenu recommandé

| Terme   | Définition   | À ne pas confondre avec |
| ------- | ------------ | ----------------------- |
| [Terme] | [Définition] | [Autre terme]           |

### Règles

* Un terme doit conserver le même sens dans toute la documentation.
* Un ancien nom doit être signalé lorsqu’il reste présent dans l’historique.
* Les acronymes doivent être développés.
* Une définition ne doit pas introduire silencieusement une nouvelle règle.

## Catégories de contenu

Le registre doit distinguer clairement plusieurs catégories.

### Contenu d’autorité

Contenu validé qui définit le projet.

Exemples :

* constitution ;
* résultat attendu ;
* architecture validée ;
* décisions ;
* règles de sécurité ;
* politiques de licence.

### Contenu opérationnel

Contenu décrivant comment agir.

Exemples :

* procédures ;
* check-lists ;
* installation ;
* maintenance ;
* contribution ;
* déploiement.

### Contenu historique

Contenu conservé pour comprendre l’évolution.

Exemples :

* anciennes décisions ;
* versions remplacées ;
* archives ;
* changelog ;
* migrations.

### Contenu proposé

Contenu non encore validé.

Exemples :

* brouillons ;
* hypothèses ;
* propositions d’IA ;
* idées du parking ;
* décisions à valider.

### Contenu généré

Contenu produit automatiquement à partir d’une autre source.

Exemples :

* index ;
* structure automatique faisant aussi office d’inventaire technique ;
* documentation d’API ;
* rapports de tests ;
* statistiques ;
* exports.

Ces catégories ne doivent pas être confondues.

## Contenu humain et contenu généré

Un fichier doit indiquer clairement s’il est :

* entièrement humain ;
* entièrement généré ;
* mixte ;
* généré une seule fois puis maintenu humainement.

### Fichier entièrement généré

Il peut porter un avertissement :

```markdown
<!-- Fichier généré automatiquement — ne pas modifier manuellement. -->
```

### Fichier humain

Il ne doit jamais être écrasé par un outil sans action explicite.

### Fichier mixte

Il doit utiliser des zones protégées clairement identifiables.

Exemple :

```markdown
<!-- BEGIN GENERATED -->
Contenu produit automatiquement
<!-- END GENERATED -->

<!-- BEGIN HUMAN -->
Contenu maintenu manuellement
<!-- END HUMAN -->
```

### Règles

* Un générateur ne doit modifier que les zones qui lui sont réservées.
* Une zone humaine ne doit jamais être écrasée silencieusement.
* En cas de conflit, l’outil doit s’arrêter ou produire une proposition distincte.
* Le statut du fichier doit être documenté dans l’index ou l’organisation du projet.

## Source d’autorité

Chaque information importante doit posséder une source d’autorité.

### Exemple

| Information               | Source d’autorité           | Copies possibles             |
| ------------------------- | --------------------------- | ---------------------------- |
| Vision                    | `03_RESULTAT_ATTENDU_0.md`              | résumé dans le README        |
| Architecture              | `04_ARCHITECTURE_0.md`        | schéma dans la documentation |
| Versions prévues          | `24_ROADMAP_0.md`             | tableau dans le README       |
| Changements réalisés      | `CHANGELOG.md`              | annonce de version           |
| Organisation des dossiers | `ORGANISATION_DU_PROJET.md` | rappel dans CONTRIBUTING     |

### Règle

Lorsqu’une copie et la source d’autorité se contredisent, la source d’autorité prévaut.

La copie doit ensuite être corrigée.

## Liens et références

Les documents doivent utiliser des références cohérentes.

### Recommandations

* utiliser le nom réel du fichier ;
* éviter les références uniquement numériques lorsque le contexte est ambigu ;
* vérifier les liens lors d’un renommage ;
* utiliser des chemins relatifs lorsque cela convient ;
* ne pas référencer un document supprimé comme actif ;
* signaler les documents historiques.

### Exemple

Préférer :

```markdown
Voir `04_ARCHITECTURE_0.md`.
```

plutôt que :

```markdown
Voir le document d’architecture quelque part dans le dossier.
```

## Statuts documentaires

Chaque document important peut utiliser un statut.

### Statuts recommandés

* **vide** : structure créée, contenu absent ;
* **brouillon** : contenu incomplet ou non validé ;
* **à valider** : prêt pour décision humaine ;
* **rempli** : contenu principal présent ;
* **validé** : contenu approuvé ;
* **à mettre à jour** : contenu connu comme obsolète ;
* **remplacé** : document conservé uniquement pour historique ;
* **archivé** : document non actif ;
* **non applicable** : document volontairement inutilisé.

### Exemple de front-matter simple

```markdown
> **Statut :** rempli — v1  
> **Source d’autorité :** architecture globale du projet
```

Un document marqué « rempli » n’est pas nécessairement validé.

## Nommage

Les noms doivent être :

* explicites ;
* stables ;
* cohérents ;
* compréhensibles hors contexte ;
* indépendants d’un ancien projet particulier.

### Exemples cohérents

```text
01_CONSTITUTION_0.md
03_RESULTAT_ATTENDU_0.md
04_ARCHITECTURE_0.md
05_MODELES_DE_DONNEES_0.md
06_REGISTRE_0.md
24_ROADMAP_0.md
26_GLOSSAIRE.md
```

### À éviter

* les noms dépendant d’un ancien projet ;
* les noms génériques comme `notes.md` ;
* les suffixes `final`, `final2`, `nouveau`, `vraiment_final` ;
* plusieurs fichiers actifs avec la même responsabilité ;
* les numéros sans intitulé compréhensible.

## Versionnement des documents

Chaque document peut posséder :

* une version de contenu ;
* un statut ;
* une date de décision ;
* une entrée dans le changelog ;
* un historique Git.

### Règles

* La version d’un document ne doit pas être augmentée pour une simple correction typographique, sauf politique contraire.
* Une modification de sens doit être traçable.
* Une modification incompatible peut nécessiter une décision.
* Git ne remplace pas la documentation des décisions importantes.
* Une ancienne version ne doit pas rester active en parallèle sans justification.

## Archivage

Un document doit être archivé lorsqu’il :

* n’est plus actif ;
* a été remplacé ;
* conserve un intérêt historique ;
* ne doit plus guider le projet actuel.

### Règles

* L’archive doit être clairement séparée du contenu actif.
* Un document archivé ne doit plus être présenté comme source d’autorité.
* Le document qui le remplace doit être indiqué.
* Les liens actifs doivent être mis à jour.
* Les archives ne doivent pas devenir un second registre concurrent.

## Registre minimal

Pour un petit projet, le registre peut rester simple.

### Structure minimale recommandée

```text
README.md
ORGANISATION_DU_PROJET.md
STRUCTURE_GENERALE.md
docs/
├── 00_INDEX.md
├── 01_CONSTITUTION_0.md
├── 03_RESULTAT_ATTENDU_0.md
├── 04_ARCHITECTURE_0.md
├── 24_ROADMAP_0.md
├── CHANGELOG.md
└── PARKING.md
```

Tous les fichiers du modèle Fondation ne doivent pas être remplis si le projet n’en a pas besoin.

Un fichier non applicable doit être :

* supprimé du projet final ;
* ou marqué explicitement comme non applicable.

## Registre étendu

Un projet complexe peut ajouter :

```text
docs/
├── architecture_decisions/
├── security/
├── compliance/
├── operations/
├── user_guides/
├── technical_guides/
├── migrations/
├── tests/
├── specifications/
└── archive/
```

L’extension du registre doit respecter le principe :

> Une responsabilité = un emplacement identifiable.

## Règles de mise à jour

Lorsqu’un changement important est réalisé, vérifier au minimum :

* `00_INDEX.md` ;
* `STRUCTURE_GENERALE.md` ;
* le document d’autorité concerné ;
* `CHANGELOG.md` ;
* `ROADMAP.md` ;
* les décisions ;
* le glossaire ;
* les références internes ;
* les erreurs et limites ;
* l’ordre de lecture.

Toutes ces mises à jour ne sont pas nécessaires pour chaque correction.

Elles dépendent de l’impact réel du changement.

## Invariants

### R1 — Un point d’entrée identifiable

Le projet possède un point d’entrée clair vers sa documentation.

### R2 — Une responsabilité par document

Chaque document structurant possède une responsabilité principale identifiable.

### R3 — Une source d’autorité par règle

Une règle importante n’est définie comme autorité que dans un emplacement principal.

### R4 — Distinction entre présent, futur et historique

Les éléments réalisés, planifiés, proposés et archivés restent distingués.

### R5 — Protection du contenu humain

Aucun contenu humain ne doit être écrasé silencieusement par un outil ou une génération automatique.

### R6 — Contenu généré identifiable

Tout contenu généré automatiquement doit pouvoir être reconnu comme tel.

### R7 — Registre cohérent avec le projet réel

L’index, la structure / l’inventaire technique et les statuts ne doivent pas volontairement décrire un projet différent de l’état réel.

### R8 — Archives non concurrentes

Un document archivé ne doit plus fonctionner comme une source d’autorité active.

### R9 — Références valides

Les documents actifs ne doivent pas contenir volontairement de liens ou de références vers des éléments inexistants ou remplacés.

### R10 — Absence de doublon d’autorité

Deux documents actifs ne doivent pas définir différemment la même règle sans hiérarchie ou décision explicite.

### R11 — Points ouverts visibles

Les erreurs, limites, hypothèses et décisions manquantes importantes doivent rester visibles.

### R12 — Organisation proportionnée

La taille et la complexité du registre doivent rester adaptées au projet.

## Exemple

Un projet possède les documents suivants :

```text
README.md
ORGANISATION_DU_PROJET.md
STRUCTURE_GENERALE.md
docs/
├── 00_INDEX.md
├── 01_CONSTITUTION_0.md
├── 03_RESULTAT_ATTENDU_0.md
├── 04_ARCHITECTURE_0.md
├── 24_ROADMAP_0.md
├── 25_PARKING_0.md
├── 26_GLOSSAIRE.md
└── 27_CHANGELOG_SPEC_0.md
```

Le `README.md` présente le projet.

`ORGANISATION_DU_PROJET.md` explique où ranger les contenus.

`STRUCTURE_GENERALE.md` décrit l’arborescence et les fichiers réellement présents ; il constitue l’inventaire technique lisible du projet.

`00_INDEX.md` indique le rôle et l’autorité de chaque document.

`24_ROADMAP_0.md` contient les étapes futures.

`27_CHANGELOG_SPEC_0.md` contient uniquement les changements réalisés.

`25_PARKING_0.md` conserve les idées reportées.

Chaque information possède ainsi un emplacement clair.

## Contre-exemple

Le projet contient :

```text
README.md
README_NOUVEAU.md
README_FINAL.md
architecture.md
architecture_v2.md
architecture_corrigee.md
notes.md
todo.md
todo_final.md
archive/
└── architecture_active.md
```

Plusieurs problèmes apparaissent :

* la source d’autorité est inconnue ;
* plusieurs documents semblent actifs ;
* l’archive contient encore un document présenté comme actif ;
* les décisions sont mélangées aux notes ;
* le futur et le réalisé ne sont pas distingués ;
* aucune structure / aucun inventaire technique n’indique l’état réel.

Le registre doit être réorganisé avant d’ajouter de nouveaux documents.

## Cas limites

### Projet très petit

Un README, une roadmap et un changelog peuvent suffire.

Il ne faut pas créer des dizaines de fichiers vides uniquement pour respecter le modèle.

### Projet sans code

Le registre peut organiser :

* une étude ;
* une association ;
* une méthode ;
* une recherche ;
* un projet matériel ;
* une activité professionnelle ;
* une documentation.

Les mêmes règles d’autorité et de traçabilité restent applicables.

### Plusieurs dépôts

Lorsqu’un projet utilise plusieurs dépôts :

* un registre principal doit être identifié ;
* chaque dépôt peut conserver sa documentation locale ;
* les responsabilités doivent être réparties ;
* les décisions globales ne doivent pas être dupliquées différemment.

### Documentation générée

Une documentation générée à partir du code peut être utile, mais elle ne doit pas remplacer :

* la vision ;
* les décisions ;
* le résultat attendu ;
* les règles d’architecture ;
* les procédures humaines.

### Document partiellement obsolète

Le document doit être marqué `à mettre à jour`.

Les sections encore valides peuvent être conservées.

Le document ne doit pas rester présenté comme entièrement fiable.

### Deux documents contradictoires

Il faut :

1. identifier leurs niveaux d’autorité ;
2. retrouver la décision la plus récente ;
3. conserver la trace du conflit ;
4. corriger le document inférieur ;
5. créer une décision si aucune autorité ne permet de trancher.

### Renommage d’un document

Le renommage doit entraîner :

* la mise à jour de l’index ;
* la régénération de la structure / de l’inventaire technique ;
* la correction des références ;
* la vérification de l’ordre de lecture ;
* une entrée dans le changelog si le changement est significatif.

## Critères d’acceptation

Le registre est considéré comme suffisamment défini lorsque :

* son emplacement est connu ;
* le point d’entrée est identifiable ;
* les principaux documents sont listés ;
* la responsabilité de chaque document est claire ;
* les sources d’autorité sont identifiables ;
* le présent, le futur, les propositions et l’historique sont séparés ;
* les fichiers humains sont protégés ;
* les fichiers générés sont identifiables ;
* l’index reflète la documentation active ;
* la structure / l’inventaire technique reflète l’état réel ;
* les archives ne concurrencent pas le contenu actif ;
* les références importantes sont valides ;
* un tiers peut comprendre où trouver une information ;
* la taille du registre reste proportionnée au projet.

## Questions de contrôle

1. Quel est le point d’entrée du projet ?
2. Où se trouve le registre documentaire ?
3. Quel document explique l’organisation des dossiers ?
4. Quel document décrit les fichiers réellement présents ?
5. Quel document fait autorité pour chaque règle importante ?
6. Existe-t-il deux documents actifs ayant la même responsabilité ?
7. Les documents futurs sont-ils distingués des éléments réalisés ?
8. Les propositions sont-elles distinguées des décisions ?
9. Les fichiers générés sont-ils identifiables ?
10. Les fichiers humains sont-ils protégés ?
11. Les archives sont-elles clairement séparées ?
12. Les anciens noms de fichiers sont-ils encore référencés ?
13. L’index correspond-il à l’état réel ?
14. La structure / l’inventaire technique est-elle à jour ?
15. La roadmap contient-elle uniquement le futur prévu ?
16. Le changelog contient-il uniquement les changements réalisés ?
17. Le parking contient-il uniquement des éléments reportés ?
18. Les erreurs et limites connues sont-elles visibles ?
19. Le registre est-il compréhensible par une personne extérieure ?
20. Le registre est-il proportionné à la taille du projet ?

## Références

* `00_INDEX.md`
* `01_CONSTITUTION_0.md`
* `03_RESULTAT_ATTENDU_0.md`
* `04_ARCHITECTURE_0.md`
* `05_MODELES_DE_DONNEES_0.md`
* `19_ARCHITECTURE_DECISIONS_0.md`
* `21_ANTI_PATTERNS.md`
* `23_CHECKLISTS_0.md`
* `24_ROADMAP_0.md`
* `25_PARKING_0.md`
* `26_GLOSSAIRE.md`
* `27_CHANGELOG_SPEC_0.md`
* `ORGANISATION_DU_PROJET.md`
* `STRUCTURE_GENERALE.md`

<!-- Organisation universelle du registre documentaire, de ses sources d’autorité et de la mémoire du projet. -->
