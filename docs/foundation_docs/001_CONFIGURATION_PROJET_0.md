# CONFIGURATION_PROJET_0

> **Statut** : modèle Fondation à adapter  
> **Fichier associé** : `templates/foundation_project.yaml`  
> **Principe** : une source structurée pour les informations répétitives du projet.

## Objectif

`foundation_project.yaml` centralise les informations courtes, stables et réutilisables d’un projet :
identité, responsables, dépôt GitHub, sites, domaines, licences, contacts, gouvernance, données,
sécurité, qualité, publication et paramètres de génération documentaire.

Il complète les documents narratifs de Fondation sans les remplacer.

## Répartition des responsabilités

- **Livre blanc** : vision, besoin, objectifs, contexte et périmètre.
- **Constitution / Philosophie** : principes et règles fondamentales.
- **Architecture / Décisions** : choix techniques et décisions structurantes.
- **STRUCTURE_GENERALE.md / STRUCTURE_*.md** : constat automatique de l’organisation réelle du projet.
- **foundation_project.yaml** : données structurées, courtes et répétitives.
- **Scripts** : constatent, vérifient et préparent.
- **IA** : peut proposer lorsque cela est explicitement autorisé.
- **Humain** : valide les décisions et l’application.

## Règle fondamentale

> Une information inconnue n’est jamais inventée.

Les valeurs inconnues restent vides ou sont signalées avec le marqueur configuré :

```yaml
generation:
  unknown_value_marker: "À compléter"
```

## Niveaux de remplissage

### Niveau minimum

À renseigner pour initialiser un projet :

- `project.name`
- `project.description_short`
- `project.status`
- `ownership.owner_name`
- `github.repository_name`
- `licenses.code.identifier`

### Niveau recommandé

À compléter dès que l’information est connue :

- nom public et slug ;
- mainteneur et développeur ;
- dépôt GitHub complet ;
- sites et domaines ;
- contacts ;
- licences de documentation ;
- architecture générale ;
- chemins documentaires ;
- publication et support.

### Niveau avancé

À utiliser selon la nature du projet :

- gouvernance ;
- données personnelles ;
- confidentialité ;
- sécurité ;
- dépendances ;
- tests et qualité ;
- financement ;
- canaux de publication ;
- automatisations ;
- génération documentaire.

## Catégories du fichier YAML

### `schema`

Version du schéma de configuration Fondation.

### `project`

Identité générale : nom, description, version, statut, maturité, langues, plateformes et publics.

### `ownership`

Propriété du projet et informations liées au copyright.

### `people`

Rôles humains : propriétaire, responsable produit, mainteneur, développeur, documentation,
sécurité, juridique et contributeurs.

### `governance`

Règles de décision, validation et contribution.

### `github`

Dépôt, propriétaire GitHub, branche principale, Issues, Discussions, Wiki, Projects et Releases.

### `websites` et `domains`

Site principal, documentation, démonstration, support et noms de domaine.

### `contacts` et `social`

Adresses fonctionnelles et canaux publics.

### `licenses`

Licences du code, de la documentation, des ressources et notices tierces.

### `legal`

Informations juridiques et conformité. Les champs juridiques ne doivent jamais être préremplis
par supposition.

### `branding`

Nom d’affichage, slogan, logos, favicon, couleurs et polices.

### `technical`

Langages, plateformes, répertoires, outils et interfaces disponibles.

### `architecture`

Style d’architecture, modules, services et API externes.

### `data`

Types de données manipulées, stockage, formats d’entrée/sortie, sauvegarde et suppression.

### `security` et `privacy`

Règles de sécurité, protection des fichiers, authentification, chiffrement, télémétrie et vie privée.

### `quality`

Tests, linting, formatage, typage, déterminisme et non-altération.

### `dependencies`

Dépendances d’exécution et de développement, verrouillage et politique de mise à jour.

### `documentation`

Conventions Markdown, langues, suffixes de version et fichiers de pilotage.

### `documents`

Chemins des principaux documents de référence.

### `publication`

État de publication, releases, registre de paquets et versionnage.

### `funding`

Financement, sponsors et dons éventuels.

### `support`

Mode de support, langues et politique de versions supportées.

### `automation`

Scripts fournis par Fondation. Pour la structure/inventaire lisible, Fondation utilise
`update_structures_inventaires.py`, qui génère `STRUCTURE_GENERALE.md` et les `STRUCTURE_*.md`.
Ces fichiers servent également d’inventaire technique lisible.

### `generation`

Règles de génération documentaire, modes `check`, `preview`, `apply`, sources prioritaires,
fichiers protégés et sections automatiques.

### `validation`

Contrôles à effectuer avant application.

### `reports`

Rapports produits par le futur générateur documentaire.

## Priorité des sources

Lorsqu’une donnée apparaît dans plusieurs sources, le générateur doit signaler les contradictions.
Il ne doit pas choisir silencieusement entre deux valeurs incompatibles.

La priorité proposée est :

1. `foundation_project.yaml` pour les données structurées explicitement renseignées ;
2. Livre blanc ;
3. Constitution ;
4. Philosophie ;
5. Décisions ;
6. Architecture ;
7. Glossaire ;
8. Roadmap ;
9. Structures générées.

Cette priorité n’autorise pas à écraser une décision humaine plus récente.

## Génération automatique

Le fichier prévoit trois modes :

```text
check   → contrôle uniquement
preview → génère une proposition sans modifier les sources
apply   → applique explicitement les changements validés
```

Le mode `apply` doit rester volontaire.

## Structure et inventaire

Fondation suit désormais le principe :

> **La structure est l’inventaire lisible du projet.**

Le script `update_structures_inventaires.py` produit :

- `STRUCTURE_GENERALE.md` à la racine ;
- des `STRUCTURE_*.md` locaux à partir du seuil défini ;
- un résumé de taille, nombre de fichiers/répertoires et dernière modification ;
- une arborescence lisible avec taille et date ;
- un résultat déterministe et idempotent.

Les fichiers `STRUCTURE` générés sont exclus des calculs pour éviter les boucles et les dérives.

## IA

Par défaut :

```yaml
generation:
  allow_ai_generation: false
  allow_ai_suggestions: true
  human_validation_required: true
```

L’IA peut donc préparer ou proposer du contenu, mais elle ne constitue pas une source d’autorité
et ne doit pas modifier silencieusement le projet.

## Fichier modèle

Le modèle complet est fourni dans :

```text
templates/foundation_project.yaml
```

Il est volontairement exhaustif. Un petit projet peut laisser de nombreux champs vides.
L’objectif n’est pas de tout remplir immédiatement, mais de disposer d’un cadre commun
réutilisable quand les informations deviennent disponibles.
