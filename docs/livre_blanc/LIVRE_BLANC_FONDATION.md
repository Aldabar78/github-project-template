# Fondation — Livre blanc

> **Un socle commun pour organiser, documenter et publier proprement des projets.**  
> Structurer. Documenter. Transmettre. Réutiliser.

*Ce document explique ce qu’est Fondation, mais surtout pourquoi ce projet existe. Fondation n’est pas seulement une structure de dossiers : c’est une méthode pour transformer une idée, un dossier ou un projet dispersé en dépôt lisible, partageable et transmissible.*

---

## Avis de lecture — faits, objectifs, hypothèses

Ce livre blanc décrit un projet en cours de conception.

Il distingue volontairement ce qui est déjà décidé, ce qui est en cours de rédaction, ce qui est prévu et ce qui reste une hypothèse.

| Marqueur | Signification |
|---|---|
| ✅ **Décidé** | Principe ou choix de structure déjà retenu. |
| 🔨 **En développement** | Élément en cours de rédaction, d’organisation ou de validation. |
| 📋 **Prévu** | Direction validée, forme encore à compléter. |
| 🔭 **Éventuel** | Idée future, utile seulement si un cas réel la justifie. |
| 🧪 **Hypothèse** | Bénéfice supposé, non encore mesuré. |

Règle appliquée dans tout le document :

> Aucun gain de temps, de clarté, de qualité ou de sécurité n’est présenté comme un fait mesuré. Tant qu’aucune mesure n’existe, il s’agit d’un objectif de conception ou d’une hypothèse à valider.

---

## Nomenclature des modules — exécutée

> Historique : une version antérieure de cette section signalait un écart entre
> la nomenclature cible ci-dessous et les dossiers réels du dépôt, encore
> nommés `M1_Core/`, `M2_Core/`, `M3_Core/`, `M4_plugins/`. Cet écart a été
> résolu par une passe de renommage dédiée, avec validation humaine explicite
> (voir `archives/fondation/rapports/RAPPORT_RENOMMAGE_MODULES.md` et le registre ADR,
> `docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`, ADR-0026).

Les dossiers réels du dépôt portent désormais la nomenclature décrite dans ce
livre blanc : `M1_MODULE_PRINCIPAL/`, `M2_MODULE_SECONDAIRE/`,
`M3_MODULE_COMPLEMENTAIRE/`, `M4_PLUGINS/`.

`M_poste_de_pilotage/` n'a volontairement pas été renommé lors de cette passe
(seul son rôle — interface utilisateur / tableau de bord — importe pour
l'instant) ; une harmonisation de casse éventuelle (`M_POSTE_DE_PILOTAGE/`)
reste une décision distincte, non tranchée.

---

## Table des matières

1. [Le besoin](#1-le-besoin)  
2. [Fondation en réponse au besoin](#2-fondation-en-réponse-au-besoin)  
3. [Résumé exécutif](#3-résumé-exécutif)  
4. [Les limites des approches actuelles](#4-les-limites-des-approches-actuelles)  
5. [La philosophie de conception](#5-la-philosophie-de-conception)  
6. [Le principe documentaire](#6-le-principe-documentaire)  
7. [L’ordre recommandé de remplissage](#7-lordre-recommandé-de-remplissage)  
8. [Pourquoi cette structure](#8-pourquoi-cette-structure)  
9. [Ce que fait Fondation](#9-ce-que-fait-fondation)  
10. [Ce que Fondation ne fait pas](#10-ce-que-fondation-ne-fait-pas)  
11. [Fondation et l’intelligence artificielle](#11-fondation-et-lintelligence-artificielle)  
12. [Fonctionnement](#12-fonctionnement)  
13. [Cas d’utilisation](#13-cas-dutilisation)  
14. [Évolutions futures](#14-évolutions-futures)  
15. [Roadmap](#15-roadmap)  
16. [FAQ](#16-faq)  
17. [Glossaire](#17-glossaire)  
18. [L’identité du projet](#18-lidentité-du-projet)

---

# 1. Le besoin

## 1.1 Beaucoup de projets commencent dans le désordre

Un projet commence rarement par une structure parfaite.

Il commence souvent par :

- une idée ;
- quelques fichiers ;
- des notes ;
- un dossier sur un ordinateur ;
- une conversation avec une IA ;
- un prototype ;
- un site en préparation ;
- un dépôt GitHub commencé trop vite ;
- des documents qu’on ne sait pas encore où ranger.

Au début, ce n’est pas grave. La personne qui porte le projet sait encore ce qu’elle fait. Elle sait où sont les fichiers, pourquoi ils existent et ce qu’il reste à faire.

Puis le projet grandit.

Les fichiers se multiplient. Les versions s’accumulent. Les brouillons restent à côté des documents officiels. Le site se mélange avec la documentation. Les fichiers légaux sont placés au mauvais endroit. Les consignes pour l’IA deviennent floues. Et quand vient le moment de publier ou de transmettre, le projet n’est plus aussi clair qu’il semblait l’être.

## 1.2 Le problème n’est pas seulement technique

Le problème n’est pas uniquement de savoir utiliser GitHub.

Le problème est plus simple et plus profond :

> Beaucoup de personnes ont un projet, mais pas de méthode claire pour l’organiser, l’expliquer et le publier proprement.

GitHub peut accueillir le projet.  
Markdown peut écrire la documentation.  
Une IA peut aider à rédiger.  
Mais aucun de ces outils ne dit naturellement :

- où mettre quoi ;
- quoi expliquer ;
- quoi ne pas publier ;
- quels fichiers sont officiels ;
- quels fichiers sont des brouillons ;
- comment préparer un projet pour quelqu’un d’autre ;
- comment éviter de tout mélanger.

## 1.3 Un besoin né de projets réels

Fondation est né d’un besoin concret.

Avant d’être pensé comme un modèle public, le projet devait d’abord servir de base commune pour organiser plusieurs projets personnels, techniques, documentaires ou publics.

Chaque projet avait ses propres besoins :

- certains demandaient une documentation forte ;
- certains avaient besoin d’une structure de site internet ;
- certains nécessitaient une attention aux données sensibles ;
- certains devaient être compréhensibles par une IA ;
- certains devaient pouvoir être publiés sur GitHub ;
- certains devaient rester transmissibles dans le temps.

Le constat est devenu évident :

> Repartir de zéro à chaque projet fait perdre de la cohérence.  
> Copier un ancien projet crée des doublons et des erreurs.  
> Il fallait un socle commun.

Fondation est cette tentative de socle.

## 1.4 Le besoin formulé simplement

Le besoin auquel Fondation répond tient en une phrase :

> Disposer d’un modèle de projet complet, lisible et réutilisable, qui aide à organiser, documenter et publier proprement un projet, même quand on ne maîtrise pas encore GitHub ou les conventions de documentation.

Ce besoin n’est pas réservé aux développeurs.

Il concerne aussi :

- les indépendants ;
- les commerçants ;
- les associations ;
- les projets citoyens ;
- les projets documentaires ;
- les projets open source ;
- les sites internet ;
- les projets construits avec l’aide d’une IA.

---

# 2. Fondation en réponse au besoin

Fondation propose une réponse simple :

> un template GitHub complet, expliqué et réutilisable.

Ce template donne un contenant avant de demander à l’utilisateur de tout inventer.

Il ne part pas du principe que la personne sait déjà :

- comment écrire un bon README ;
- comment ranger une documentation ;
- comment préparer un `.gitignore` ;
- comment séparer le site, le code, le légal et les tests ;
- comment expliquer un projet à Claude ou à une autre IA.

Fondation prépare ces emplacements.

L’utilisateur peut ensuite remplir ce qui lui sert et ignorer ce qui ne lui sert pas.

## 2.1 Un contenant complet, pas minimal

Fondation n’est pas un template minimal avec trois dossiers vides.

C’est un contenant complet.

Ce choix est volontaire.

Un template minimal paraît plus simple au départ, mais il laisse rapidement l’utilisateur seul face aux questions importantes :

- où mettre les documents légaux ?
- où mettre les logs ?
- où mettre les fichiers privés ?
- où mettre la base de données ?
- où mettre le site ?
- où mettre les tests ?
- où mettre les consignes pour une IA ?
- comment distinguer l’officiel du brouillon ?

Fondation préfère prévoir ces espaces dès le départ.

Tous les dossiers ne seront pas utilisés dans chaque projet.  
Ce n’est pas une erreur.  
C’est une réserve d’organisation.

## 2.2 Un template pédagogique

Fondation ne doit pas seulement contenir des dossiers.

Chaque répertoire important doit expliquer :

- à quoi il sert ;
- ce qu’on peut y mettre ;
- ce qu’il vaut mieux éviter ;
- comment le remplir ;
- quand il est optionnel ;
- quels risques il permet d’éviter.

Le template n’est donc pas seulement une arborescence.

C’est aussi un guide.

## 2.3 Une base d’abord personnelle, puis transmissible

Fondation est né comme une réponse à un besoin personnel : disposer d’une base commune pour ne pas recommencer l’organisation de chaque projet à zéro.

Cette origine est importante.

Le projet n’est pas né d’une volonté abstraite de créer un framework ou une méthode universelle. Il est né de plusieurs projets réels, de leurs difficultés concrètes, et du besoin de garder une cohérence entre eux.

Mais une base utile pour soi peut devenir utile pour d’autres.

Fondation vise donc deux usages :

1. servir de socle commun pour les projets de son créateur ;
2. devenir un template réutilisable par d’autres personnes qui veulent publier ou organiser un projet proprement.

## 2.4 Origine et filiation du projet

Fondation ne part pas de rien.

Avant Fondation, plusieurs essais de structure commune ont été produits, dont `PROJECT_FOUNDATION_COMMON`. Ces documents ont servi de base préparatoire : ils ont permis de tester des idées, de poser des règles, de réfléchir à la documentation commune et de comprendre ce qui devait être réutilisable d’un projet à l’autre.

Mais `PROJECT_FOUNDATION_COMMON` n’est plus le socle actif.

Il doit être compris comme une source historique, un brouillon V0 et une matière première.

Le socle actif devient **Fondation**.

Cette clarification évite de conserver deux bases concurrentes qui porteraient presque la même philosophie, mais avec des structures différentes. Fondation reprend ce qui est utile dans les essais précédents, puis le reformule dans une structure plus claire, plus pédagogique et plus adaptée à une publication GitHub.

La règle est donc :

```text
PROJECT_FOUNDATION_COMMON = source historique, brouillon V0 et matière première
Fondation                 = socle actif officiel
```

Les anciens documents peuvent être conservés en archive ou cités comme sources d’inspiration, mais ils ne doivent pas être utilisés comme structure concurrente.

---

# 3. Résumé exécutif

## Le problème

Les projets deviennent vite confus lorsqu’ils ne disposent pas d’une structure claire dès le départ.

Les débutants sur GitHub, mais aussi les porteurs de projets non techniques, peuvent avoir de bonnes idées sans savoir comment les présenter proprement.

## La réponse

Fondation propose un template GitHub complet, documenté et réutilisable.

Il sert à créer une base commune pour organiser un projet, le documenter, le préparer à la publication et le rendre compréhensible par un humain comme par une IA.

## Les engagements de conception

| Engagement | Statut | Raison |
|---|---|---|
| Une responsabilité = un dossier | ✅ | Éviter les dossiers fourre-tout. |
| Template complet, pas minimal | ✅ | Prévoir les besoins récurrents dès le départ. |
| Dossiers optionnels assumés | ✅ | Tous les projets n’ont pas les mêmes besoins. |
| README / ORGANISATION / STRUCTURE | ✅ | Séparer présentation, rangement et constat technique du contenu réel. |
| Ordre de remplissage officiel | ✅ | Clarifier quoi remplir d’abord pour éviter de construire sur du flou. |
| Modules nommés par niveau d’importance | ✅ | Clarifier module principal, secondaire, complémentaire et plugins. |
| Fondation comme socle actif officiel | ✅ | Éviter deux socles concurrents. |
| Aide aux débutants | ✅ | Rendre GitHub plus accessible. |
| Préparation au travail avec IA | ✅ | Aider Claude ou un agent IA à respecter la structure. |
| Suivi du projet dans `docs/` | 📋 | Prévoir un espace pour idées, tâches validées, décisions et avancement. |
| Poste de pilotage comme interface | 📋 | Préparer une future interface utilisateur du projet ou du programme. |
| Application d’aide au remplissage | 📋 | Prévue plus tard, non réalisée aujourd’hui. |
| Vérification automatique complète | 🔭 | Éventuelle, à décider selon les usages réels. |

---

# 4. Les limites des approches actuelles

## 4.1 Le dossier improvisé

Beaucoup de projets commencent dans un dossier libre.

C’est rapide, mais fragile.

Avec le temps, le dossier devient difficile à comprendre :

```text
projet/
├── test.md
├── old_README.md
├── final_v2_corrigé.md
├── site/
├── site ancien/
├── docs/
├── trucs/
├── important/
└── à trier/
```

Le problème n’est pas que la personne travaille mal.  
Le problème est qu’elle n’a pas de cadre.

## 4.2 Le README seul

Un README est utile, mais il ne suffit pas toujours.

Il présente le projet, mais il ne peut pas tout contenir :

- l’organisation complète ;
- l’inventaire réel ;
- les règles de publication ;
- les consignes IA ;
- les guides légaux ;
- les règles de sécurité ;
- les explications de chaque dossier.

Si tout est mis dans le README, le fichier devient trop long et n’est plus lu.

## 4.3 Le template trop minimal

Un template minimal est rassurant, mais il oublie souvent les besoins réels.

Il donne une impression de simplicité, puis l’utilisateur doit ajouter lui-même :

- les dossiers légaux ;
- les tests ;
- les logs ;
- les exports ;
- le site ;
- la base de données ;
- la documentation ;
- les consignes pour l’IA ;
- le suivi du projet ;
- la boîte à idées ;
- les décisions.

Fondation fait un autre choix : prévoir plus large, tout en expliquant que tout n’est pas obligatoire.

## 4.4 L’IA sans structure

Une IA peut aider à rédiger, corriger ou organiser.

Mais si le projet n’a pas de structure claire, l’IA peut aussi accentuer le désordre :

- elle invente des dossiers ;
- elle renomme trop vite ;
- elle mélange brouillon et officiel ;
- elle corrige un fichier sans voir les autres ;
- elle répète les mêmes explications partout.

Fondation vise à donner un cadre que l’IA doit respecter.

---

# 5. La philosophie de conception

## 5.1 Partir du besoin, pas de l’outil

**Le choix.** Fondation part du besoin d’organisation et de transmission, pas de GitHub lui-même.

**Le problème résolu.** Beaucoup de personnes veulent publier ou partager un projet, mais ne savent pas comment le structurer.

**L’alternative écartée.** Partir uniquement de la technique : Git, branches, workflows, CI/CD, conventions développeur.

**La conséquence.** Fondation reste compréhensible par une personne non spécialiste. GitHub est le support, pas le sujet principal.

## 5.2 Une responsabilité = un dossier

**Le choix.** Chaque dossier principal correspond à une responsabilité claire.

**Le problème résolu.** Les fichiers ne se mélangent pas tous au même endroit.

**L’alternative écartée.** Un dossier unique ou une racine surchargée où tout finit par se croiser.

**La conséquence.** Le projet devient plus lisible pour l’humain, pour un contributeur et pour une IA.

## 5.3 Des modules nommés par niveau d’importance

**Le choix.** Les grands modules du template sont nommés selon leur rôle dans un projet :

```text
M1_MODULE_PRINCIPAL/
M2_MODULE_SECONDAIRE/
M3_MODULE_COMPLEMENTAIRE/
M4_PLUGINS/
```

**Le problème résolu.** Les noms `M1_Core/`, `M2_Core/`, `M3_Core/` pouvaient donner l’impression que plusieurs dossiers étaient tous le “core” du projet, sans expliquer leur différence.

**L’alternative écartée.** Garder des noms trop génériques ou ambigus comme `M2_Core/` et `M3_Core/`.

**La conséquence.** La structure devient plus lisible :

- `M1_MODULE_PRINCIPAL/` correspond au module central du projet ;
- `M2_MODULE_SECONDAIRE/` correspond à un module important mais non principal ;
- `M3_MODULE_COMPLEMENTAIRE/` correspond à un module complémentaire ;
- `M4_PLUGINS/` correspond aux extensions optionnelles.

Le préfixe `M` signifie donc **module**, pas version, pas étape de roadmap.

## 5.4 Complet ne veut pas dire compliqué

**Le choix.** Fondation contient des dossiers qui ne seront pas utilisés dans tous les projets.

**Le problème résolu.** On évite d’oublier des zones importantes comme le légal, les logs, les tests, le site, la base de données, le suivi ou l’interface.

**L’alternative écartée.** Un template trop vide qui paraît simple mais laisse l’utilisateur sans guide.

**La conséquence.** Fondation assume d’être complet, mais chaque dossier doit être expliqué comme obligatoire, optionnel ou réservé à certains cas.

## 5.5 Documenter sans étouffer

**Le choix.** Utiliser trois rôles complémentaires : README, ORGANISATION et STRUCTURE.

**Le problème résolu.** On évite de tout mettre dans un seul fichier ou de répéter la même chose partout.

**L’alternative écartée.** Multiplier dans chaque petit dossier des fichiers automatiques concurrents pour la structure et l’inventaire.

**La conséquence.** Les grands dossiers sont bien expliqués ; les petits dossiers restent légers.

## 5.6 Préparer l’IA sans dépendre d’elle

**Le choix.** Fondation doit être utilisable sans IA, mais lisible par une IA.

**Le problème résolu.** Une IA peut aider à remplir, vérifier ou adapter le projet, mais elle doit respecter le cadre.

**L’alternative écartée.** Laisser l’IA inventer la structure ou reconstruire le contexte à chaque session.

**La conséquence.** Les fichiers `CLAUDE.md` et `AGENTS.md` donnent des consignes claires aux assistants.

## 5.7 Séparer interface et suivi humain

**Le choix.** Fondation distingue le poste de pilotage, qui relève de l’interface utilisateur, et le suivi du projet, qui relève de la documentation.

**Le problème résolu.** On évite de confondre l’écran de contrôle du programme avec les notes humaines de pilotage du projet.

**L’alternative écartée.** Utiliser un seul dossier pour tout : interface, suivi, idées, tâches, décisions, avancement.

**La conséquence.** Le dossier `M_POSTE_DE_PILOTAGE/` est réservé à l’interface ou au tableau de bord utilisateur du projet ou du programme, tandis qu’un espace dans `docs/` peut accueillir la boîte à idées, les tâches validées, les décisions et le suivi humain.

## 5.8 Remplir dans le bon ordre

**Le choix.** Fondation recommande un ordre de remplissage officiel.

**Le problème résolu.** Sans ordre clair, on risque de commencer par les dossiers techniques avant d’avoir clarifié le droit, la vision et les règles du projet.

**L’alternative écartée.** Remplir les dossiers au hasard, selon ce qui semble le plus urgent.

**La conséquence.** Le projet se construit sur une base plus saine : d’abord la licence, puis le sens, puis les règles, puis la technique, puis les modules.

---

# 6. Le principe documentaire

Fondation distingue trois rôles.

## 6.1 README

Le README explique le rôle.

Il répond à :

```text
Qu’est-ce que c’est ?
À quoi ça sert ?
Qui doit le lire ?
Comment commencer ?
```

À la racine, `README.md` présente Fondation.

Dans un dossier principal, `README.md` présente ce dossier.

## 6.2 ORGANISATION

Le fichier `ORGANISATION_*.md` explique le rangement.

Il répond à :

```text
Comment ce dossier est organisé ?
Où doit-on placer les fichiers ?
Qu’est-ce qui ne doit pas être mélangé ?
Quelles règles suivre ?
```

À la racine :

```text
ORGANISATION_DU_PROJET.md
```

Dans un dossier principal :

```text
STRUCTURE_NOM_DU_REPERTOIRE.md
```

## 6.3 STRUCTURE

La structure décrit le contenu réel et constitue l’inventaire technique lisible du projet.

Elle répond à :

```text
Quels fichiers existent ?
Quels sous-dossiers existent ?
Quelle est leur taille ?
Quand ont-ils été modifiés ?
Comment le projet est-il réellement organisé ?
```

La structure doit être factuelle et générée sans interprétation par IA.

Le script `update_structures_inventaires.py` produit `STRUCTURE_GENERALE.md` à la racine et, lorsque le seuil prévu est atteint, des `STRUCTURE_*.md` locaux. Les fichiers générés sont exclus de leurs propres calculs afin de conserver un résultat déterministe et idempotent.

> **La structure est l’inventaire lisible du projet.**

## 6.4 Règle appliquée

```text
Racine :
README.md
ORGANISATION_DU_PROJET.md
STRUCTURE_GENERALE.md

Répertoires principaux :
README.md
STRUCTURE_NOM_DU_REPERTOIRE.md

Répertoires secondaires :
STRUCTURE_NOM_DU_REPERTOIRE.md lorsqu’une structure locale est générée selon le seuil prévu
```

---

# 7. L’ordre recommandé de remplissage

Fondation ne doit pas être rempli dans n’importe quel ordre.

Le bon ordre n’est pas de commencer par les dossiers techniques, mais par les documents qui donnent le droit, le sens et les règles du projet.

L’ordre recommandé est le suivant :

```text
1. Licence
2. Livre blanc
3. Fondation documentaire
4. Livre technique
5. Modules du projet
6. Site, base de données, plugins et poste de pilotage
7. Tests, logs, suivi et documents complémentaires
```

## 7.1 Licence

La licence doit être clarifiée en premier.

Elle détermine ce que les autres peuvent faire avec le projet :

- utiliser ;
- copier ;
- modifier ;
- redistribuer ;
- contribuer ;
- réutiliser.

Sans licence claire, une publication GitHub reste juridiquement incomplète.

La licence répond à la question :

```text
Qu’est-ce que les autres ont le droit de faire avec ce projet ?
```

## 7.2 Livre blanc

Le livre blanc explique pourquoi le projet existe.

Il décrit :

- le besoin ;
- la vision ;
- les objectifs ;
- les limites ;
- les hypothèses ;
- le public visé ;
- l’identité du projet.

Il répond à la question :

```text
Pourquoi ce projet mérite-t-il d’exister ?
```

## 7.3 Fondation documentaire

La fondation documentaire fixe les règles durables du projet.

Elle contient :

- la philosophie ;
- la charte ;
- les principes d’organisation ;
- les conventions ;
- les décisions structurantes ;
- les documents d’autorité.

Elle répond à la question :

```text
Quelles règles doivent rester stables pendant toute la vie du projet ?
```

Les décisions structurantes et durables doivent être portées par les ADR.

## 7.4 Livre technique

Le livre technique traduit la vision en architecture concrète.

Il décrit :

- les choix techniques ;
- les modules ;
- les flux ;
- les dépendances ;
- les contraintes ;
- les données ;
- les limites d’implémentation.

Il répond à la question :

```text
Comment le projet peut-il être construit concrètement ?
```

## 7.5 Modules du projet

Une fois la licence, la vision, les règles et la technique clarifiées, les modules peuvent être remplis.

```text
M1_MODULE_PRINCIPAL/
M2_MODULE_SECONDAIRE/
M3_MODULE_COMPLEMENTAIRE/
M4_PLUGINS/
```

Chaque module doit être documenté selon son rôle réel dans le projet.

## 7.6 Site, base de données, plugins et poste de pilotage

Les parties spécialisées viennent ensuite :

- structure de site internet ;
- base de données ;
- plugins ;
- poste de pilotage ;
- interface utilisateur ;
- formulaires ;
- administration ;
- sécurité ;
- RGPD.

Elles ne doivent pas être remplies avant que le sens général du projet soit clair.

## 7.7 Tests, logs, suivi et documents complémentaires

Enfin viennent les éléments de validation, de suivi et de maintenance :

- tests ;
- logs ;
- boîte à idées ;
- tâches validées ;
- suivi projet ;
- décisions de suivi courant ;
- archives.

Ces éléments servent à accompagner le projet dans le temps, mais ils ne remplacent pas les documents fondateurs.

---

# 8. Pourquoi cette structure

Fondation sépare plusieurs responsabilités.

## 8.1 `docs/`

La documentation officielle du projet.

On y place :

- livre blanc ;
- livre technique ;
- documents de fondation ;
- légal et conformité ;
- guides ;
- décisions structurantes ;
- suivi documentaire du projet.

Les décisions structurantes concernent la philosophie, l’architecture, les règles durables et les choix qui engagent le projet dans le temps.

Les décisions structurantes et durables sont portées par les ADR.

Les décisions de suivi courant, les arbitrages de travail, les priorités et les tâches validées relèvent plutôt de `docs/suivi_projet/`.

## 8.2 `docs/suivi_projet/` — à prévoir

📋 Ce dossier est prévu pour accueillir le suivi humain du projet.

Il peut contenir :

```text
docs/suivi_projet/
├── README.md
├── BOITE_A_IDEES.md
├── IDEES_VALIDEES_TODO.md
├── SUIVI_PROJET.md
└── DECISIONS.md
```

Rôle des fichiers :

| Fichier | Rôle |
|---|---|
| `BOITE_A_IDEES.md` | idées libres, non validées |
| `IDEES_VALIDEES_TODO.md` | idées retenues qui deviennent des tâches |
| `SUIVI_PROJET.md` | avancement réel du projet |
| `DECISIONS.md` | décisions de suivi courant, arbitrages et raisons des choix de travail |

Cette séparation évite de transformer `M_POSTE_DE_PILOTAGE/` en dossier fourre-tout.

## 8.3 `M1_MODULE_PRINCIPAL/`

Le module principal du projet.

C’est ici que se place la partie centrale du projet, celle sans laquelle le projet n’a pas vraiment de sens.

Selon le projet dérivé, ce dossier peut contenir :

- le cœur fonctionnel ;
- le moteur principal ;
- la logique métier ;
- le code central ;
- le contenu principal ;
- les fichiers essentiels.

Ce module doit être documenté clairement, car il porte la responsabilité principale du projet.

## 8.4 `M2_MODULE_SECONDAIRE/`

Le module secondaire du projet.

Il contient une partie importante, mais qui vient après le module principal.

Ce dossier sert lorsque le projet comporte un deuxième bloc structurant.

Exemples possibles :

- synchronisation ;
- import/export ;
- interface secondaire ;
- traitement complémentaire ;
- couche de gestion ;
- module d’administration.

Le rôle exact doit être expliqué dans le projet dérivé.

## 8.5 `M3_MODULE_COMPLEMENTAIRE/`

Le module complémentaire du projet.

Il contient une partie utile, mais moins centrale que les deux premières.

Exemples possibles :

- exports avancés ;
- génération de rapports ;
- outils complémentaires ;
- automatisations ;
- connecteurs non essentiels.

Ce dossier évite de mélanger les fonctions complémentaires avec le module principal.

## 8.6 `M4_PLUGINS/`

Les plugins et extensions.

Ce dossier évite de mélanger le cœur du projet avec des ajouts optionnels.

Un plugin doit pouvoir être ajouté, retiré ou remplacé sans casser le module principal.

## 8.7 `M_POSTE_DE_PILOTAGE/`

Le poste de pilotage est l’interface utilisateur du projet ou du programme.

Il peut devenir :

- une interface graphique ;
- un tableau de bord ;
- une page de contrôle ;
- un écran de suivi visuel ;
- une future interface de l’application Fondation ;
- un outil permettant à l’utilisateur de remplir ou vérifier son projet.

Ce dossier ne doit pas être confondu avec le suivi documentaire du projet.

Le suivi humain, les idées, les tâches et les décisions doivent plutôt être placés dans `docs/suivi_projet/`.

## 8.8 `structure_site_internet/`

La structure prévue pour les projets ayant un site internet ou une base de données.

Ce dossier est un dossier-mère optionnel. Sa responsabilité unique est de regrouper la structure complète d’un projet web.

À l’intérieur, le principe “une responsabilité = un dossier” reste appliqué par sous-dossiers :

- site public ;
- base de données ;
- configuration ;
- sécurité ;
- RGPD ;
- logs ;
- emails ;
- formulaires ;
- administration ;
- cartographie ;
- IA optionnelle.

Tous les projets ne l’utiliseront pas.

## 8.9 `tests/`

Les tests du projet.

Ils peuvent être techniques, documentaires ou organisationnels.

## 8.10 `logs/`

Les journaux.

Ce dossier doit être traité avec prudence, car les logs peuvent contenir des informations sensibles.

---

# 9. Ce que fait Fondation

Fondation :

- propose une structure de départ ;
- explique les répertoires importants ;
- aide à organiser un projet ;
- aide à écrire une documentation de base ;
- prépare une publication GitHub ;
- aide à éviter les fichiers sensibles publiés par erreur ;
- donne un cadre aux assistants IA ;
- facilite la transmission d’un projet ;
- sert de base commune réutilisable ;
- recommande un ordre de remplissage ;
- distingue module principal, module secondaire, module complémentaire et plugins ;
- prévoit un espace pour le suivi humain du projet ;
- prévoit un futur poste de pilotage comme interface utilisateur.

Fondation ne remplace pas le contenu du projet.  
Il donne un cadre pour l’accueillir.

---

# 10. Ce que Fondation ne fait pas

Fondation n’est pas :

- un logiciel qui code le projet ;
- une application complète ;
- un générateur automatique finalisé ;
- une garantie juridique ;
- un outil de vérification RGPD complet ;
- une solution magique pour publier sans réfléchir ;
- un remplaçant de GitHub ;
- un remplaçant d’un développeur ;
- un remplaçant d’un conseil juridique ;
- un outil qui décide automatiquement quelles idées doivent être validées ;
- un tableau de bord déjà fonctionnel.

Fondation aide à mieux préparer.  
Il ne décide pas à la place de l’utilisateur.

---

# 11. Fondation et l’intelligence artificielle

## 11.1 Une aide, pas un pilote automatique

Fondation peut être utilisé avec une IA comme Claude, ChatGPT ou une IA locale.

Mais l’IA ne doit pas inventer la structure.

Elle doit lire les fichiers de repère, respecter les dossiers existants et signaler les ambiguïtés.

## 11.2 Les fichiers IA

Fondation prévoit notamment :

```text
CLAUDE.md
AGENTS.md
```

Ces fichiers servent à expliquer aux assistants :

- la philosophie du projet ;
- les dossiers à respecter ;
- les fichiers à ne pas modifier sans validation ;
- la différence entre document officiel, brouillon, inventaire et organisation ;
- la différence entre poste de pilotage et suivi documentaire ;
- la différence entre module principal, secondaire, complémentaire et plugins ;
- l’ordre recommandé de remplissage.

## 11.3 Hypothèse de travail

🧪 Fondation pourrait réduire les erreurs ou les confusions lors du travail avec une IA.

Mais ce bénéfice reste une hypothèse tant qu’il n’est pas mesuré.

Ce qui est décidé, en revanche, c’est le principe :

> une IA doit travailler dans une structure expliquée, pas dans un dossier confus.

---

# 12. Fonctionnement

## 12.1 Le geste de base

```text
idée ou projet dispersé
        ↓
licence clarifiée
        ↓
livre blanc
        ↓
fondation documentaire
        ↓
livre technique
        ↓
modules et dossiers spécialisés
        ↓
projet documenté
        ↓
publication GitHub plus propre
```

## 12.2 Étapes d’utilisation

1. Copier le template Fondation.
2. Lire le README.
3. Vérifier ou choisir la licence.
4. Lire ou remplir le livre blanc.
5. Compléter la fondation documentaire.
6. Compléter le livre technique.
7. Lire l’organisation du projet.
8. Identifier les dossiers utiles.
9. Supprimer ou ignorer ce qui ne sert pas.
10. Remplir les fichiers principaux.
11. Définir le rôle du module principal.
12. Définir le rôle du module secondaire si nécessaire.
13. Définir le rôle du module complémentaire si nécessaire.
14. Noter les idées dans la boîte à idées.
15. Transformer les idées validées en tâches.
16. Suivre l’avancement dans le suivi projet.
17. Vérifier l’inventaire.
18. Vérifier `.gitignore`.
19. Vérifier les données sensibles.
20. Publier ou transmettre le projet.

## 12.3 Ce qui reste humain

Fondation ne sait pas pourquoi un projet existe.

L’humain doit écrire :

- l’objectif ;
- les choix ;
- les limites ;
- les décisions ;
- les informations sensibles à protéger ;
- ce qui peut être publié ou non ;
- les idées à garder ;
- les idées validées ;
- les priorités ;
- le rôle réel de chaque module utilisé.

Fondation donne les cases.  
L’utilisateur garde le jugement.

---

# 13. Cas d’utilisation

## 13.1 Une personne qui découvre GitHub

Elle a un projet, mais ne sait pas comment le publier.

Fondation lui donne une base :

- un README à remplir ;
- une licence à clarifier ;
- une organisation déjà prévue ;
- des dossiers compréhensibles ;
- des avertissements sur les fichiers sensibles.

## 13.2 Un indépendant ou commerçant

Il veut documenter un projet lié à son activité : site, service, documentation, outil interne.

Fondation lui permet de séparer :

- les documents publics ;
- les documents privés ;
- le site ;
- les données ;
- les notes ;
- les éléments légaux ;
- les idées à garder pour plus tard.

## 13.3 Un développeur

Il veut démarrer un nouveau dépôt sans reconstruire toute la structure.

Fondation lui donne une base déjà organisée pour :

- licence ;
- livre blanc ;
- livre technique ;
- module principal ;
- module secondaire ;
- module complémentaire ;
- plugins ;
- tests ;
- documentation ;
- consignes IA ;
- suivi du projet.

## 13.4 Un projet de site internet

Le projet comporte une partie web, des formulaires, des données, des logs et des éléments légaux.

Fondation prévoit une structure dédiée au site et à la base de données.

## 13.5 Un projet documentaire ou citoyen

Le projet doit conserver des documents, décisions, preuves, notes et historiques.

Fondation aide à ne pas mélanger les documents officiels, les brouillons, les idées, les tâches et les archives.

## 13.6 Un projet open source

Le projet doit être compréhensible par des personnes extérieures.

Fondation aide à préparer :

- licence ;
- README ;
- livre blanc ;
- règles de contribution ;
- organisation ;
- inventaire ;
- consignes de travail ;
- suivi des décisions.

## 13.7 Un projet avec IA

L’utilisateur travaille avec Claude ou un autre assistant.

Fondation donne un cadre que l’IA peut lire avant d’agir.

## 13.8 Un futur outil avec interface

Le projet peut évoluer vers une application.

Dans ce cas, `M_POSTE_DE_PILOTAGE/` peut devenir l’espace de conception de l’interface utilisateur : tableau de bord, écrans, vues de contrôle, formulaires d’aide au remplissage.

---

# 14. Évolutions futures

## 14.1 Guides de remplissage

📋 Prévu.

Chaque fichier important pourrait être accompagné d’un guide simple :

- quoi écrire ;
- quoi éviter ;
- exemple court ;
- erreur fréquente.

## 14.2 Suivi de projet documentaire

📋 Prévu.

Créer ou formaliser un espace :

```text
docs/suivi_projet/
```

avec :

- boîte à idées ;
- idées validées / todo ;
- suivi d’avancement ;
- décisions.

## 14.3 Assistant de cohérence

🔭 Éventuel.

Un outil pourrait vérifier :

- dossiers manquants ;
- inventaires obsolètes ;
- liens cassés ;
- références à d’anciens noms ;
- fichiers sensibles oubliés ;
- respect de l’ordre recommandé de remplissage.

## 14.4 Application Fondation

📋 Prévu à long terme.

L’objectif serait une petite application guidant l’utilisateur pas à pas :

- choix du type de projet ;
- création du template ;
- choix ou rappel de licence ;
- remplissage du livre blanc ;
- remplissage des documents de fondation ;
- remplissage du livre technique ;
- vérification avant publication ;
- aide au `.gitignore` ;
- préparation GitHub.

L’application ne remplace pas le template.  
Elle l’aide à être utilisé correctement.

## 14.5 Poste de pilotage utilisateur

📋 Prévu.

Le poste de pilotage pourra devenir l’interface visible du projet ou du programme.

Il pourrait permettre :

- de voir l’état du projet ;
- de remplir les fichiers ;
- de vérifier les dossiers ;
- de suivre les alertes ;
- de préparer la publication ;
- de guider l’utilisateur sans qu’il doive ouvrir tous les fichiers Markdown à la main.

## 14.6 Variantes de templates

🔭 Éventuel.

Fondation pourrait proposer plusieurs profils :

- projet logiciel ;
- site internet ;
- documentation ;
- projet citoyen ;
- association ;
- commerce ;
- projet avec IA.

---

# 15. Roadmap

Cette roadmap décrit un ordre de travail, pas un calendrier.

Les préfixes `M1`, `M2`, `M3` et `M4` sont réservés aux modules de structure du template :

```text
M1_MODULE_PRINCIPAL/
M2_MODULE_SECONDAIRE/
M3_MODULE_COMPLEMENTAIRE/
M4_PLUGINS/
```

Pour éviter toute confusion, les étapes d’évolution du projet Fondation sont appelées **phases**.

## Phase 1 — Template GitHub Fondation 🔨

Objectif :

- structure claire ;
- fichiers principaux ;
- documentation de base ;
- règle README / ORGANISATION / STRUCTURE ;
- ordre recommandé de remplissage ;
- explications des dossiers ;
- noms de modules clairs.

## Phase 2 — Guides de remplissage 📋

Objectif :

- aider les utilisateurs à compléter chaque fichier ;
- fournir des exemples ;
- signaler les erreurs fréquentes ;
- expliquer quoi écrire dans chaque répertoire important ;
- guider dans l’ordre : licence, livre blanc, fondation documentaire, livre technique, modules, reste.

## Phase 3 — Suivi de projet 📋

Objectif :

- boîte à idées ;
- idées validées ;
- todo ;
- suivi d’avancement ;
- décisions ;
- priorités.

Ce suivi relève de la documentation du projet, par exemple dans :

```text
docs/suivi_projet/
```

Il ne doit pas être confondu avec le poste de pilotage.

## Phase 4 — Vérifications avant publication 📋

Objectif :

- vérifier `.gitignore` ;
- vérifier les données sensibles ;
- vérifier les liens ;
- vérifier les inventaires ;
- vérifier la cohérence documentaire ;
- vérifier la présence d’une licence ;
- préparer une publication GitHub plus propre.

## Phase 5 — Poste de pilotage / interface utilisateur 🔭

Objectif :

- interface simple ;
- tableau de bord ;
- aide au remplissage ;
- vue de contrôle du projet ;
- préparation à la publication.

Le poste de pilotage correspond à l’interface utilisateur du projet ou du programme.

## Phase 6 — Application Fondation 🔭

Objectif :

- accompagnement pas à pas ;
- génération ou adaptation du template ;
- aide à la publication GitHub ;
- vérification guidée des fichiers à compléter.

## Phase 7 — Écosystème de modèles 🔭

Objectif :

- variantes de Fondation selon les types de projets ;
- modèle site internet ;
- modèle logiciel ;
- modèle documentation ;
- modèle commerce ;
- modèle association ;
- modèle projet citoyen ;
- modèle projet avec IA.

---

# 16. FAQ

## Fondation est-il un logiciel ?

Pas encore.

Aujourd’hui, Fondation est d’abord un template GitHub documenté. Une application pourra venir plus tard.

## Faut-il connaître GitHub pour utiliser Fondation ?

Pas en profondeur.

Fondation est justement pensé pour aider les personnes qui ne savent pas encore bien organiser un dépôt.

## Par quoi faut-il commencer ?

Par la licence.

L’ordre recommandé est :

```text
1. Licence
2. Livre blanc
3. Fondation documentaire
4. Livre technique
5. Modules du projet
6. Site, base de données, plugins et poste de pilotage
7. Tests, logs, suivi et documents complémentaires
```

## Pourquoi commencer par la licence ?

Parce que la licence détermine ce que les autres ont le droit de faire avec le projet.

Sans licence claire, une publication GitHub reste juridiquement incomplète.

## Pourquoi le livre blanc vient-il avant le livre technique ?

Parce que le livre blanc explique le besoin, la vision et le sens du projet.

Le livre technique vient ensuite pour traduire cette vision en architecture concrète.

## Tous les dossiers doivent-ils être remplis ?

Non.

Certains dossiers sont prévus pour des besoins futurs ou pour des projets plus complets.

## Pourquoi ne pas faire un template plus simple ?

Parce qu’un template trop simple laisse souvent l’utilisateur seul dès que le projet grandit.

Fondation choisit d’être complet, mais expliqué.

## Quelle est la différence entre les modules M1, M2, M3 et M4 ?

Les modules indiquent le niveau ou la fonction dans le projet :

```text
M1_MODULE_PRINCIPAL/
= module central du projet

M2_MODULE_SECONDAIRE/
= deuxième module important

M3_MODULE_COMPLEMENTAIRE/
= module utile mais moins central

M4_PLUGINS/
= extensions optionnelles
```

Ces noms ne désignent pas des versions du projet.

## Le poste de pilotage est-il le suivi du projet ?

Non.

Le poste de pilotage correspond plutôt à l’interface utilisateur ou au tableau de bord du programme.

Le suivi humain du projet doit être rangé dans la documentation, par exemple dans `docs/suivi_projet/`.

## Que devient `PROJECT_FOUNDATION_COMMON` ?

`PROJECT_FOUNDATION_COMMON` n’est plus le socle actif.

Il est conservé comme source historique, brouillon V0 et matière première.

Le socle actif officiel est Fondation.

## Est-ce que Fondation protège automatiquement mes données sensibles ?

Non.

Fondation rappelle les zones de vigilance et propose une structure pour éviter les erreurs, mais l’utilisateur doit vérifier ce qu’il publie.

## Est-ce que Fondation remplace Claude ?

Non.

Fondation peut aider Claude à mieux comprendre un projet, mais il ne remplace pas l’assistant.

## Est-ce que Fondation est seulement pour les développeurs ?

Non.

Fondation peut servir à des projets documentaires, citoyens, associatifs, commerciaux ou personnels.

---

# 17. Glossaire

| Terme | Définition |
|---|---|
| **Fondation** | Template GitHub complet et documenté pour organiser, documenter et publier des projets. |
| **PROJECT_FOUNDATION_COMMON** | Ancienne base préparatoire ayant servi de source à Fondation. Elle n’est plus le socle actif ; elle est conservée comme source historique, brouillon V0 et matière première. |
| **Template** | Modèle de départ réutilisable. |
| **Licence** | Texte qui définit ce que les autres peuvent faire avec le projet : utiliser, copier, modifier, redistribuer ou contribuer. |
| **Livre blanc** | Document qui explique le besoin, la vision, le public visé, les limites et l’identité du projet. |
| **Fondation documentaire** | Ensemble des documents durables qui fixent les règles, la philosophie, les conventions et les décisions structurantes du projet. |
| **Livre technique** | Document qui traduit la vision en architecture concrète : modules, flux, dépendances, données, contraintes et choix techniques. |
| **README** | Fichier de présentation. |
| **ORGANISATION** | Fichier expliquant le rangement et les règles internes. |
| **STRUCTURE** | Fichier généré décrivant l’organisation réelle du projet et servant d’inventaire technique lisible. |
| **Répertoire principal** | Dossier important du projet, avec une responsabilité claire. |
| **Répertoire secondaire** | Sous-dossier plus ciblé, documenté seulement si utile. |
| **Module principal** | Partie centrale du projet, placée dans `M1_MODULE_PRINCIPAL/`. |
| **Module secondaire** | Deuxième bloc important du projet, placé dans `M2_MODULE_SECONDAIRE/`. |
| **Module complémentaire** | Bloc utile mais moins central, placé dans `M3_MODULE_COMPLEMENTAIRE/`. |
| **Plugins** | Extensions optionnelles, placées dans `M4_PLUGINS/`. |
| **Dossier optionnel** | Dossier prévu mais pas obligatoire dans tous les projets. |
| **Publication GitHub** | Mise en ligne du dépôt sur GitHub. |
| **Donnée sensible** | Information qui ne doit pas être publiée sans vérification. |
| **Agent IA** | Assistant logiciel ou IA pouvant lire ou modifier le projet selon des consignes. |
| **Boîte à idées** | Espace où l’on note des idées non encore validées. |
| **Todo / idées validées** | Liste des idées retenues qui deviennent des tâches. |
| **Suivi projet** | Espace documentaire qui indique l’état d’avancement du projet. |
| **Poste de pilotage** | Interface utilisateur ou tableau de bord du projet ou du programme. |
| **Phase** | Étape d’évolution du projet Fondation. À ne pas confondre avec les modules M1, M2, M3 et M4. |

---

# 18. L’identité du projet

Fondation n’est pas né comme un produit abstrait.

Il est né d’une expérience concrète : plusieurs projets différents, chacun avec ses besoins, ses documents, ses dossiers, ses risques de confusion et sa propre logique.

À force de recommencer, une évidence est apparue :

> ce n’est pas seulement chaque projet qu’il faut organiser ;  
> c’est aussi la manière de commencer les projets.

Fondation est cette base de départ.

Il ne prétend pas résoudre tous les problèmes.  
Il ne remplace pas le travail humain.  
Il ne remplace pas la réflexion.

Il propose un cadre.

Un cadre pour que les idées ne se perdent pas.  
Un cadre pour que les projets deviennent lisibles.  
Un cadre pour que le travail puisse être partagé, repris, transmis et amélioré.

Le cœur de Fondation tient en quatre verbes :

> **Structurer. Documenter. Transmettre. Réutiliser.**

Fondation commence comme une base personnelle réutilisable.  
Il peut devenir un outil collectif si d’autres y trouvent la même utilité.

À terme, Fondation pourra aussi devenir une application ou un poste de pilotage : non pas pour remplacer la structure Markdown, mais pour aider les utilisateurs à la remplir, la comprendre et la publier plus facilement.

---

## Texte de transmission

La signature officielle doit être reprise depuis :

```text
SIGNATURE_ALDABAR.md
```

Ce fichier reste la référence unique pour éviter les variantes contradictoires.
