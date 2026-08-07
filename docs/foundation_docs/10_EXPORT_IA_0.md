# 10_EXPORT_IA

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** règles de préparation d’un export destiné à une intelligence artificielle

## Objectif

Définir le contenu, les limites et les règles d’un export destiné à être utilisé par une intelligence artificielle.

Cet export doit permettre à une IA :

* de comprendre le projet ;
* d’identifier les documents d’autorité ;
* de distinguer les faits, propositions et décisions ;
* de travailler dans un périmètre connu ;
* de produire une réponse traçable ;
* de ne pas recevoir inutilement des données sensibles.

Les règles générales applicables aux exports sont définies dans `09_EXPORTS_0.md`.

Les règles relatives au comportement d’une IA dans le projet sont définies dans `20_CHARTE_IA_0.md`.

## Applicabilité

Ce document est applicable lorsqu’un projet prévoit de transmettre des informations à :

* une IA locale ;
* une IA distante ;
* un assistant conversationnel ;
* un agent ;
* un système de recherche sémantique ;
* un outil de génération ;
* un outil d’analyse automatisée ;
* plusieurs IA travaillant sur le même projet.

Un projet ne prévoyant aucun usage d’intelligence artificielle peut marquer ce document :

```text
Statut : non applicable
```

## Principe général

Une IA doit recevoir uniquement les informations nécessaires à la tâche confiée.

L’export doit être :

* compréhensible ;
* structuré ;
* limité au périmètre utile ;
* traçable ;
* lisible par un humain ;
* compatible avec la confidentialité du projet ;
* indépendant d’un fournisseur particulier autant que possible.

L’IA ne doit pas devenir la source d’autorité du projet.

Ses réponses restent :

* des analyses ;
* des propositions ;
* des brouillons ;
* des transformations ;
* ou des résultats techniques à vérifier,

sauf validation humaine explicite.

## Nature de l’IA

L’export doit préciser le contexte d’utilisation.

| Élément                                | Valeur                                     |
| -------------------------------------- | ------------------------------------------ |
| Type d’IA                              | locale / distante / hybride                |
| Fournisseur ou outil                   | [nom]                                      |
| Modèle                                 | [nom ou version si connue]                 |
| Finalité                               | [analyse, rédaction, développement, autre] |
| Validation humaine                     | obligatoire / selon le cas                 |
| Données transmises hors du système     | oui / non                                  |
| Conservation connue par le fournisseur | [information]                              |

Lorsque ces informations ne sont pas connues, l’incertitude doit être signalée.

## Contenu minimal recommandé

Un export destiné à une IA peut contenir les éléments suivants.

### 1. Mode d’emploi

Un fichier d’entrée, par exemple :

```text
README_IA.md
```

Il doit préciser :

* le nom du projet ;
* son objectif ;
* le rôle attendu de l’IA ;
* la tâche confiée ;
* le périmètre autorisé ;
* les documents d’autorité ;
* l’ordre de lecture ;
* les statuts utilisés ;
* les points ouverts ;
* les interdictions ;
* le format de réponse attendu.

### 2. Présentation du projet

Inclure uniquement les documents utiles parmi :

* `README.md` ;
* la vision ;
* la constitution ;
* le résultat attendu ;
* l’architecture ;
* le périmètre ;
* le glossaire ;
* l’organisation du projet.

### 3. Documents d’autorité

Inclure les documents qui doivent guider le travail.

Exemples :

* décisions validées ;
* spécifications ;
* modèles de données ;
* interfaces ;
* règles de sécurité ;
* politique de licence ;
* critères d’acceptation ;
* roadmap applicable.

### 4. Contexte de travail

Inclure, selon la tâche :

* fichiers concernés ;
* extraits pertinents ;
* erreurs observées ;
* tests ;
* journaux ;
* exemples ;
* contraintes ;
* historique utile ;
* état actuel ;
* résultat attendu.

### 5. Sources nécessaires

Les sources originales peuvent être incluses lorsqu’elles sont nécessaires.

Elles doivent rester clairement distinguées :

* des résumés ;
* des conversions ;
* des notes ;
* des interprétations ;
* des réponses antérieures d’IA.

## Structure recommandée

```text
export_ia/
├── README_IA.md
├── CONTEXTE.md
├── AUTORITE.md
├── TACHE.md
├── docs/
├── sources/
├── examples/
└── metadata/
```

Cette structure est indicative.

Un petit export peut ne contenir qu’un seul fichier correctement structuré.

## `README_IA.md`

Le fichier d’entrée doit pouvoir être lu en premier.

### Contenu recommandé

```markdown
# Instructions pour l’IA

## Projet

[Nom et description]

## Objectif de la tâche

[Résultat attendu]

## Périmètre autorisé

[Ce qui peut être analysé ou modifié]

## Hors périmètre

[Ce qui ne doit pas être modifié]

## Documents d’autorité

[Liste ordonnée]

## Statuts

[Signification des statuts]

## Contraintes

[Contraintes techniques, juridiques, éditoriales ou de sécurité]

## Résultat attendu

[Format précis de la réponse]

## Points ouverts

[Questions ou incertitudes connues]
```

## Ordre de lecture

L’ordre de lecture doit être explicite lorsque plusieurs documents sont inclus.

### Exemple

```text
1. README_IA.md
2. 01_CONSTITUTION_0.md
3. 03_RESULTAT_ATTENDU_0.md
4. 04_ARCHITECTURE_0.md
5. document concerné par la tâche
6. tests et erreurs
```

L’ordre doit être adapté à la mission.

## Périmètre de tâche

L’export doit dire précisément ce que l’IA peut faire.

### Exemple

```text
Analyser et corriger `05_MODELES_DE_DONNEES_0.md`.

Ne pas modifier :
- la constitution ;
- la structure du dépôt ;
- la licence ;
- les décisions déjà validées.
```

Une consigne générale comme « améliore le projet » est insuffisante pour une tâche importante.

## Hiérarchie d’autorité

L’export doit rappeler l’ordre d’autorité applicable.

### Exemple

1. constitution ;
2. décisions humaines validées ;
3. résultat attendu ;
4. architecture ;
5. spécifications ;
6. roadmap ;
7. propositions d’IA.

L’IA doit signaler une contradiction plutôt que choisir silencieusement une source inférieure.

## Statut des informations

Les informations doivent être classées lorsque leur statut n’est pas évident.

| Statut      | Signification                         |
| ----------- | ------------------------------------- |
| Fait        | information constatée ou sourcée      |
| Hypothèse   | information non confirmée             |
| Proposition | option à examiner                     |
| Décision    | choix humain validé                   |
| Réalisé     | élément effectivement présent         |
| À vérifier  | information incertaine                |
| Obsolète    | information conservée pour historique |

Une réponse antérieure d’IA ne doit pas être présentée comme une décision validée.

## Sélection du contenu

Le principe est :

> transmettre assez pour accomplir la tâche, mais pas davantage.

### Inclure

* les documents directement concernés ;
* les contraintes ;
* les décisions applicables ;
* les exemples utiles ;
* les erreurs pertinentes ;
* les critères d’acceptation ;
* les dépendances nécessaires à la compréhension.

### Exclure

* les secrets ;
* les mots de passe ;
* les clés d’API ;
* les jetons ;
* les données personnelles inutiles ;
* les dossiers sans rapport ;
* les archives non pertinentes ;
* les journaux excessifs ;
* les fichiers temporaires ;
* les brouillons sans utilité ;
* les anciennes versions pouvant créer une confusion.

## Données personnelles et sensibles

Avant l’export, vérifier :

* la présence de données personnelles ;
* la présence de données de mineurs ;
* la présence de données de santé ;
* la présence de données financières ;
* la présence de secrets commerciaux ;
* la présence de contrats ;
* la présence d’identifiants ;
* la présence de données confidentielles.

### Mesures possibles

* supprimer ;
* masquer ;
* pseudonymiser ;
* anonymiser ;
* remplacer par des exemples ;
* limiter l’extrait ;
* utiliser une IA locale ;
* obtenir une validation explicite ;
* interdire la transmission.

Une IA distante ne doit pas recevoir une donnée sensible simplement parce qu’elle est utile au prompt.

## Fournisseur externe

Lorsque l’IA est distante, l’export doit préciser autant que possible :

* le fournisseur ;
* le service utilisé ;
* la région de traitement connue ;
* la durée de conservation connue ;
* l’utilisation éventuelle pour l’entraînement ;
* les paramètres de confidentialité disponibles ;
* les conditions contractuelles applicables.

Lorsque ces informations ne peuvent pas être garanties, le risque doit être signalé.

## IA locale

Une IA locale réduit certains risques de transmission, mais ne supprime pas :

* les risques d’accès aux fichiers ;
* les erreurs de configuration ;
* les journaux locaux ;
* les extensions tierces ;
* les dépendances ;
* les résultats erronés ;
* les problèmes de sécurité du poste.

La classification « locale » ne signifie pas automatiquement « sûre ».

## Formats

Les formats privilégiés doivent être simples et lisibles.

### Recommandés

* Markdown ;
* texte brut ;
* JSON structuré ;
* CSV pour les tableaux simples ;
* images nécessaires ;
* documents originaux lorsque leur rendu compte.

### À surveiller

* archives très volumineuses ;
* formats binaires non documentés ;
* documents contenant des macros ;
* fichiers protégés ;
* tableaux complexes ;
* PDF scannés ;
* contenus nécessitant un contexte visuel.

## Documents originaux et transformations

Lorsqu’une source est convertie ou résumée, l’export doit préciser :

* le fichier original ;
* la transformation ;
* l’outil utilisé ;
* les limites ;
* le caractère complet ou partiel.

### Exemple

```text
source : contrat.pdf
représentation : contrat.md
transformation : extraction de texte
limite : tableaux et signatures non garantis
```

La représentation ne doit pas être présentée comme équivalente à l’original lorsque ce n’est pas garanti.

## Images, tableaux et éléments visuels

Une extraction textuelle peut être insuffisante pour :

* un schéma ;
* une carte ;
* une maquette ;
* une capture d’écran ;
* un tableau complexe ;
* une signature ;
* une annotation ;
* un document mis en page.

Dans ce cas, l’élément visuel doit être joint ou décrit comme non interprété.

## Taille du contexte

Un export trop volumineux peut réduire la qualité de l’analyse.

Il peut être nécessaire de :

* fractionner la tâche ;
* fournir un index ;
* produire plusieurs paquets ;
* extraire les sections pertinentes ;
* distinguer le contexte obligatoire du contexte complémentaire ;
* demander à l’IA de traiter les documents dans un ordre défini.

Il ne faut pas supprimer une contrainte importante uniquement pour réduire la taille.

## Fractionnement

Pour une tâche complexe, le projet peut produire plusieurs paquets.

### Exemple

```text
01_contexte_fondateur/
02_architecture/
03_code_concerne/
04_tests_et_erreurs/
```

Chaque paquet doit conserver :

* un identifiant de projet ;
* une version ;
* un lien logique avec les autres paquets ;
* le rôle de son contenu.

## Version et fraîcheur

L’export doit permettre d’identifier l’état du projet utilisé.

Informations possibles :

* version du projet ;
* branche ;
* identifiant de commit ;
* version documentaire ;
* date de constitution du paquet ;
* liste des fichiers ;
* empreintes.

La date peut être utile pour la traçabilité, même lorsqu’un export strictement reproductible l’exclut de son contenu canonique.

## Manifeste

Un export complexe peut contenir un manifeste.

### Exemple

| Fichier              | Rôle         | Autorité   | Sensibilité | Statut |
| -------------------- | ------------ | ---------- | ----------- | ------ |
| `01_CONSTITUTION_0.md` | principes    | supérieure | interne     | validé |
| `04_ARCHITECTURE_0.md` | architecture | technique  | interne     | rempli |
| `erreurs.txt`        | anomalies    | contexte   | sensible    | actuel |

Le manifeste aide l’IA et l’humain à comprendre le paquet.

## Mode d’emploi pour la réponse

L’export doit indiquer la forme attendue du résultat.

### Exemples

* correction complète d’un fichier Markdown ;
* liste des incohérences ;
* proposition d’architecture ;
* patch ;
* tableau de comparaison ;
* rapport d’analyse ;
* décision à valider ;
* réponse sans modification ;
* contenu directement copiable.

### Précisions utiles

* langue ;
* ton ;
* longueur ;
* format ;
* présence ou non d’explications ;
* niveau de détail ;
* fichiers à produire ;
* interdiction d’inventer ;
* manière de signaler les incertitudes.

## Citations et traçabilité

Pour une analyse documentaire, l’IA doit pouvoir indiquer :

* le fichier source ;
* la section ;
* la ligne ou page lorsque disponible ;
* la relation entre la conclusion et la source.

Une conclusion importante sans source identifiable doit être présentée comme une inférence ou une proposition.

## Résultats produits par l’IA

Le projet doit définir où placer les réponses de l’IA.

### Catégories possibles

* brouillon ;
* proposition ;
* analyse ;
* code proposé ;
* rapport ;
* décision à valider ;
* contenu généré ;
* résultat expérimental.

Une sortie d’IA ne doit pas écraser silencieusement un document d’autorité.

## Validation humaine

La validation humaine est obligatoire lorsque le résultat concerne notamment :

* une décision structurante ;
* une publication officielle ;
* un contrat ;
* une obligation légale ;
* des données personnelles ;
* une suppression ;
* une migration ;
* la sécurité ;
* la licence ;
* un engagement financier ;
* une modification irréversible.

## Mémoire et indexation

Un projet peut utiliser :

* une base vectorielle ;
* des embeddings ;
* un index sémantique ;
* une mémoire conversationnelle ;
* un moteur de recherche.

Ces outils doivent être considérés comme des mécanismes d’accès ou de recherche.

Ils ne deviennent pas automatiquement une source d’autorité.

### À documenter

* données indexées ;
* emplacement ;
* fournisseur ;
* modèle d’embedding ;
* possibilité de suppression ;
* durée de conservation ;
* risque de fuite ;
* procédure de reconstruction.

## Plusieurs IA

Lorsque plusieurs IA participent, préciser :

* leur rôle ;
* les informations reçues ;
* l’ordre d’intervention ;
* les responsabilités ;
* la manière de comparer les réponses ;
* l’autorité humaine finale.

### Exemple

```text
IA 1 : produit une proposition.
IA 2 : critique la proposition.
Humain : décide.
```

Deux réponses identiques ne constituent pas à elles seules une validation.

## Gestion des erreurs

L’export doit prévoir le cas où l’IA :

* ne lit pas tous les fichiers ;
* invente une information ;
* ignore une contrainte ;
* mélange plusieurs versions ;
* interprète mal un tableau ;
* produit une réponse incomplète ;
* utilise un document inférieur contre une source d’autorité ;
* refuse une tâche ;
* atteint une limite de contexte.

Le résultat doit alors être vérifié, corrigé ou rejeté.

## Invariants

### IA1 — Finalité définie

Tout export IA correspond à une tâche ou un usage identifiable.

### IA2 — Périmètre explicite

L’IA sait ce qu’elle peut traiter et ce qui reste hors périmètre.

### IA3 — Autorité identifiable

Les documents d’autorité sont signalés.

### IA4 — Statuts distincts

Les faits, hypothèses, propositions et décisions ne sont pas confondus.

### IA5 — Minimisation

Seules les informations nécessaires sont transmises.

### IA6 — Secrets exclus

Aucun secret ne doit être transmis dans un export ordinaire.

### IA7 — Données sensibles maîtrisées

Les données sensibles sont exclues, protégées ou transmises selon une décision explicite.

### IA8 — Fournisseur visible

L’usage d’un service distant ne doit pas être caché.

### IA9 — Réponse non souveraine

Une sortie d’IA ne devient pas automatiquement une décision ou une source d’autorité.

### IA10 — Validation humaine préservée

Les décisions importantes restent sous responsabilité humaine.

### IA11 — Transformations déclarées

Les conversions, résumés ou extractions sont identifiables.

### IA12 — Lisibilité humaine

Le paquet doit rester compréhensible par une personne, dans la mesure raisonnable.

### IA13 — Traçabilité

Les conclusions importantes doivent pouvoir être reliées aux sources fournies.

### IA14 — État du projet identifiable

La version ou l’état documentaire utilisé doit être connu.

## Exemple

Un projet demande à une IA de corriger son architecture.

L’export contient :

```text
README_IA.md
01_CONSTITUTION_0.md
03_RESULTAT_ATTENDU_0.md
04_ARCHITECTURE_0.md
19_ARCHITECTURE_DECISIONS_0.md
ERREURS_ET_LIMITES.md
```

`README_IA.md` précise :

* que seule l’architecture peut être corrigée ;
* que la constitution ne peut pas être modifiée ;
* que les décisions validées font autorité ;
* que toute nouvelle proposition doit être marquée « à valider » ;
* que la réponse doit être fournie sous la forme d’un fichier Markdown complet.

L’IA peut ainsi produire un résultat utile sans inventer librement le projet.

## Contre-exemple

Le projet envoie à une IA distante :

* tout le dépôt ;
* les fichiers `.env` ;
* les clés d’API ;
* les données clients ;
* des contrats ;
* plusieurs versions contradictoires ;
* aucun mode d’emploi.

La consigne est :

```text
Améliore tout.
```

Ce paquet viole notamment :

* IA1 ;
* IA2 ;
* IA3 ;
* IA5 ;
* IA6 ;
* IA7 ;
* IA8.

## Cas limites

### Projet public

Même un projet public peut contenir :

* des secrets accidentels ;
* des données personnelles ;
* des branches privées ;
* des journaux ;
* des métadonnées inutiles.

Une vérification reste nécessaire.

### Petite tâche

Pour corriger un paragraphe, un paquet complet est inutile.

Le texte concerné et les contraintes suffisantes doivent être privilégiés.

### Tâche très large

Une tâche trop large doit être divisée en étapes ou domaines cohérents.

### IA sans accès aux fichiers

Le contenu peut être regroupé dans un document unique, avec des séparateurs et des noms de fichiers explicites.

### IA avec mémoire

La mémoire ne doit pas être considérée comme exacte ou à jour sans vérification.

### Données déjà envoyées

Une suppression locale ne garantit pas la suppression chez un fournisseur externe.

Le projet doit tenir compte des conditions du service utilisé.

### Résultats contradictoires

Lorsque plusieurs IA produisent des réponses incompatibles, la divergence doit être analysée.

Elle ne doit pas être tranchée uniquement par majorité.

## Critères d’acceptation

L’export IA est suffisamment défini lorsque :

* sa finalité est connue ;
* le type d’IA est identifié ;
* le périmètre est explicite ;
* les documents d’autorité sont listés ;
* l’ordre de lecture est défini si nécessaire ;
* les statuts sont expliqués ;
* les données incluses et exclues sont connues ;
* les données sensibles ont été vérifiées ;
* le fournisseur externe est visible ;
* les transformations sont déclarées ;
* le format de réponse attendu est précisé ;
* la validation humaine nécessaire est connue ;
* l’état du projet utilisé est identifiable ;
* le résultat peut être relié aux sources ;
* les invariants sont vérifiables.

## Questions de contrôle

1. Quelle tâche exacte est confiée à l’IA ?
2. L’IA est-elle locale ou distante ?
3. Quel fournisseur est utilisé ?
4. Quelles données lui sont transmises ?
5. Ces données sont-elles toutes nécessaires ?
6. Le paquet contient-il un secret ?
7. Contient-il des données personnelles ou sensibles ?
8. Les documents d’autorité sont-ils identifiés ?
9. Les anciennes versions contradictoires sont-elles exclues ?
10. Le périmètre autorisé est-il explicite ?
11. Le hors-périmètre est-il explicite ?
12. Les statuts sont-ils compréhensibles ?
13. Les transformations sont-elles déclarées ?
14. L’ordre de lecture est-il utile ?
15. Le format de réponse attendu est-il précisé ?
16. Une validation humaine est-elle obligatoire ?
17. Où la réponse sera-t-elle conservée ?
18. Sera-t-elle marquée comme proposition ?
19. La version du projet est-elle identifiable ?
20. Un humain peut-il comprendre le paquet sans l’IA ?

## Références

* `01_CONSTITUTION_0.md`
* `03_RESULTAT_ATTENDU_0.md`
* `06_REGISTRE_0.md`
* `09_EXPORTS_0.md`
* `12_SECURITY_0.md`
* `18_INTERFACES_0.md`
* `20_CHARTE_IA_0.md`
* `21_ANTI_PATTERNS.md`
* `25_PARKING_0.md`
* `32_CHARTE_DONNEES_0.md`

<!-- Règles universelles de préparation, sécurisation et utilisation d’un export destiné à une intelligence artificielle. -->
