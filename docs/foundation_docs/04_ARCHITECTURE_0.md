# 04_ARCHITECTURE

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** architecture globale du projet

## Objectif

Décrire l’organisation générale du projet, ses principaux composants, leurs responsabilités et le sens des relations entre eux.

Ce document doit permettre de comprendre :

* comment le projet est structuré ;
* quels sont ses éléments principaux ;
* comment les informations, les actions ou les données circulent ;
* quelles dépendances sont autorisées ;
* quelles frontières doivent être respectées ;
* où se trouvent les responsabilités.

Les contrats détaillés entre composants sont décrits dans `18_INTERFACES`.

## Périmètre

Ce document contient :

* la vue d’ensemble de l’architecture ;
* les principaux composants ;
* les responsabilités générales ;
* les flux principaux ;
* les règles de dépendance ;
* les frontières du système ;
* l’organisation générale du dépôt ou des ressources ;
* les invariants architecturaux.

Il ne contient pas :

* les signatures techniques détaillées ;
* les structures de données complètes ;
* les formats précis d’échange ;
* les paramètres d’API ;
* les règles métier détaillées ;
* les instructions d’installation ;
* les tâches de développement.

Ces éléments sont définis dans les documents spécialisés.

## Principe général

L’architecture doit être proportionnée au besoin réel du projet.

Elle doit privilégier :

* la simplicité ;
* la séparation des responsabilités ;
* la compréhension ;
* la maintenabilité ;
* la modularité utile ;
* la limitation des dépendances ;
* la possibilité de remplacer un composant ;
* la traçabilité des flux ;
* la cohérence avec le résultat attendu.

L’architecture ne doit pas devenir un objectif en soi.

Elle existe pour permettre au projet de produire le résultat défini dans `03_RESULTAT_ATTENDU`.

## Type de projet

Indiquer ici la nature principale du projet.

* **Type :** [logiciel / site internet / service / documentation / étude / infrastructure / projet matériel / projet mixte]
* **Mode d’utilisation :** [local / en ligne / distribué / manuel / automatisé / hybride]
* **Public principal :** [public concerné]
* **Environnement principal :** [ordinateur, serveur, navigateur, organisation, terrain, autre]
* **Niveau de complexité visé :** [minimal / modulaire / distribué / autre]

## Vue d’ensemble

Décrire l’architecture en quelques phrases simples.

### Formulation

```text
Le projet est organisé autour de [nombre ou type de composants principaux].

Chaque composant possède une responsabilité identifiable.

Les informations circulent depuis [origine]
vers [traitement ou organisation]
puis vers [résultat ou destinataire].

Les composants critiques restent séparés des composants optionnels.
```

## Schéma global

Adapter le schéma suivant au projet.

```text
[ ENTRÉES / BESOINS / SOURCES ]
              │
              ▼
[ COMPOSANT OU ÉTAPE PRINCIPALE 1 ]
              │
              ▼
[ COMPOSANT OU ÉTAPE PRINCIPALE 2 ]
              │
              ▼
[ RÉSULTAT / SERVICE / LIVRABLE ]
              │
              ▼
[ UTILISATEURS / DESTINATAIRES ]


## Vue générale de l'architecture — Représentation visuelle

```mermaid
flowchart TD
    A["Entrées<br/>(besoins/sources)"]
    B["Composant<br/>Principal 1"]
    C["Composant<br/>Principal 2"]
    D["Résultat /<br/>Service"]
    E["Utilisateurs /<br/>Destinataires"]
    OPT["Composants<br/>Optionnels"]
    
    A --> B
    B --> C
    C --> D
    D --> E
    OPT -.-> B
    
    style D fill:#e3f2fd
    style E fill:#f3e5f5
    style OPT fill:#fffde7
```

```

Les composants optionnels peuvent être représentés séparément :

```text
                         ┌─────────────────────┐
                         │ COMPOSANT OPTIONNEL │
                         └──────────┬──────────┘
                                    │
[ FLUX PRINCIPAL ] ─────────────────┘
```

## Composants principaux

Chaque composant doit posséder une responsabilité principale clairement identifiable.

| Composant             | Responsabilité principale | Obligatoire | Dépend de |
| --------------------- | ------------------------- | ----------: | --------- |
| [Composant 1]         | [Responsabilité]          |   Oui / Non | [Élément] |
| [Composant 2]         | [Responsabilité]          |   Oui / Non | [Élément] |
| [Composant 3]         | [Responsabilité]          |   Oui / Non | [Élément] |
| [Composant optionnel] | [Responsabilité]          |         Non | [Élément] |

Un composant peut être :

* un module logiciel ;
* un service ;
* une base de données ;
* une interface ;
* une procédure ;
* un document ;
* un rôle humain ;
* un appareil ;
* un fournisseur externe ;
* une étape de travail ;
* une infrastructure ;
* un ensemble cohérent de ressources.

## Responsabilités

Pour chaque composant important, préciser au minimum :

### [Nom du composant]

* **Rôle :** [responsabilité principale]
* **Entrées :** [informations, données, demandes ou ressources reçues]
* **Sorties :** [résultats produits]
* **Dépendances :** [éléments nécessaires]
* **Ne doit pas :** [responsabilités explicitement exclues]
* **Caractère :** [obligatoire / optionnel / externe / remplaçable]

Répéter cette section pour chaque composant structurant.

## Flux principal

Décrire le déroulement principal du projet depuis l’entrée jusqu’au résultat.

### Exemple de structure

1. Le projet reçoit ou identifie [entrée].
2. [Composant 1] vérifie ou prépare [élément].
3. [Composant 2] transforme ou traite [élément].
4. [Composant 3] organise ou conserve [résultat intermédiaire].
5. [Composant 4] produit [livrable].
6. L’utilisateur ou le destinataire obtient [résultat final].

Le flux doit rester compréhensible sans nécessiter la lecture du code ou des contrats détaillés.

## Flux secondaires

Décrire les flux qui ne font pas partie du chemin principal, par exemple :

* administration ;
* configuration ;
* authentification ;
* sauvegarde ;
* import ;
* export ;
* synchronisation ;
* maintenance ;
* modération ;
* contrôle humain ;
* traitement des erreurs ;
* archivage ;
* communication avec un service externe.

| Flux secondaire | Déclencheur | Composants concernés | Résultat   |
| --------------- | ----------- | -------------------- | ---------- |
| [Flux 1]        | [Événement] | [Composants]         | [Résultat] |
| [Flux 2]        | [Événement] | [Composants]         | [Résultat] |

## Sens des dépendances

Les dépendances doivent suivre un sens clair.

### Principe

Un composant de niveau bas ne doit pas dépendre inutilement d’un composant de niveau plus élevé.

Exemple générique :

```text
[ Présentation ]
       │
       ▼
[ Application / Coordination ]
       │
       ▼
[ Métier / Fonctions principales ]
       │
       ▼
[ Données / Infrastructure ]
```

Selon le projet, une autre organisation peut être utilisée, mais elle doit être expliquée.

### Règles

* Les dépendances circulaires doivent être évitées.
* Un composant ne doit pas connaître les détails internes d’un autre composant sans nécessité.
* Les échanges importants doivent passer par des interfaces ou des conventions définies.
* Un composant optionnel ne doit pas devenir indispensable sans décision explicite.
* Un service externe doit être isolé autant que raisonnablement possible.
* La suppression d’un composant secondaire ne doit pas rendre inutilisable le cœur du projet.
* Une dépendance importante doit être documentée dans les fichiers appropriés.

## Architecture logique

L’architecture logique décrit les responsabilités indépendamment des technologies utilisées.

### Couches ou domaines possibles

Selon le projet, l’architecture peut distinguer :

* présentation ;
* coordination ;
* logique métier ;
* données ;
* infrastructure ;
* sécurité ;
* intégrations ;
* documentation ;
* administration ;
* contrôle humain.

| Couche ou domaine | Responsabilité                 | Exemples d’éléments             |
| ----------------- | ------------------------------ | ------------------------------- |
| Présentation      | Interaction avec l’utilisateur | interface, formulaire, document |
| Coordination      | Organisation des actions       | service, workflow, contrôleur   |
| Métier            | Règles propres au projet       | calcul, validation, décision    |
| Données           | Conservation et accès          | base, fichiers, registre        |
| Infrastructure    | Exécution et hébergement       | serveur, réseau, matériel       |
| Intégrations      | Services externes              | API, fournisseur, plugin        |

Toutes ces couches ne sont pas obligatoires.

Le projet doit uniquement conserver celles qui répondent à un besoin réel.

## Architecture physique ou opérationnelle

Décrire où les composants sont réellement installés, hébergés ou utilisés.

### Exemple

```text
[ Utilisateur ]
      │
      ▼
[ Navigateur ou interface locale ]
      │
      ▼
[ Application ou service ]
      │
      ▼
[ Stockage ou base de données ]
```

### Éléments à préciser

* emplacement des composants ;
* appareils concernés ;
* serveurs ou services utilisés ;
* dépendances réseau ;
* environnements d’exécution ;
* stockage des données ;
* mécanismes de sauvegarde ;
* éléments externes ;
* responsabilités humaines.

## Frontières du système

La frontière du système distingue ce qui appartient au projet de ce qui reste extérieur.

### À l’intérieur du système

* [Composant]
* [Donnée]
* [Responsabilité]
* [Infrastructure]

### À l’extérieur du système

* [Service tiers]
* [Responsabilité de l’utilisateur]
* [Système partenaire]
* [Obligation d’un autre acteur]

### Sous contrôle du projet

* [Élément maîtrisé]
* [Élément configurable]
* [Élément remplaçable]

### Hors contrôle direct

* [Service externe]
* [Connexion réseau]
* [Réglementation]
* [Comportement d’un fournisseur]
* [Équipement de l’utilisateur]

Une dépendance extérieure ne doit pas être présentée comme garantie par le projet.

## Composants externes

Pour chaque service, outil ou acteur externe important, préciser :

| Élément externe | Utilité | Données échangées | Obligatoire | Alternative   |
| --------------- | ------- | ----------------- | ----------: | ------------- |
| [Service 1]     | [Rôle]  | [Données]         |   Oui / Non | [Alternative] |
| [Service 2]     | [Rôle]  | [Données]         |   Oui / Non | [Alternative] |

Les risques associés sont détaillés dans les documents consacrés :

* aux dépendances ;
* à la sécurité ;
* aux données ;
* à la continuité ;
* aux licences.

## Données

L’architecture doit indiquer les grandes catégories de données manipulées.

| Catégorie  | Origine   | Traitement   | Stockage      | Destinataire   |
| ---------- | --------- | ------------ | ------------- | -------------- |
| [Donnée 1] | [Origine] | [Traitement] | [Emplacement] | [Destinataire] |
| [Donnée 2] | [Origine] | [Traitement] | [Emplacement] | [Destinataire] |

Les structures détaillées sont décrites dans `05_MODELES_DE_DONNEES`.

### Principes généraux

* Chaque donnée doit avoir une utilité identifiable.
* Les données sensibles doivent être repérées.
* Les flux sortants doivent être documentés.
* La durée de conservation doit être définie lorsqu’elle est pertinente.
* Les données ne doivent pas être dupliquées sans nécessité.
* La source d’autorité d’une donnée importante doit être connue.

## Interfaces

Les échanges entre composants doivent être définis de manière suffisamment claire pour éviter les dépendances implicites.

Une interface peut être :

* une API ;
* un format de fichier ;
* une fonction ;
* une commande ;
* un formulaire ;
* une procédure humaine ;
* une convention de nommage ;
* un protocole ;
* un contrat documentaire.

Les détails sont définis dans `18_INTERFACES`.

## Composants optionnels

Un composant optionnel doit rester réellement optionnel.

Il ne doit pas :

* empêcher le fonctionnement principal du projet lorsqu’il est absent ;
* modifier silencieusement le résultat ;
* devenir une dépendance cachée ;
* contourner les règles de sécurité ;
* accéder à des données sans justification ;
* imposer un fournisseur ou une technologie.

### Exemples possibles

* intelligence artificielle ;
* plugin ;
* module d’analyse ;
* interface graphique ;
* service cloud ;
* export spécialisé ;
* outil de statistiques ;
* système de notification.

## Intelligence artificielle

Lorsqu’une intelligence artificielle est utilisée, préciser son rôle architectural.

### Statut

* **Présence :** [absente / optionnelle / nécessaire]
* **Emplacement :** [local / externe / hybride]
* **Responsabilité :** [analyse, suggestion, génération, autre]
* **Validation humaine :** [obligatoire / selon les cas]
* **Données transmises :** [catégories de données]
* **Alternative sans IA :** [oui / non / description]

Une IA ne doit pas recevoir une responsabilité décisionnelle importante sans validation humaine définie.

Les règles détaillées sont décrites dans `20_CHARTE_IA`.

## Sécurité par architecture

La sécurité ne doit pas être ajoutée uniquement à la fin du projet.

L’architecture doit anticiper notamment :

* la limitation des accès ;
* la séparation des responsabilités ;
* la validation des entrées ;
* la protection des secrets ;
* la sauvegarde ;
* la restauration ;
* la traçabilité ;
* la limitation des données collectées ;
* le traitement des erreurs ;
* la dépendance aux services externes.

Les règles détaillées sont décrites dans les documents consacrés à la sécurité et aux données.

## Résilience et continuité

Le projet doit préciser le comportement attendu lorsqu’un élément devient indisponible.

| Élément indisponible | Conséquence   | Mode dégradé | Solution prévue |
| -------------------- | ------------- | ------------ | --------------- |
| [Service]            | [Conséquence] | [Oui / Non]  | [Solution]      |
| [Stockage]           | [Conséquence] | [Oui / Non]  | [Solution]      |
| [Réseau]             | [Conséquence] | [Oui / Non]  | [Solution]      |

La complexité de la résilience doit rester proportionnée à la criticité réelle du projet.

## Organisation du dépôt ou des ressources

L’organisation concrète dépend du type de projet.

### Exemple pour un projet logiciel

```text
/docs          documentation fondatrice et technique
/src           code source principal
/tests         tests
/config        exemples et modèles de configuration
/scripts       outils de maintenance
/examples      exemples d’utilisation
/assets        ressources statiques
LICENSE        licence
README.md      présentation générale
```

### Exemple pour un projet documentaire

```text
/docs          documents principaux
/sources       sources de référence
/decisions     décisions structurantes
/templates     modèles réutilisables
/exports       livrables générés
/archive       éléments historiques
README.md      présentation générale
```

### Exemple pour un projet mixte

```text
/docs          documentation
/app           application
/site          site internet
/data          modèles ou données non sensibles
/tests         tests
/deployment    déploiement
/examples      exemples
/archive       historique non actif
README.md      présentation générale
```

Le projet doit définir sa propre organisation réelle dans `00_INDEX` ou dans le document prévu à cet effet.

## Séparation des responsabilités documentaires

Les documents fondateurs, techniques, opérationnels et utilisateurs doivent rester distinguables.

### Documentation fondatrice

Elle définit notamment :

* la constitution ;
* la vision ;
* le résultat attendu ;
* l’architecture ;
* le périmètre ;
* les décisions.

### Documentation technique

Elle décrit notamment :

* les modèles de données ;
* les interfaces ;
* les dépendances ;
* les tests ;
* la sécurité ;
* le déploiement.

### Documentation opérationnelle

Elle décrit notamment :

* l’installation ;
* l’administration ;
* la maintenance ;
* les sauvegardes ;
* les procédures ;
* les incidents.

### Documentation utilisateur

Elle explique notamment :

* l’utilisation ;
* les fonctions ;
* les limites ;
* les erreurs courantes ;
* les procédures accessibles à l’utilisateur.

Une même information ne doit pas être redéfinie de manière contradictoire dans plusieurs catégories.

## Règles d’évolution

Toute évolution architecturale importante doit :

* répondre à un besoin identifié ;
* respecter la constitution ;
* être comparée aux solutions plus simples ;
* identifier les composants concernés ;
* préciser les nouvelles dépendances ;
* évaluer les conséquences sur les données ;
* prévoir les migrations nécessaires ;
* mettre à jour les interfaces ;
* mettre à jour les tests ;
* être documentée dans une décision d’architecture.

Une fonctionnalité développée ne devient pas automatiquement une architecture validée.

## Invariants architecturaux

### A1 — Responsabilités identifiables

Chaque composant structurant possède une responsabilité principale clairement définie.

### A2 — Absence de dépendance circulaire injustifiée

Le graphe principal des dépendances doit rester compréhensible et aussi acyclique que raisonnablement possible.

### A3 — Dépendances visibles

Aucune dépendance essentielle ne doit rester cachée.

### A4 — Composants optionnels réellement optionnels

Le retrait d’un composant déclaré optionnel ne doit pas empêcher le fonctionnement principal attendu.

### A5 — Interfaces explicites

Les échanges importants entre composants doivent passer par une interface, un format ou une procédure documentée.

### A6 — Flux de données traçables

L’origine, le traitement, le stockage et la destination des données importantes doivent pouvoir être identifiés.

### A7 — Séparation du cœur et des intégrations

Le fonctionnement principal ne doit pas être inutilement lié à un fournisseur ou à un service externe particulier.

### A8 — Architecture proportionnée

La complexité de l’architecture doit rester justifiée par le besoin, les risques ou la taille réelle du projet.

### A9 — Documentation cohérente

Toute modification structurante de l’architecture doit être répercutée dans les documents concernés.

### A10 — Dégradation connue

La conséquence de la perte d’un composant critique doit être connue ou explicitement laissée à définir.

## Anti-patterns

### Composant universel

Un seul composant concentre l’interface, les règles métier, les données, les intégrations et la sécurité.

### Dépendance circulaire

Deux composants ne peuvent plus évoluer séparément parce qu’ils s’appellent mutuellement.

### Service externe omniprésent

Un fournisseur externe apparaît directement dans toutes les parties du projet au lieu d’être isolé derrière une interface.

### Composant optionnel obligatoire

Un module présenté comme facultatif est en réalité nécessaire au fonctionnement principal.

### Architecture spéculative

Le projet ajoute de nombreux composants pour des besoins futurs non validés.

### Données sans propriétaire

Plusieurs composants modifient une même donnée sans source d’autorité définie.

### Interface implicite

Deux composants communiquent par un comportement non documenté ou par des effets de bord.

### Documentation différente de la réalité

Le schéma décrit une architecture qui n’existe plus dans le projet réel.

Voir également `21_ANTI_PATTERNS`.

## Exemple

Un projet comporte :

* une interface utilisateur ;
* un service principal ;
* une base de données ;
* un service externe de notification.

L’interface transmet les demandes au service principal.

Le service principal applique les règles du projet et lit ou écrit dans la base de données.

Le service de notification est utilisé à travers une interface dédiée.

Si ce service externe est indisponible :

* le cœur du projet continue de fonctionner ;
* la notification est signalée comme non envoyée ;
* une nouvelle tentative peut être effectuée ;
* les données principales ne sont pas perdues.

L’architecture reste ainsi compréhensible, modulaire et résistante à la perte d’un service secondaire.

## Contre-exemple

L’interface utilisateur :

* accède directement à la base de données ;
* applique certaines règles métier ;
* appelle elle-même plusieurs fournisseurs externes ;
* stocke des secrets ;
* produit les exports ;
* décide du traitement des erreurs.

Cette organisation rend :

* les responsabilités difficiles à comprendre ;
* les tests plus complexes ;
* les changements dangereux ;
* les dépendances invisibles ;
* le remplacement d’un fournisseur difficile.

Le projet doit alors séparer progressivement les responsabilités.

## Cas limites

### Petit projet

Un petit projet ne nécessite pas forcément plusieurs couches ou services.

Une architecture simple avec quelques fichiers ou composants peut être suffisante.

La séparation des responsabilités doit rester conceptuelle, même lorsque plusieurs responsabilités sont regroupées dans un même fichier pour des raisons proportionnées.

### Prototype

Un prototype peut accepter une architecture provisoire.

Les limites doivent toutefois être indiquées clairement.

Un prototype ne doit pas devenir une version de production sans réévaluation architecturale.

### Projet sans code

Pour une étude, une documentation ou une méthode, les composants peuvent être :

* les sources ;
* les étapes d’analyse ;
* les responsabilités humaines ;
* les documents produits ;
* les validations ;
* les destinataires.

Les mêmes principes de séparation, de flux et d’autorité restent applicables.

### Projet dépendant d’un fournisseur unique

Lorsqu’aucune alternative réaliste n’existe :

* la dépendance doit être déclarée ;
* le risque doit être accepté explicitement ;
* les conséquences d’une interruption doivent être documentées ;
* les données récupérables doivent être identifiées.

### Architecture en transition

Lorsque l’architecture réelle et l’architecture cible diffèrent, il faut distinguer clairement :

* l’architecture actuelle ;
* l’architecture cible ;
* les étapes de migration ;
* les éléments encore provisoires.

## Critères d’acceptation

L’architecture est suffisamment définie lorsque :

* les principaux composants sont identifiés ;
* chaque composant possède une responsabilité principale ;
* le flux principal est compréhensible ;
* les dépendances importantes sont visibles ;
* les frontières du système sont décrites ;
* les composants externes sont identifiés ;
* les données principales et leurs flux sont connus ;
* les composants optionnels sont distingués du cœur ;
* les interfaces importantes sont référencées ;
* les risques de dépendance sont visibles ;
* l’organisation des ressources est cohérente ;
* les invariants architecturaux sont vérifiables ;
* un tiers peut comprendre l’organisation générale sans lire toute l’implémentation.

## Questions de contrôle

1. Quels sont les composants indispensables ?
2. Quelle est la responsabilité principale de chacun ?
3. Quel est le flux principal ?
4. Les dépendances suivent-elles un sens compréhensible ?
5. Existe-t-il une dépendance circulaire ?
6. Quels composants sont optionnels ?
7. Le cœur fonctionne-t-il sans eux ?
8. Quels services ou acteurs sont externes ?
9. Quelles données quittent le système ?
10. Où sont conservées les données principales ?
11. Quelle est leur source d’autorité ?
12. Que se passe-t-il lorsqu’un composant tombe en panne ?
13. L’architecture est-elle proportionnée au besoin ?
14. Une solution plus simple est-elle possible ?
15. Les interfaces importantes sont-elles documentées ?
16. L’architecture réelle correspond-elle encore à ce document ?
17. Une décision d’architecture doit-elle être créée ou mise à jour ?

## Références

* `00_INDEX`
* `01_CONSTITUTION`
* `03_RESULTAT_ATTENDU`
* `05_MODELES_DE_DONNEES`
* `07_EXTENSIONS_ET_PLUGINS`
* `09_EXPORTS`
* `11_SYNCHRONISATION`
* `12_SECURITE`
* `13_LICENSE_POLICY`
* `18_INTERFACES`
* `20_CHARTE_IA`
* `21_ANTI_PATTERNS`

<!-- Architecture globale universelle du projet : composants, responsabilités, flux, dépendances et frontières. -->
