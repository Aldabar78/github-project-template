# Structure du répertoire `docs/foundation_docs/`

> Statut : modèle universel à adapter · Source d’autorité : organisation du corpus documentaire Fondation

## Objectif

Ce document explique **comment les fichiers de `docs/foundation_docs/` sont regroupés et à quoi servent les différents ensembles**.

Il ne remplace pas les autres documents de repérage :

- `README.md` présente le corpus et explique comment l’utiliser ;
- `00_INDEX.md` indique les parcours de lecture et les principales sources d’autorité ;
- `METHODOLOGIE_FOUNDATION_DOCS.md` explique l’organisation logique du répertoire ;
- `STRUCTURE_FOUNDATION_DOCS.md` recense les fichiers réellement présents.

```text
README.md                         = comprendre le corpus
00_INDEX.md                       = trouver le bon parcours et la bonne autorité
METHODOLOGIE_FOUNDATION_DOCS.md      = comprendre le classement logique
STRUCTURE_FOUNDATION_DOCS.md     = vérifier ce qui existe réellement
```

## Principe général

Le répertoire est volontairement **à plat** : les fichiers sont réunis au même endroit afin de rester faciles à copier, comparer, rechercher et transmettre.

La structure repose donc principalement sur :

- une numérotation indicative ;
- des noms explicites ;
- des groupes fonctionnels ;
- des liens entre documents ;
- des sources d’autorité clairement identifiées.

La numérotation facilite le repérage, mais **elle ne signifie pas que tous les fichiers doivent être lus ou remplis dans cet ordre**.

## Niveaux d’utilisation

Tous les projets n’ont pas besoin de tous les documents.

| Niveau | Signification |
|---|---|
| Fondamental | utile à presque tous les projets |
| Recommandé | utile dès que le projet grandit, implique plusieurs personnes ou produit des livrables durables |
| Spécialisé | à utiliser seulement si le sujet existe réellement dans le projet |
| Annexe | apporte une aide pédagogique, philosophique ou méthodologique |

Un fichier non applicable peut rester présent comme modèle, à condition d’être clairement marqué :

> Non applicable à ce projet — motif : …

## Organisation logique

<!-- STRUCTURE_AUTO_DEBUT -->

### 1. Repérage et pilotage du corpus

Ces fichiers permettent de comprendre, parcourir et maintenir le répertoire lui-même.

- `README.md`
- `00_INDEX.md`
- `METHODOLOGIE_FOUNDATION_DOCS.md`
- `STRUCTURE_FOUNDATION_DOCS.md`
- `README_START_HERE.md`
- `INSTRUCTIONS_POUR_CLAUDE.md`

### 2. Fondation du projet

Ces documents définissent la raison d’être, le résultat visé, l’organisation générale et les éléments structurants du projet.

- `01_CONSTITUTION_0.md`
- `02_ROADMAP_CLAUDE_0.md`
- `03_RESULTAT_ATTENDU_0.md`
- `04_ARCHITECTURE_0.md`
- `05_MODELES_DE_DONNEES_0.md`
- `06_REGISTRE_0.md`

> `02_ROADMAP_CLAUDE_0.md` conserve son nom historique. Son contenu doit être utilisé comme méthode de travail assisté, et non comme roadmap stratégique du projet. La roadmap du projet se trouve dans `24_ROADMAP_0.md`.

### 3. Extensions, échanges et synchronisation

Ces fichiers encadrent les composants ajoutés, les échanges de données, les exports et les synchronisations.

- `07_EXTENSIONS_ET_PLUGINS_0.md`
- `09_EXPORTS_0.md`
- `10_EXPORT_IA_0.md`
- `11_SYNCHRONISATION_0.md`
- `18_INTERFACES_0.md`
- `32_CHARTE_CONFIANCE_PLUGINS_0.md`

Le numéro `08` est actuellement libre. Il ne doit pas être rempli artificiellement : un nouveau document ne sera créé que si un besoin distinct et durable apparaît.

### 4. Sécurité, conformité technique et qualité

Ces documents servent à protéger le projet, contrôler ses dépendances et vérifier ses résultats.

- `12_SECURITY_0.md`
- `13_LICENSE_POLICY_0.md`
- `GUIDE_LICENCES.md`
- `14_DEPENDANCES_0.md`
- `15_TESTS_0.md`
- `16_QUALITY_GATE_0.md`
- `17_CONVENTIONS_DE_CODAGE_0.md`
- `30_DETERMINISME_0.md`
- `31_CLI_SPEC_0.md`

Certains fichiers de ce groupe sont spécialisés :

- `17_CONVENTIONS_DE_CODAGE_0.md` n’est utile que si le projet contient du code, des scripts ou des configurations techniques ;
- `30_DETERMINISME_0.md` est surtout utile lorsque des résultats doivent être reproductibles ;
- `31_CLI_SPEC_0.md` ne s’applique que si le projet fournit une interface en ligne de commande.

### 5. Décisions, méthode et intelligence artificielle

Ces documents encadrent les arbitrages, les limites d’action et les usages assistés ou automatisés.

- `19_ARCHITECTURE_DECISIONS_0.md`
- `20_CHARTE_IA_0.md`
- `21_ANTI_PATTERNS.md`
- `22_DECISION_TREE.md`
- `23_CHECKLISTS_0.md`

Ils évitent notamment de confondre :

- une idée avec une décision ;
- une préférence avec une règle ;
- une proposition d’IA avec une validation humaine ;
- une case cochée avec une preuve réelle.

### 6. Trajectoire, priorités et mémoire du projet

Ces fichiers décrivent ce qui compte, le chemin prévu, les éléments différés et l’historique des changements.

- `24_ROADMAP_0.md`
- `25_PARKING_0.md`
- `26_GLOSSAIRE.md`
- `27_CHANGELOG_SPEC_0.md`
- `28_LOG_SPEC_0.md`
- `29_TIMELINE_SPEC_0.md`
- `40_PRIORITES_STRATEGIQUES_0.md`

Leurs rôles sont distincts :

| Document | Question principale |
|---|---|
| `40_PRIORITES_STRATEGIQUES_0.md` | Qu’est-ce qui doit l’emporter lors des arbitrages ? |
| `24_ROADMAP_0.md` | Par quelles grandes étapes avancer ? |
| `29_TIMELINE_SPEC_0.md` | Quels événements et dates structurent l’histoire du projet ? |
| `25_PARKING_0.md` | Que décide-t-on de différer sans l’oublier ? |
| `27_CHANGELOG_SPEC_0.md` | Quels changements ont réellement été apportés ? |
| `28_LOG_SPEC_0.md` | Quels événements opérationnels doivent être journalisés ? |
| `26_GLOSSAIRE.md` | Quel sens officiel donner aux termes du projet ? |

### 7. Gouvernance, droits, conformité humaine et continuité

Ces documents encadrent les responsabilités, les personnes concernées, les contenus sensibles et la fin de vie du projet.

- `33_RGPD_ET_MENTIONS_LEGALES_0.md`
- `35_GOUVERNANCE_0.md`
- `36_MODERATION_0.md`
- `37_CONTENUS_SENSIBLES_0.md`
- `38_DROITS_DES_PERSONNES_0.md`
- `39_PLAN_DE_CESSATION_0.md`

Ces fichiers sont universels mais leur profondeur dépend du projet :

- un projet individuel peut utiliser une gouvernance très légère ;
- un projet sans contribution publique peut déclarer certaines sections de modération non applicables ;
- un projet sans données personnelles doit tout de même vérifier qu’il n’en collecte pas indirectement ;
- tout projet durable devrait prévoir au minimum sa cessation, son transfert ou son archivage.

### 8. Compréhension, transmission et philosophie

Ces fichiers aident à expliquer le projet, transmettre ses principes et choisir un langage compréhensible.

- `34_CONCEPTS_ET_METAPHORES.md`
- `99_PHILOSOPHIE_DE_LA_CONNAISSANCE.md`

Ils complètent les documents d’autorité, mais ne doivent pas remplacer une règle précise, une décision formelle ou une obligation juridique.

<!-- STRUCTURE_AUTO_FIN -->

## Relations entre les principaux documents

Le schéma suivant montre le flux et les dépendances clés entre les documents :

```mermaid
flowchart TD
    A["Constitution"]
    B["Résultat attendu"]
    C["Priorités stratégiques"]
    D["Architecture"]
    E["Décisions"]
    F["Roadmap"]
    G["Timeline/Parking"]
    H["Réalisation"]
    I["Tests/Quality"]
    J["Livraison"]
    K["Changelog"]
    L["Exploitation"]
    M["Gouvernance"]
    N["Cessation"]
    
    A --> B
    B --> C
    B --> D
    D --> E
    D --> F
    C --> F
    F --> G
    F --> H
    H --> I
    H --> J
    I --> K
    J --> K
    K --> L
    L --> M
    M --> N
    
    style A fill:#fff3e0
    style H fill:#e3f2fd
    style N fill:#fce4ec
```

Le diagramme ASCII ci-dessous offre une alternative textuelle :

```text
Constitution
   ↓
Résultat attendu ──→ Priorités stratégiques
   ↓                       ↓
Architecture ───────→ Décisions structurantes
   ↓                       ↓
Roadmap ────────────→ Timeline / Parking
   ↓
Réalisation ────────→ Tests / Quality Gate / Check-lists
   ↓
Livraison ──────────→ Changelog / Logs / Registres
   ↓
Exploitation ───────→ Gouvernance / Droits / Sécurité
   ↓
Cessation ou transfert
```

Ce schéma est indicatif. Un projet peut être itératif, expérimental, continu ou non technique.

## Règle de rangement

Un nouveau fichier ne doit être ajouté que s’il répond à au moins une des conditions suivantes :

- il devient source d’autorité sur un sujet précis ;
- il évite une duplication dangereuse ;
- il clarifie une zone de décision récurrente ;
- il sépare deux responsabilités qui étaient mélangées ;
- il fournit un modèle spécialisé réellement réutilisable ;
- il rend le projet plus compréhensible, vérifiable ou maintenable.

Un fichier ne doit pas être créé uniquement :

- pour combler un numéro libre ;
- parce qu’un autre projet possède un fichier similaire ;
- pour recopier une règle déjà présente ailleurs ;
- pour conserver des notes temporaires qui devraient aller dans le parking ou le suivi de projet.

## Règle de non-duplication

Quand un sujet existe déjà dans un document d’autorité, un nouveau fichier doit :

- renvoyer vers le document d’autorité ;
- traiter une sous-partie réellement distincte ;
- ou remplacer officiellement l’ancien emplacement.

En cas de doublon :

1. identifier le document le plus complet et le plus actuel ;
2. choisir une source d’autorité ;
3. intégrer les éléments utiles ;
4. conserver une trace du remplacement si nécessaire ;
5. retirer ou archiver l’ancienne version sans laisser deux règles concurrentes.

## Règle des noms

Les noms de fichiers doivent être :

- explicites ;
- stables ;
- écrits en majuscules avec des mots séparés par `_` lorsqu’ils suivent la série numérotée ;
- dépourvus de suffixes tels que `(1)`, `_copie`, `_nouveau` ou `_final_final` ;
- renommés seulement après vérification des liens et références.

Un nom historique imparfait peut être conservé temporairement pour éviter une rupture, à condition que le contenu et le rôle réel soient clairement expliqués.

## Règle des sous-répertoires

Le corpus reste à plat tant que cela facilite la consultation.

Un sous-répertoire ne devient pertinent que si :

- le nombre de fichiers rend la navigation réellement difficile ;
- un groupe possède un cycle de vie autonome ;
- les droits d’accès diffèrent ;
- les fichiers sont générés automatiquement ;
- une séparation juridique, publique ou confidentielle est nécessaire.

Toute création de sous-répertoire doit être documentée dans :

- `METHODOLOGIE_FOUNDATION_DOCS.md` ;
- `STRUCTURE_FOUNDATION_DOCS.md` ;
- `README.md` ;
- puis `00_INDEX.md` lors de sa mise à jour.

## Maintenance coordonnée

Quand un fichier est ajouté, renommé, déplacé ou supprimé, vérifier ensemble :

- `README.md` ;
- `METHODOLOGIE_FOUNDATION_DOCS.md` ;
- `STRUCTURE_FOUNDATION_DOCS.md` ;
- `00_INDEX.md` ;
- les liens internes concernés ;
- les inventaires automatiques du projet ;
- le changelog si la modification est significative.

L’index peut être mis à jour en dernier lors d’une refonte globale, mais il ne doit pas rester durablement incohérent avec le corpus réel.

## Critères de validation de la structure

La structure est considérée comme cohérente lorsque :

- chaque fichier possède un rôle identifiable ;
- aucun ancien nom absent n’est encore présenté comme actif ;
- les documents spécialisés sont clairement signalés ;
- les sujets proches sont distingués ;
- les fichiers présents correspondent à l’inventaire ;
- les liens de navigation sont valides ;
- les sources d’autorité ne se contredisent pas ;
- une personne découvrant le projet sait où chercher une information.

## À retenir

> La structure ne sert pas à multiplier les documents. Elle sert à donner une place claire à chaque responsabilité, à chaque décision et à chaque preuve.
