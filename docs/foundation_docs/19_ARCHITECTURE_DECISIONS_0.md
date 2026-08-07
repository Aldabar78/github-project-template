# 19_ARCHITECTURE_DECISIONS

> Statut : modèle universel à adapter · Source d’autorité : **registre des décisions structurantes**

## Objectif

Conserver une trace claire, durable et vérifiable des décisions qui structurent le projet.

Une décision structurante est un choix qui influence durablement au moins un des éléments suivants :

- l’organisation du projet ;
- son architecture ;
- ses règles de fonctionnement ;
- ses données ;
- ses interfaces ;
- ses outils ou technologies ;
- sa sécurité ;
- son financement ;
- sa gouvernance ;
- sa conformité ;
- sa maintenance ;
- sa capacité à évoluer ou à être transmis.

Ce registre permet de comprendre non seulement **ce qui a été décidé**, mais aussi **pourquoi**, **par qui**, **sur quelles bases**, et **avec quelles conséquences**.

## Principe

Une décision importante ne doit pas rester uniquement dans une conversation, un courriel, une réunion ou la mémoire d’une personne.

Elle doit être consignée lorsqu’elle :

- engage durablement le projet ;
- ferme ou ouvre des possibilités importantes ;
- modifie une responsabilité ;
- crée une dépendance ;
- entraîne un coût significatif ;
- touche des personnes, des droits ou des données ;
- remplace une décision antérieure ;
- nécessite une dérogation à une règle existante ;
- risque d’être remise en question plus tard.

Le registre ne sert pas à justifier rétroactivement tous les choix. Il sert à rendre les arbitrages compréhensibles et révisables.

## Portée

Ce document convient notamment à :

- un projet logiciel ou numérique ;
- un projet documentaire ;
- une association ou une organisation ;
- un service ou une activité commerciale ;
- un événement ;
- un produit matériel ;
- un projet culturel, pédagogique ou social ;
- un projet public ou institutionnel ;
- un projet personnel ou collectif.

Le mot **architecture** est utilisé ici au sens large : il désigne la manière dont les éléments du projet sont organisés, reliés et gouvernés.

## Relation avec les autres documents

Ce registre complète, sans les remplacer :

- `01_CONSTITUTION_0.md` — principes fondamentaux et invariants ;
- `04_ARCHITECTURE_0.md` — architecture actuelle du projet ;
- `06_REGISTRE_0.md` — organisation générale des informations et preuves ;
- `18_INTERFACES_0.md` — contrats et échanges entre composants ou acteurs ;
- `25_PARKING_0.md` — questions, pistes et arbitrages encore ouverts ;
- `27_MIGRATIONS.md` — passage d’un état à un autre ;
- `CHANGELOG.md` — changements effectivement réalisés.

La distinction est la suivante :

```text
Architecture actuelle       = ce qui existe et comment cela fonctionne
Décision d’architecture      = pourquoi un choix structurant a été retenu
Parking                      = ce qui n’est pas encore tranché
Migration                    = comment passer d’un état à un autre
Changelog                    = ce qui a effectivement changé
```


## Cycle de décision d'architecture — Représentation visuelle

```mermaid
flowchart LR
    A["Situation<br/>(problème)"]
    B["Options<br/>(alternatives)"]
    C["Analyse<br/>(impacts)"]
    D["Décision<br/>(choix)"]
    E["Conséquences<br/>(réalisés)"]
    F{{"Toujours<br/>pertinente ?"}}
    
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F -->|Non| G["Réviser"]
    F -->|Oui| H["Enregistrer"]
    G --> B
    H --> I["ADR"]
    
    style D fill:#c8e6c9
    style I fill:#fff9c4
```


## Quand créer une décision formelle

Créer une fiche de décision lorsque le choix répond à au moins un des critères suivants :

- difficile ou coûteux à inverser ;
- impacte plusieurs parties du projet ;
- impose une contrainte durable ;
- modifie une règle fondamentale ;
- affecte la sécurité, la vie privée ou la conformité ;
- engage des ressources importantes ;
- introduit ou retire une dépendance majeure ;
- change le modèle de données ou une interface publique ;
- modifie les rôles, pouvoirs ou responsabilités ;
- a fait l’objet d’un désaccord significatif ;
- nécessite d’expliquer plus tard pourquoi une autre option n’a pas été retenue.

Une décision locale, triviale et facilement réversible peut rester dans une tâche, une note de travail ou un journal de changement.

## Identifiant des décisions

Chaque décision reçoit un identifiant stable.

Format recommandé :

```text
ADR-0001
ADR-0002
ADR-0003
```

`ADR` signifie traditionnellement *Architecture Decision Record*. Le projet peut conserver ce sigle ou choisir un autre préfixe, par exemple :

```text
DEC-0001
GOUV-0001
TECH-0001
ORG-0001
```

Une fois attribué, l’identifiant ne doit pas être réutilisé, même si la décision est abandonnée ou remplacée.

## Statuts possibles

| Statut | Signification |
|---|---|
| Brouillon | Fiche en cours de préparation, pas encore soumise |
| Proposé | Décision soumise à examen |
| En consultation | Avis ou informations complémentaires attendus |
| Accepté | Décision validée et applicable |
| Accepté avec réserves | Décision applicable sous conditions explicites |
| Refusé | Proposition examinée mais non retenue |
| Différé | Décision volontairement reportée |
| Expérimental | Choix autorisé pour une période ou un périmètre limité |
| Remplacé | Décision remplacée par une décision plus récente |
| Abrogé | Décision supprimée sans remplacement direct |
| Obsolète | Décision devenue sans objet en raison de l’évolution du projet |

Le projet doit choisir les statuts qu’il utilise réellement et éviter les synonymes inutiles.

## Règles de gestion

### Une décision acceptée n’est pas réécrite silencieusement

Lorsqu’une décision évolue :

- conserver la fiche originale ;
- indiquer son nouveau statut ;
- créer une nouvelle décision si le changement est significatif ;
- ajouter un lien dans les deux sens entre l’ancienne et la nouvelle décision.

L’historique doit rester compréhensible.

### Une proposition n’est pas une décision

Une idée ou une option en discussion reste dans le parking ou porte le statut `Proposé`.

Elle ne doit pas être présentée ailleurs comme acquise tant que l’autorité compétente ne l’a pas validée.

### Une décision doit être attribuable

La fiche indique au minimum :

- qui propose ;
- qui consulte ;
- qui décide ;
- qui applique ;
- qui vérifie, lorsque cela est pertinent.

Une décision assistée par une IA, un consultant ou un outil reste une décision humaine ou organisationnelle. L’outil peut proposer ou analyser, mais l’autorité de validation doit être identifiable.

### Une décision doit distinguer faits, hypothèses et préférences

Le contexte précise ce qui relève :

- d’un fait vérifié ;
- d’une obligation ;
- d’une contrainte ;
- d’une hypothèse ;
- d’une estimation ;
- d’une préférence ;
- d’un risque accepté.

Cette distinction facilite la révision future.

### Une décision doit être applicable

Une décision acceptée précise, lorsque nécessaire :

- sa date d’entrée en vigueur ;
- son périmètre ;
- les actions nécessaires ;
- les responsables ;
- les documents à mettre à jour ;
- les contrôles à effectuer ;
- les conditions de réexamen.

## Structure minimale d’une fiche

```markdown
## ADR-XXXX — Titre clair de la décision

- Date : AAAA-MM-JJ
- Statut : proposé | accepté | refusé | remplacé | autre
- Porteur : [personne, rôle ou équipe]
- Décideur : [personne, rôle ou instance]
- Périmètre : [parties du projet concernées]

### Contexte

[Situation, besoin, contrainte ou problème à résoudre.]

### Question à trancher

[Question précise à laquelle la décision répond.]

### Options examinées

1. [Option A]
2. [Option B]
3. [Option C]

### Décision

[Choix retenu, formulé sans ambiguïté.]

### Raisons

[Arguments principaux ayant conduit au choix.]

### Conséquences positives

- [...] 

### Contraintes et conséquences négatives

- [...] 

### Risques acceptés

- [...] 

### Mesures d’accompagnement

- [...] 

### Mise en œuvre

- Responsable : [...]
- Échéance : [...]
- Documents ou éléments à modifier : [...]

### Vérification

[Preuves, tests, critères ou observations permettant de confirmer l’application.]

### Réexamen

- Date ou événement déclencheur : [...]
- Conditions pouvant justifier une révision : [...]

### Liens

- Décisions liées : [...]
- Documents liés : [...]
- Sources ou preuves : [...]
```

## Structure complète recommandée

### 1. Titre

Le titre doit exprimer le choix, pas seulement le sujet.

Préférer :

> ADR-0012 — Utiliser un hébergement situé dans l’Union européenne

Plutôt que :

> ADR-0012 — Hébergement

### 2. Contexte

Le contexte expose uniquement les éléments utiles à l’arbitrage :

- situation actuelle ;
- besoin ;
- contraintes ;
- acteurs concernés ;
- échéance ;
- obligations ;
- limites connues.

### 3. Question à trancher

La question doit pouvoir recevoir une réponse claire.

Exemple :

> Le projet doit-il centraliser toutes les données dans un service unique ou conserver des stockages séparés par activité ?

### 4. Critères de décision

Les critères peuvent inclure :

- cohérence avec la constitution du projet ;
- utilité pour les bénéficiaires ;
- simplicité ;
- coût initial et coût total ;
- sécurité ;
- confidentialité ;
- accessibilité ;
- conformité ;
- durabilité ;
- réversibilité ;
- interopérabilité ;
- autonomie ;
- charge de maintenance ;
- disponibilité des compétences ;
- dépendance à un fournisseur ;
- impact environnemental ;
- délai de mise en œuvre.

Les critères prioritaires doivent être explicités lorsque toutes les options ne peuvent pas être optimales simultanément.

### 5. Options examinées

Chaque option importante est décrite loyalement, y compris l’option de ne rien changer.

Pour chaque option, préciser si possible :

- avantages ;
- inconvénients ;
- risques ;
- coûts ;
- dépendances ;
- réversibilité ;
- conditions de réussite.

Une option ne doit pas être caricaturée pour justifier artificiellement le choix retenu.

### 6. Décision

La décision doit être :

- explicite ;
- suffisamment précise pour être appliquée ;
- limitée à son périmètre ;
- compatible avec l’autorité du décideur ;
- accompagnée de ses conditions éventuelles.

### 7. Conséquences

Documenter à la fois :

- les bénéfices recherchés ;
- les contraintes introduites ;
- les travaux nécessaires ;
- les risques transférés ou créés ;
- les options qui deviennent plus difficiles ;
- les personnes ou équipes affectées.

Une décision sans conséquence identifiée est souvent insuffisamment analysée.

### 8. Mise en œuvre

Une décision acceptée peut nécessiter :

- une migration ;
- une modification documentaire ;
- une communication ;
- une formation ;
- un budget ;
- un contrat ;
- un développement ;
- un test ;
- une mise en conformité ;
- une adaptation des responsabilités.

La fiche renvoie vers les tâches opérationnelles, mais ne doit pas devenir elle-même une liste détaillée de tâches.

### 9. Vérification

Le projet doit pouvoir vérifier que la décision a effectivement été appliquée.

Exemples de preuves :

- document mis à jour ;
- test réussi ;
- contrat signé ;
- configuration contrôlée ;
- validation d’une personne compétente ;
- compte rendu de réunion ;
- mesure avant/après ;
- audit ;
- démonstration ;
- retour des utilisateurs.

### 10. Réexamen

Une décision peut être réexaminée :

- à une date précise ;
- après une phase pilote ;
- lors d’un changement de réglementation ;
- lorsque le coût dépasse un seuil ;
- lorsqu’un risque se réalise ;
- lorsqu’une hypothèse importante devient fausse ;
- lorsqu’une technologie ou un fournisseur disparaît ;
- lorsque le projet change d’échelle.

Le réexamen ne signifie pas que la décision est temporaire. Il évite qu’un choix ancien reste appliqué sans vérifier s’il demeure pertinent.

## Catégories de décisions

Le registre peut utiliser des catégories sans créer un fichier différent pour chacune.

| Catégorie | Exemples |
|---|---|
| Vision | public prioritaire, valeur centrale, périmètre durable |
| Gouvernance | pouvoir de décision, rôles, validation, conflits |
| Organisation | équipes, responsabilités, partenariats, sous-traitance |
| Architecture | composants, modules, lieux, flux, séparation des responsabilités |
| Données | format, source d’autorité, conservation, partage, suppression |
| Technique | langage, outil, protocole, infrastructure, hébergement |
| Interface | contrat entre services, équipes, documents ou systèmes |
| Sécurité | authentification, accès, sauvegarde, réponse aux incidents |
| Juridique | licence, base légale, contrats, obligations réglementaires |
| Économique | financement, tarification, budget, modèle de pérennité |
| Expérience | accessibilité, parcours, service rendu, communication |
| Environnement | matériaux, énergie, transport, durée de vie, réemploi |
| Continuité | sauvegarde, succession, cessation, transfert, réversibilité |

## Décisions transitoires et expérimentales

Une décision provisoire doit préciser :

- pourquoi une décision définitive n’est pas encore possible ;
- le périmètre de l’expérimentation ;
- sa durée ;
- les indicateurs observés ;
- les limites à ne pas dépasser ;
- la personne responsable ;
- la date ou condition de conclusion.

Exemple :

```markdown
- Statut : expérimental
- Périmètre : un seul service pendant trois mois
- Fin prévue : 2027-03-31
- Critères : coût, satisfaction, incidents, charge de travail
- Décision finale attendue : maintien, modification ou abandon
```

Une expérimentation ne doit pas devenir permanente par oubli.

## Décisions urgentes

En situation d’urgence, une décision peut être prise avant la rédaction complète de la fiche.

La trace minimale comprend alors :

- date et heure ;
- situation urgente ;
- décideur ;
- mesure prise ;
- périmètre ;
- durée ;
- risques connus ;
- date de régularisation ou de réexamen.

La fiche complète est rédigée dès que la situation le permet.

L’urgence ne doit pas servir à contourner durablement la gouvernance normale.

## Dérogations

Une dérogation autorise temporairement une exception à une règle ou à une décision existante.

Elle doit préciser :

- la règle concernée ;
- la justification ;
- le périmètre ;
- les risques ;
- les compensations ;
- l’autorité qui l’accorde ;
- sa date d’expiration ;
- la manière de revenir à la règle normale.

Une dérogation permanente doit généralement devenir une nouvelle décision structurante.

## Désaccords et avis minoritaires

Lorsqu’un désaccord important subsiste, la fiche peut conserver :

- l’option préférée par la majorité ;
- les objections principales ;
- les risques signalés par la minorité ;
- les conditions qui justifieraient une révision.

L’objectif n’est pas de nommer les personnes contre leur gré, mais de ne pas effacer les arguments utiles.

## Décisions touchant les personnes

Toute décision ayant un effet significatif sur des personnes doit examiner :

- qui bénéficie du choix ;
- qui supporte les contraintes ou les risques ;
- qui a été consulté ;
- si certaines personnes risquent d’être exclues ;
- les conséquences sur la vie privée ;
- l’accessibilité ;
- les possibilités de contestation ou de recours ;
- les moyens de corriger un effet imprévu.

Une décision techniquement efficace peut rester inacceptable si ses effets humains sont disproportionnés.

## Décisions liées à l’IA ou à l’automatisation

Lorsqu’une décision introduit une IA ou une automatisation, préciser au minimum :

- la finalité exacte ;
- les données utilisées ;
- le rôle réel de l’outil ;
- ce qui reste décidé par une personne ;
- les erreurs possibles ;
- les contrôles humains ;
- la possibilité de contester ou corriger ;
- la dépendance à un fournisseur ;
- les coûts ;
- les conditions d’arrêt ;
- la conservation des traces utiles.

La formulation « l’IA a décidé » ne suffit pas à attribuer la responsabilité.

## Décisions liées à un fournisseur externe

Avant d’accepter une dépendance importante, documenter :

- le service attendu ;
- les données ou ressources confiées ;
- les coûts actuels et futurs ;
- les engagements contractuels ;
- la localisation et la juridiction ;
- la disponibilité des exports ;
- les formats de sortie ;
- les conditions de résiliation ;
- le plan de remplacement ;
- le risque de verrouillage.

## Index synthétique

Maintenir au début ou à la fin du document une table synthétique.

| ID | Titre | Date | Statut | Catégorie | Décideur | Remplace / remplacé par |
|---|---|---|---|---|---|---|
| ADR-0001 | [Titre] | AAAA-MM-JJ | Accepté | Architecture | [Rôle] | — |
| ADR-0002 | [Titre] | AAAA-MM-JJ | Proposé | Données | [Rôle] | — |
| ADR-0003 | [Titre] | AAAA-MM-JJ | Remplacé | Gouvernance | [Instance] | ADR-0008 |

Cette table est un outil de navigation. Les fiches détaillées restent la source d’autorité.

## Modèle court

Pour une décision simple mais structurante :

```markdown
## ADR-XXXX — [Titre]

- Date : AAAA-MM-JJ
- Statut : proposé | accepté | refusé | remplacé
- Décideur : [rôle ou instance]
- Périmètre : [...]

### Contexte

[Pourquoi cette décision est nécessaire.]

### Décision

[Choix retenu.]

### Raisons

- [...]

### Conséquences

- Positive : [...]
- Négative ou contrainte : [...]
- Action nécessaire : [...]

### Réexamen

[Date, événement ou condition.]
```

## Modèle de comparaison des options

| Critère | Poids éventuel | Option A | Option B | Option C | Source ou justification |
|---|---:|---|---|---|---|
| Cohérence avec les principes |  |  |  |  |  |
| Utilité |  |  |  |  |  |
| Coût total |  |  |  |  |  |
| Risque |  |  |  |  |  |
| Sécurité |  |  |  |  |  |
| Réversibilité |  |  |  |  |  |
| Maintenance |  |  |  |  |  |
| Accessibilité |  |  |  |  |  |
| Impact environnemental |  |  |  |  |  |

Une note chiffrée peut aider, mais ne remplace pas l’explication qualitative.

## Liste de contrôle avant acceptation

- [ ] La question à trancher est claire.
- [ ] Le contexte distingue faits, obligations, hypothèses et préférences.
- [ ] Les personnes ou parties concernées ont été identifiées.
- [ ] Les options réalistes ont été examinées loyalement.
- [ ] L’option de ne rien changer a été considérée lorsque pertinente.
- [ ] Les critères de choix sont explicites.
- [ ] La décision respecte la constitution du projet.
- [ ] Les conséquences positives et négatives sont documentées.
- [ ] Les risques acceptés sont visibles.
- [ ] Le décideur possède l’autorité nécessaire.
- [ ] Les actions de mise en œuvre sont attribuées.
- [ ] Les documents liés à modifier sont identifiés.
- [ ] Les critères de vérification sont définis.
- [ ] Les conditions de réexamen sont précisées.
- [ ] Les décisions remplacées sont correctement liées.

## Liste de contrôle après mise en œuvre

- [ ] La décision a été communiquée aux personnes concernées.
- [ ] Les tâches nécessaires ont été réalisées.
- [ ] L’architecture ou l’organisation réelle correspond à la décision.
- [ ] Les documents de référence ont été mis à jour.
- [ ] Les interfaces et responsabilités ont été adaptées.
- [ ] Les preuves d’application sont conservées.
- [ ] Les conséquences imprévues sont enregistrées.
- [ ] Une nouvelle décision est créée si l’application s’écarte durablement du choix initial.

## Signaux d’alerte

Une décision doit être revue lorsqu’on constate :

- une formulation vague ou contradictoire ;
- l’absence de décideur identifiable ;
- une solution déjà appliquée avant toute validation ;
- une seule option artificiellement présentée ;
- des conséquences négatives cachées ;
- des hypothèses traitées comme des faits ;
- une décision devenue incompatible avec les principes du projet ;
- une dérogation sans date de fin ;
- une expérimentation devenue permanente ;
- une décision remplacée mais toujours présentée comme active ;
- une architecture réelle différente de la documentation ;
- une dépendance impossible à quitter ;
- un choix affectant des personnes sans consultation ni recours.

## Archivage

Les décisions obsolètes, refusées, remplacées ou abrogées ne doivent pas être supprimées uniquement parce qu’elles ne sont plus actives.

Elles peuvent être :

- conservées dans ce document avec leur statut ;
- déplacées dans un dossier d’archives si le registre devient trop volumineux ;
- regroupées par période ou domaine.

L’index actif doit permettre de distinguer immédiatement les décisions applicables des décisions historiques.

## Source d’autorité

Ce document est la source d’autorité pour les **raisons et arbitrages structurants**.

Il ne doit pas devenir :

- un inventaire général ;
- une roadmap ;
- un journal quotidien ;
- une liste de tâches ;
- un parking d’idées non tranchées ;
- une copie complète de l’architecture actuelle.

Lorsqu’une décision est acceptée, ses effets doivent également être reportés dans les documents qui décrivent l’état réel du projet.

## Résultat attendu

À tout moment, une personne qui rejoint le projet doit pouvoir répondre aux questions suivantes :

1. Quelles décisions structurantes sont actuellement applicables ?
2. Pourquoi ces choix ont-ils été faits ?
3. Quelles options ont été écartées ?
4. Qui avait l’autorité pour décider ?
5. Quelles conséquences et quels risques ont été acceptés ?
6. Comment vérifier que la décision a été appliquée ?
7. Dans quelles conditions peut-elle être réexaminée ou remplacée ?

Si ces réponses sont accessibles sans dépendre de la mémoire d’une seule personne, le registre remplit son rôle.
