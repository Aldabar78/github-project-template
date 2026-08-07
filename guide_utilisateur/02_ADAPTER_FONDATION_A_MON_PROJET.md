# Adapter Fondation à mon projet

> Comment transformer Fondation en projet personnel, sans tout casser.

---

## Deux manières d'utiliser Fondation

### 1. Comme dépôt de référence

On garde tout :

- l'historique ;
- le registre ADR (`docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`) ;
- les rapports de suivi (`archives/fondation/rapports/`) ;
- les documents de méthode (`docs/foundation_docs/`) ;
- la structure complète.

### 2. Comme base de nouveau projet

On peut choisir de simplifier :

- ignorer ou retirer certains rapports historiques ;
- ne garder que les dossiers utiles à votre projet réel ;
- remplacer les éléments propres à Fondation par les vôtres ;
- adapter la licence et la signature.

Voir `guide_utilisateur/README.md` pour le détail de cette distinction.

## Ce qu'il faut faire

### Renommer le projet

Remplacer « Fondation » par le nom de votre projet dans `README.md` en
priorité, puis dans les autres documents au fil de l'eau. Il n'est pas
nécessaire de tout faire d'un coup (voir `03_FICHIERS_A_COMPLETER.md` pour
l'ordre de priorité).

### Adapter la description

`README.md` décrit aujourd'hui ce qu'est Fondation. Remplacez cette
description par celle de votre propre projet, en gardant si vous le
souhaitez la même structure (rôle, structure du dépôt, licence).

### Choisir les dossiers utiles

Tous les projets n'ont pas besoin de tous les modules. Par exemple :

- un projet sans site internet n'a pas besoin de
  `structure_site_internet/` ;
- un petit projet peut n'utiliser que `M1_MODULE_PRINCIPAL/` et laisser
  `M2_MODULE_SECONDAIRE/`, `M3_MODULE_COMPLEMENTAIRE/` et `M4_PLUGINS/`
  vides ou les retirer.

Un dossier non utilisé peut simplement rester vide (avec ses fichiers de
repère) : ce n'est pas une erreur, Fondation le prévoit explicitement.

### Conserver ou retirer les historiques

C'est une décision à prendre consciemment, pas par défaut :

- **conserver** l'historique (ADR, rapports) aide à comprendre pourquoi la
  structure est ce qu'elle est, et peut servir d'exemple pour documenter vos
  propres décisions plus tard ;
- **retirer** les rapports de chantier de Fondation (dans
  `archives/fondation/rapports/`) est possible pour un nouveau projet qui n'a
  pas besoin de cet historique — ce ne sont pas des documents d'autorité,
  juste une trace de construction (voir `08_FAQ.md`).

### Distinguer méthode et contenu propre au nouveau projet

`docs/foundation_docs/` documente la méthode et la logique qui ont inspiré
Fondation (héritage du Core Gesyra). Ce sont des documents de référence, pas
des documents à réécrire pour votre projet : votre propre contenu va plutôt
dans `docs/livre_blanc/`, `docs/livre_technique/`, et les modules
(`M1_MODULE_PRINCIPAL/` etc.).

### Ne pas tout modifier d'un coup

Voir le conseil de `01_PAR_OU_COMMENCER.md` : avancez par étapes, avec des
commits raisonnables, plutôt qu'une seule grosse réécriture.
