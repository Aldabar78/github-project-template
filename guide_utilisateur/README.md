# guide_utilisateur

> Répond à une question simple : « Comment utiliser Fondation pour créer mon propre projet ? »

---

## Pourquoi ce dossier existe

`README.md` et `START_HERE.md` présentent Fondation dans son ensemble. Ce
dossier va plus loin : il accompagne pas à pas la transformation de
Fondation en **votre** projet, depuis le premier clonage jusqu'au premier
commit.

## Deux façons d'utiliser Fondation

Fondation peut servir de deux manières différentes, et il est utile de
choisir consciemment laquelle correspond à votre besoin avant de commencer.

### 1. Comme dépôt de référence complet

Vous gardez tout : l'historique, le registre ADR, les rapports de suivi
(`archives/fondation/rapports/`), les documents de méthode
(`docs/foundation_docs/`), la structure complète. C'est utile si vous voulez
étudier comment Fondation a été construit, ou si vous contribuez directement
à Fondation lui-même.

### 2. Comme base de départ pour un nouveau projet

Vous partez de Fondation, mais vous n'avez pas besoin de conserver tout son
historique de construction. Vous pouvez choisir de simplifier : ignorer ou
retirer certains rapports historiques, ne garder que les dossiers utiles à
votre projet, remplacer les éléments propres à Fondation par les vôtres.
C'est le cas le plus courant pour démarrer un nouveau projet.

Ce guide est écrit principalement pour le deuxième cas, mais reste utile
dans les deux.

## Inventaire

### 1. Fichiers de `guide_utilisateur/`

| Fichier | Rôle | Statut |
|---|---|---|
| `README.md` | Ce fichier — présente le guide et son mode d'emploi | Présent |
| `01_PAR_OU_COMMENCER.md` | Le parcours recommandé, étape par étape | Présent |
| `02_ADAPTER_FONDATION_A_MON_PROJET.md` | Transformer Fondation en projet personnel | Présent |
| `03_FICHIERS_A_COMPLETER.md` | Ce qu'il faut remplir en priorité | Présent |
| `04_GITIGNORE.md` | Comprendre et activer les exclusions Git | Présent |
| `05_LICENCE_ET_SIGNATURE.md` | Adapter la licence, le copyright et la signature | Présent |
| `06_UTILISER_AVEC_CLAUDE_OU_IA.md` | Travailler avec un assistant IA sur ce dépôt | Présent |
| `07_CHECKLIST_AVANT_PREMIER_COMMIT.md` | Vérifications finales avant de publier | Présent |
| `08_FAQ.md` | Questions fréquentes | Présent |

### 2. Répertoires de `guide_utilisateur/`

| Répertoire | Rôle | Statut |
|---|---|---|
| Aucun | — | — |

## Ce dossier n'est pas obligatoire

`guide_utilisateur/` est un outil de démarrage, pas une dépendance du
template. Une fois votre projet adapté, vous pouvez le conserver comme
aide, le supprimer, ou l'ignorer dans votre propre dépôt si vous ne
souhaitez pas le publier avec votre projet. (via .gitignore)

## Rappel

Ce guide ne remplace pas `README.md`, `START_HERE.md` ni les documents
d'autorité de `docs/foundation_docs/`. En cas de contradiction apparente,
ces documents font foi ; ce guide n'a vocation qu'à rendre le parcours plus
simple à suivre.
