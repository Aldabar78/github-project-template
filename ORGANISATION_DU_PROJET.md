# Organisation du projet — Fondation

Ce document explique **comment ranger concrètement** les contenus dans Fondation : quel dossier utiliser pour quel type de contenu, et quels noms sont actifs aujourd’hui.

Il ne répète pas la philosophie du projet. Pour l’intention générale et la vision d’ensemble, voir `README.md`.

Il ne liste pas non plus le contenu réel fichier par fichier. Pour cela, voir `STRUCTURE_GENERALE.md`, qui sert aussi d’inventaire technique lisible.

```text
README.md                 = présente le projet et sa philosophie
START_HERE.md             = propose une première lecture guidée
ORGANISATION_DU_PROJET.md = explique le rangement concret
STRUCTURE_GENERALE.md     = structure et inventaire technique lisible
ROADMAP.md                = suit les étapes prévues
CHANGELOG.md              = suit les changements importants
```

---

## Principe général

Une responsabilité = un dossier.

Chaque dossier doit avoir un rôle clair.

Un dossier ne doit pas devenir un fourre-tout.  
Un fichier ne doit pas servir à tout expliquer à la fois.

Fondation cherche à rester lisible pour :

- une personne qui découvre le projet ;
- une personne qui veut le réutiliser ;
- un développeur ;
- un contributeur ;
- un assistant IA.

---

## Fichiers à la racine

Les fichiers suivants restent à la racine du dépôt :

| Fichier | Rôle |
|---|---|
| `README.md` | Présentation générale du projet |
| `START_HERE.md` | Première lecture conseillée |
| `ORGANISATION_DU_PROJET.md` | Organisation concrète du dépôt |
| `STRUCTURE_GENERALE.md` | Structure globale et inventaire technique lisible |
| `ROADMAP.md` | Feuille de route |
| `CHANGELOG.md` | Suivi des changements |
| `LICENSE` | Licence du projet |
| `NOTICE` | Informations d’attribution et de licence |
| `.gitignore` | Exclusions Git |
| `SIGNATURE_ALDABAR.md` | Signature officielle |
| `CLAUDE.md` | Consignes pour Claude |
| `AGENTS.md` | Consignes pour agents IA |

Les fichiers communautaires liés à GitHub ne sont pas placés à la racine.  
Ils sont regroupés dans `.github/`.

---

## Fichiers communautaires GitHub

Les fichiers liés à la contribution, au support, à la sécurité et à la vie communautaire du dépôt sont rangés dans `.github/`.

| Fichier | Rôle |
|---|---|
| `.github/CONTRIBUTING.md` | Comment contribuer proprement au projet |
| `.github/CODE_OF_CONDUCT.md` | Charte de comportement |
| `.github/SECURITY.md` | Signalement des problèmes de sécurité |
| `.github/SUPPORT.md` | Où chercher de l’aide |
| `.github/ISSUE_TEMPLATE/` | Modèles d’issues GitHub |
| `.github/pull_request_template.md` | Modèle de Pull Request |

Aucune GitHub Action n’est imposée par Fondation.

---

## Dossiers principaux actifs

| Dossier | Rôle |
|---|---|
| `.github/` | Fichiers communautaires et modèles GitHub |
| `docs/` | Documentation officielle |
| `guide_utilisateur/` | Guide pratique pour adapter Fondation à un nouveau projet |
| `M1_MODULE_PRINCIPAL/` | Premier module principal |
| `M2_MODULE_SECONDAIRE/` | Module secondaire ou fonctionnalité importante |
| `M3_MODULE_COMPLEMENTAIRE/` | Module complémentaire |
| `M4_PLUGINS/` | Plugins et extensions |
| `M_poste_de_pilotage/` | Interface utilisateur ou tableau de bord |
| `structure_site_internet/` | Structure optionnelle site internet + base de données |
| `tests/` | Tests généraux |
| `logs/` | Journaux et traces techniques |

---

## Où ranger quoi

| Contenu | Emplacement conseillé |
|---|---|
| Document légal, RGPD ou conformité | `docs/LEGAL_ET_CONFORMITE/` |
| Document fondateur, vision, principes, architecture | `docs/foundation_docs/` |
| Livre blanc | `docs/livre_blanc/` |
| Livre technique | `docs/livre_technique/` |
| Suivi humain du projet, idées, tâches, décisions courantes | `docs/suivi_projet/` |
| Page, composant ou règle liée au site internet | `structure_site_internet/site_internet/` |
| Schéma, migration ou règle liée à une base de données | `structure_site_internet/base_de_donnees/` |
| Extension ou module optionnel | `M4_PLUGINS/` |
| Interface utilisateur, tableau de bord, écran de contrôle | `M_poste_de_pilotage/` |
| Tests généraux | `tests/` |
| Vrai journal d’exécution | `logs/` |

Les vrais logs, fichiers privés, accès, mots de passe, clés API et données sensibles ne doivent pas être publiés dans Git.

Voir `.gitignore`.

---

## Règles de rangement

Pour garder le dépôt lisible :

1. Ne pas mélanger documents officiels et brouillons.
2. Ne pas mélanger le site internet avec les modules principaux.
3. Ne pas mélanger les documents légaux avec le reste de `docs/`.
4. Ne pas placer de données sensibles réelles dans le dépôt public.
5. Garder une seule version officielle de chaque document important.
6. Mettre à jour ce document lorsque la structure change.
7. Utiliser `docs/LEGAL_ET_CONFORMITE/` pour les sujets légaux.
8. Utiliser `structure_site_internet/` uniquement pour la partie site internet / base de données.
9. Utiliser les modules `M1`, `M2` et `M3` pour les parties principales du projet.
10. Utiliser `M4_PLUGINS/` pour les extensions.
11. Utiliser `M_poste_de_pilotage/` pour l’interface ou le tableau de bord.
12. Utiliser `docs/suivi_projet/` pour le suivi humain du projet.

---

## Dossiers optionnels

Certains dossiers sont présents pour prévoir l’évolution des projets dérivés de Fondation.

Un projet peut ne pas utiliser tous les dossiers.  
Ce n’est pas une erreur.

Un projet dérivé peut donc :

- utiliser tous les dossiers ;
- n’en utiliser qu’une partie ;
- laisser certains dossiers vides ;
- supprimer certains dossiers inutiles ;
- compléter progressivement la structure.

Par défaut, conserver au maximum la structure initiale. Ne supprimer un dossier que si vous avez vérifié qu’il ne sert pas au projet.

La règle importante est que le rôle de chaque dossier reste clair.

---

## Règle documentaire Fondation

Fondation utilise plusieurs types de documents de repère.

| Fichier | Rôle |
|---|---|
| `README.md` | Explique le rôle du projet ou d’un dossier |
| `ORGANISATION_*.md` / `ORGANISATION_DU_PROJET.md` | Explique comment c’est organisé |
| `ROADMAP_*.md` / `ROADMAP.md` | Suit les étapes prévues |
| `CHANGELOG_*.md` / `CHANGELOG.md` | Suit les changements importants |
| `TESTS_*.md` | Décrit les tests ou vérifications |

Chaque document garde son rôle.

Un `README.md` ne doit pas devenir un inventaire complet.  
Un fichier `ORGANISATION_*.md` ne doit pas devenir une simple redite du `README.md`.  
Un `CHANGELOG.md` ne doit pas devenir une roadmap.  
Une `ROADMAP.md` ne doit pas devenir un historique de chantier.

---

## À la racine du projet

La racine contient les documents généraux du projet :

- `README.md`
- `START_HERE.md`
- `ORGANISATION_DU_PROJET.md`
- `STRUCTURE_GENERALE.md`
- `ROADMAP.md`
- `CHANGELOG.md`
- `LICENSE`
- `NOTICE`
- `.gitignore`
- `SIGNATURE_ALDABAR.md`
- `CLAUDE.md`
- `AGENTS.md`

Les fichiers communautaires sont dans `.github/`.

---

## Dans les répertoires principaux

Un répertoire principal peut contenir plusieurs types de fichiers de repère :

- `README.md` — présentation humaine du dossier ;
- `GUIDE_DE_RANGEMENT_*`, `REGLES_*`, `METHODOLOGIE_*` ou `ARCHITECTURE_*` — documents humains adaptés au rôle réel ;
- `STRUCTURE_NOM_DU_REPERTOIRE.md` — structure et inventaire lisible produit par `update_structures_inventaires.py`.
- `ROADMAP_NOM_DU_REPERTOIRE.md`, `CHANGELOG_NOM_DU_REPERTOIRE.md` ou `TESTS_NOM_DU_REPERTOIRE.md` — uniquement lorsqu’ils apportent une information utile.

Exemple :

```text
M1_MODULE_PRINCIPAL/
├── README.md
├── GUIDE_DE_RANGEMENT_M1_MODULE_PRINCIPAL.md
├── STRUCTURE_M1_MODULE_PRINCIPAL.md
├── ROADMAP_M1_MODULE_PRINCIPAL.md
├── CHANGELOG_M1_MODULE_PRINCIPAL.md
└── TESTS_M1_MODULE_PRINCIPAL.md
```

Tous ces fichiers ne sont pas obligatoires partout.

Ils doivent être ajoutés uniquement lorsqu’ils apportent une vraie information.

> **Note de compatibilité** — Fondation utilisait auparavant un système d’inventaire séparé. Ce fonctionnement est remplacé : `update_structures_inventaires.py` génère désormais `STRUCTURE_GENERALE.md` et les `STRUCTURE_*.md`, qui assurent ensemble la structure et l’inventaire technique lisible du projet.

### Génération des structures et de l’inventaire technique

Les fichiers `STRUCTURE_GENERALE.md` et `STRUCTURE_*.md` sont générés à partir de l’arborescence réelle du projet par le script Python fourni avec Fondation. Ils constituent à la fois la structure et l’inventaire technique lisible du projet :

- `update_structures_inventaires.py`.

La génération peut être déclenchée manuellement par l’utilisateur ou intégrée à une automatisation technique. Dans les deux cas, le contenu est calculé par les scripts à partir des fichiers et dossiers réellement présents.

Le mot « automatique » désigne donc une génération déterministe par script. Il ne s’agit pas d’un classement réalisé par une intelligence artificielle.

Aucune IA ne doit décider quels fichiers appartiennent à un dossier, inventer une catégorie, déplacer ou renommer des fichiers, compléter ou réorganiser l’inventaire technique selon son interprétation, ni modifier une structure générée à partir d’une analyse sémantique.

Les scripts décrivent l’état réel du disque. Ils ne prennent aucune décision documentaire. Les documents humains — notamment `GUIDE_DE_RANGEMENT_*.md`, `REGLES_*.md`, `METHODOLOGIE_*.md` et `ARCHITECTURE_*.md` — restent distincts des fichiers générés.

---

## Dans les répertoires secondaires

Un sous-dossier situé à l’intérieur d’un répertoire principal n’a pas besoin de toute la documentation complète.

La règle allégée est :

- `README_*.md` : utile si le rôle du dossier doit être expliqué ;
- `STRUCTURE_*.md` : à utiliser selon la profondeur et la complexité du dossier.

L’objectif est d’éviter une logique trop lourde du type :

```text
README + STRUCTURE partout
```

Dans les petits dossiers simples, un seul fichier de repère suffit souvent.  
Dans certains cas, aucun fichier documentaire dédié n’est nécessaire.

---

## Dossier `.github/`

Le dossier `.github/` regroupe ce qui concerne GitHub et la vie communautaire du dépôt.

Il peut contenir :

```text
.github/
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── ISSUE_TEMPLATE/
│   ├── bug_report.md
│   ├── feature_request.md
│   └── question.md
└── pull_request_template.md
```

Ce dossier ne doit pas être utilisé comme dossier de documentation générale du projet.

La documentation générale va dans `docs/`.

---

## Dossier `docs/`

Le dossier `docs/` contient la documentation officielle du projet.

Il peut contenir :

```text
docs/
├── foundation_docs/
├── LEGAL_ET_CONFORMITE/
├── livre_blanc/
├── livre_technique/
└── suivi_projet/
```

### `docs/foundation_docs/`

Ce dossier reçoit les documents fondateurs :

- principes ;
- vision ;
- architecture ;
- décisions structurantes ;
- règles générales ;
- guides de référence.

### `docs/LEGAL_ET_CONFORMITE/`

Ce dossier reçoit les documents légaux, RGPD et de conformité.

Ces documents sont des modèles.  
Ils doivent être adaptés, relus et validés avant toute publication réelle.

### `docs/livre_blanc/`

Ce dossier reçoit le livre blanc du projet.

Le livre blanc explique :

- pourquoi le projet existe ;
- à quel besoin il répond ;
- pour qui il est utile ;
- quelle est sa vision générale.

### `docs/livre_technique/`

Ce dossier reçoit le livre technique du projet.

Le livre technique explique :

- les choix techniques ;
- l’architecture ;
- les modules ;
- les dépendances éventuelles ;
- les contraintes de développement.

Dans Fondation, ce livre technique peut rester générique tant qu’aucun choix technique n’est imposé.

### `docs/suivi_projet/`

Ce dossier reçoit le suivi humain du projet :

- idées ;
- tâches ;
- décisions courantes ;
- avancement ;
- notes de suivi ;
- rapports éventuels.

Ce dossier ne doit pas être confondu avec `M_poste_de_pilotage/`.

```text
docs/suivi_projet/   = suivi humain du projet
M_poste_de_pilotage/ = interface utilisateur ou tableau de bord
```

---

## Dossier `guide_utilisateur/`

Le dossier `guide_utilisateur/` aide une personne à transformer Fondation en base pour son propre projet.

Il peut expliquer :

- par où commencer ;
- quels fichiers lire ;
- quels fichiers adapter ;
- comment choisir un nom de projet ;
- comment vérifier la licence ;
- comment adapter la signature ;
- comment configurer `.gitignore` ;
- comment travailler avec un assistant IA ;
- quoi vérifier avant le premier commit.

Ce dossier est une aide de démarrage.  
Il n’est pas obligatoire dans un projet dérivé.

Un utilisateur peut le conserver, le supprimer ou l’ignorer.

---

## Dossiers de modules

### `M1_MODULE_PRINCIPAL/`

Le dossier `M1_MODULE_PRINCIPAL/` reçoit le cœur principal du projet.

Il doit rester centré sur la responsabilité principale du projet.

### `M2_MODULE_SECONDAIRE/`

Le dossier `M2_MODULE_SECONDAIRE/` reçoit une fonctionnalité importante ou un deuxième module structurant.

Il permet de séparer une partie importante du projet du module principal.

### `M3_MODULE_COMPLEMENTAIRE/`

Le dossier `M3_MODULE_COMPLEMENTAIRE/` reçoit une partie complémentaire.

Elle peut être utile au projet, mais elle ne doit pas être mélangée avec le cœur principal.

### `M4_PLUGINS/`

Le dossier `M4_PLUGINS/` reçoit les plugins, extensions ou connecteurs.

La logique générale est :

```text
M1/M2/M3   = modules principaux ou internes
M4_PLUGINS = extensions optionnelles
```

---

## Dossier `M_poste_de_pilotage/`

Le dossier `M_poste_de_pilotage/` est prévu pour l’interface utilisateur ou le tableau de bord du projet.

Il peut devenir :

- une interface graphique ;
- un tableau de bord ;
- une page de contrôle ;
- un outil de pilotage ;
- un écran permettant à l’utilisateur de remplir ou vérifier son projet.

Ce dossier ne doit pas être confondu avec le suivi humain du projet.

```text
M_poste_de_pilotage/ = interface utilisateur / tableau de bord
docs/suivi_projet/  = suivi humain du projet
```

---

## Dossier `structure_site_internet/`

Le dossier `structure_site_internet/` est un module optionnel prévu pour les projets qui auront besoin d’un site internet et/ou d’une base de données.

Il ne construit pas de site.  
Il ne crée pas de base de données.  
Il prépare un cadre d’organisation.

Un projet peut l’utiliser, l’adapter ou l’ignorer.

Structure générale :

```text
structure_site_internet/
├── base_de_donnees/
├── site_internet/
└── docs_module/
```

### `structure_site_internet/site_internet/`

Ce dossier prépare l’organisation d’un éventuel site internet.

Il peut servir à prévoir :

- les pages ;
- les styles ;
- les scripts ;
- les images ;
- les mentions légales ;
- le RGPD ;
- les logs ;
- la configuration ;
- la sécurité ;
- l’espace privé ;
- l’espace public ;
- les formulaires ;
- les emails ;
- les API ;
- le stockage ;
- l’accessibilité ;
- le référencement ;
- la maintenance ;
- le déploiement ;
- les environnements ;
- le monitoring ;
- les imports et exports ;
- les statistiques ;
- le cache ;
- les langues ;
- l’administration ;
- la recherche ;
- la cartographie optionnelle ;
- les agents IA optionnels.

Tous ces dossiers ne seront pas forcément utilisés.

Ils servent de repères pour éviter de mélanger les responsabilités si le projet devient plus grand.

### `structure_site_internet/base_de_donnees/`

Ce dossier prépare l’organisation d’une éventuelle base de données.

Il peut servir à prévoir :

- le schéma ;
- les migrations ;
- les données d’exemple ;
- les imports et exports ;
- les sauvegardes ;
- les logs d’erreurs ;
- les tests ;
- la documentation ;
- les données personnelles ;
- les permissions d’accès ;
- les performances et index.

### `structure_site_internet/docs_module/`

Ce dossier contient la documentation propre au module site internet / base de données.

Il sert à expliquer comment utiliser cette structure, ce qu’elle contient et ce qu’il reste à décider.

---

## Dossier `logs/`

Le dossier `logs/` est prévu pour les journaux et traces du projet.

Attention : les vrais fichiers de logs peuvent contenir des informations sensibles.

Ils ne doivent pas être publiés sur GitHub.

La règle de publication doit être contrôlée dans `.gitignore`.

Dans un template public, le dossier peut exister pour montrer l’emplacement prévu.  
Dans un projet réel, son contenu doit être exclu si nécessaire.

---

## Dossier `tests/`

Le dossier `tests/` contient les tests généraux du projet.

Selon les besoins, il peut contenir :

- tests de structure ;
- tests de cohérence documentaire ;
- tests de liens ;
- tests techniques ;
- tests liés au site internet ;
- tests liés à la base de données.

---

## Données sensibles

Aucune donnée sensible réelle ne doit être publiée dans le dépôt.

Cela concerne notamment :

- mots de passe ;
- clés API ;
- fichiers `.env` ;
- certificats privés ;
- accès serveur ;
- accès base de données ;
- données personnelles ;
- exports privés ;
- logs réels ;
- sauvegardes réelles.

Les dossiers prévus pour ces éléments peuvent exister dans Fondation, mais leur contenu réel doit être protégé.

Voir `.gitignore`.

---

## Noms actifs

Les noms actifs actuels sont :

- `.github/`
- `docs/`
- `guide_utilisateur/`
- `M1_MODULE_PRINCIPAL/`
- `M2_MODULE_SECONDAIRE/`
- `M3_MODULE_COMPLEMENTAIRE/`
- `M4_PLUGINS/`
- `M_poste_de_pilotage/`
- `structure_site_internet/`
- `tests/`
- `logs/`

---

## Noms à ne pas réintroduire sans décision explicite

Les anciens noms ou dossiers suivants ne doivent pas être réintroduits sans décision claire :

```text
0_BASE_COMMUNE_PROJET/
M2_Synchronisation/
M3_Exports/
plugins/
scripts/
examples/
tableau_de_bord/
poste_de_pilotage/
STRUCTURE_DEPOT.md
```

---

## Points d’attention

- `M_poste_de_pilotage/` désigne l’interface utilisateur ou le tableau de bord.
- `docs/suivi_projet/` désigne le suivi humain du projet.
- `structure_site_internet/` est optionnel.
- Les vrais logs doivent être protégés par `.gitignore`.
- Les documents légaux sont des modèles à adapter et à faire valider avant usage réel.
- Les fichiers communautaires GitHub sont dans `.github/`, pas à la racine.
- Les fichiers `CLAUDE.md` et `AGENTS.md` restent à la racine pour être facilement trouvés par les assistants IA.

---

## Mise à jour de ce document

Ce document doit être mis à jour lorsqu’un changement touche la structure générale du dépôt.

Exemples :

- ajout d’un dossier principal ;
- suppression d’un dossier principal ;
- renommage d’un dossier ;
- déplacement d’un type de document ;
- modification de la règle documentaire ;
- déplacement de fichiers communautaires ;
- changement du rôle d’un module.

---

## Texte de transmission

Ce projet est né de la conviction que notre travail prend de la valeur lorsqu’il est partagé.

Utilisez-le, améliorez-le, partagez-le et transmettez-le à votre tour.

**« Le savoir grandit lorsqu’il est partagé. »**  
**— Aldabar**