# 01_CONSTITUTION

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** vision, principes fondateurs et invariants du projet

## Objectif

Fixer les principes qui ne doivent pas changer sans décision explicite et documentée.

Toute la documentation, l’organisation, les choix techniques, les décisions et les réalisations du projet doivent découler de cette constitution.

En cas de conflit entre :

* un principe fondateur ;
* une fonctionnalité ;
* une contrainte technique ;
* une opportunité commerciale ;
* une préférence individuelle ;

**le principe fondateur l’emporte**, sauf modification formelle de la constitution.

## Périmètre

La constitution contient uniquement :

* la raison d’être du projet ;
* ses principes fondateurs ;
* ses invariants ;
* ses limites éthiques ou structurelles ;
* les règles supérieures qui orientent les décisions.

Elle ne décrit pas :

* l’architecture détaillée ;
* les technologies ;
* les formats ;
* les interfaces ;
* les échéances ;
* les tâches ;
* les responsabilités opérationnelles ;
* les critères techniques détaillés.

Ces éléments sont définis dans les documents spécialisés du projet.

## Raison d’être

Le projet existe pour répondre à un besoin clairement identifié et produire un résultat utile, compréhensible et durable.

Il ne doit pas devenir une accumulation de fonctionnalités, de documents ou de choix techniques sans lien direct avec ce besoin.

### Formulation

```text
Le projet existe pour [répondre à quel besoin]
au bénéfice de [public concerné],
en produisant [résultat principal],
tout en respectant [principes essentiels].
```

## Devise

> **[Devise courte du projet]**

La devise résume l’intention principale du projet.

Elle doit être :

* courte ;
* compréhensible ;
* mémorisable ;
* cohérente avec les principes fondateurs ;
* suffisamment stable pour accompagner durablement le projet.

### Exemple

> **Comprendre. Construire. Transmettre.**

## Cœur invariant

Le cœur invariant décrit en quelques mots les actions fondamentales du projet.

```text
[Action fondamentale 1]. [Action fondamentale 2]. [Action fondamentale 3].
```

### Exemple

```text
Comprendre. Simplifier. Partager.
```

Ces verbes doivent décrire ce que le projet fait réellement, et non la technologie utilisée pour le faire.

## Principes fondateurs

### 1. Répondre au besoin réel

Le projet doit rester centré sur le besoin identifié.

Toute fonctionnalité, tout module, tout document ou toute dépense doit pouvoir être relié à ce besoin ou au résultat attendu.

Un élément qui ne contribue pas clairement au besoin doit être :

* écarté ;
* reporté ;
* rendu optionnel ;
* ou explicitement justifié.

### 2. Préserver la clarté

Le projet doit rester compréhensible par les personnes qui le développent, l’utilisent, le maintiennent ou le reprennent.

Les choix doivent être :

* expliqués ;
* documentés ;
* traçables ;
* formulés dans un langage adapté au public concerné.

La complexité ne doit jamais être utilisée pour masquer une absence de décision ou de compréhension.

### 3. Favoriser la simplicité utile

La solution la plus simple répondant correctement au besoin doit être privilégiée.

La simplicité ne signifie pas supprimer ce qui est nécessaire.

Elle signifie éviter :

* les dépendances inutiles ;
* les fonctions sans utilité démontrée ;
* les abstractions prématurées ;
* les doublons ;
* les procédures inutilement lourdes ;
* les architectures disproportionnées.

### 4. Séparer les responsabilités

Chaque document, module, rôle ou composant doit avoir une responsabilité claire.

Une même responsabilité ne doit pas être répartie inutilement dans plusieurs endroits.

Un même élément ne doit pas concentrer des responsabilités incompatibles ou sans rapport direct entre elles.

### 5. Documenter les décisions importantes

Toute décision structurante doit pouvoir être retrouvée et comprise.

Une décision importante doit préciser, selon le contexte :

* le problème rencontré ;
* les options envisagées ;
* la décision prise ;
* sa justification ;
* ses conséquences ;
* sa date ;
* son statut.

Une décision modifiée ne doit pas disparaître sans trace.

### 6. Distinguer les faits, hypothèses, propositions et décisions

Le projet doit distinguer clairement :

* ce qui est constaté ;
* ce qui est supposé ;
* ce qui est proposé ;
* ce qui est décidé ;
* ce qui est réalisé ;
* ce qui reste à vérifier.

Une hypothèse ou une proposition ne doit pas être présentée comme un fait ou une décision validée.

### 7. Protéger les utilisateurs et leurs données

Le projet doit respecter les personnes qui l’utilisent ou sont concernées par lui.

Les données doivent être :

* collectées uniquement lorsqu’elles sont nécessaires ;
* utilisées de manière transparente ;
* protégées de manière proportionnée ;
* conservées uniquement pendant la durée utile ;
* accessibles ou exportables lorsque cela est pertinent ;
* supprimables lorsque le contexte le permet.

Aucune donnée ne doit être exploitée, transmise ou retenue d’une manière contraire à l’intérêt légitime de l’utilisateur.

### 8. Garantir la maîtrise du projet

Le projet ne doit pas devenir inutilement dépendant :

* d’un fournisseur ;
* d’un service ;
* d’une technologie ;
* d’une personne ;
* d’un format fermé ;
* d’une plateforme ;
* d’une intelligence artificielle ;
* ou d’un modèle économique unique.

Les dépendances nécessaires doivent être connues, documentées et remplaçables autant que raisonnablement possible.

### 9. Concevoir pour durer

Le projet doit pouvoir évoluer, être repris, maintenu et compris dans le temps.

Les décisions doivent tenir compte :

* de la maintenance ;
* de la transmission ;
* de la compatibilité ;
* de la documentation ;
* des coûts futurs ;
* de la disponibilité des compétences ;
* de la réversibilité.

Une solution rapide ne doit pas créer volontairement une dette disproportionnée ou invisible.

### 10. Respecter la liberté et l’autonomie

Le projet ne doit pas enfermer inutilement ses utilisateurs, contributeurs ou partenaires.

Il doit favoriser, lorsque cela est compatible avec son objectif :

* l’export des données ;
* les formats ouverts ;
* l’interopérabilité ;
* la portabilité ;
* la possibilité de quitter le service ;
* la réutilisation ;
* la compréhension du fonctionnement.

La facilité d’utilisation ne doit pas être obtenue par une perte injustifiée de contrôle.

### 11. Assurer une pérennité compatible avec les principes

Le projet peut rechercher un financement, un revenu ou un modèle économique durable.

Cette pérennité ne doit toutefois jamais reposer sur :

* la captation abusive des données ;
* l’enfermement des utilisateurs ;
* l’opacité ;
* la dépendance artificielle ;
* la dégradation volontaire du service ;
* la manipulation ;
* la vente d’informations sans consentement approprié.

La viabilité économique doit rester compatible avec les principes fondateurs.

### 12. Conserver une validation humaine des décisions importantes

Les outils automatisés et les intelligences artificielles peuvent :

* analyser ;
* proposer ;
* comparer ;
* assister ;
* détecter ;
* produire des brouillons.

Ils ne doivent pas être considérés comme l’autorité finale pour les décisions importantes sans validation humaine clairement attribuée.

La responsabilité reste humaine.

## Invariants

Les invariants sont des règles vérifiables et non négociables dans le cadre de la version actuelle de la constitution.

### I1 — Le projet reste relié à son besoin

Aucune fonctionnalité structurante ne doit être ajoutée sans lien démontrable avec le besoin, le résultat attendu ou une contrainte réelle du projet.

### I2 — Les responsabilités restent identifiables

Chaque document, composant ou rôle important possède une responsabilité principale clairement définie.

### I3 — Les décisions structurantes sont traçables

Aucune décision importante ne doit être modifiée ou supprimée sans laisser une trace compréhensible de son évolution.

### I4 — Les statuts de l’information restent distincts

Les faits, hypothèses, propositions, décisions, réalisations et erreurs ne doivent pas être confondus.

### I5 — Les erreurs et limites ne sont pas masquées

Une erreur, une limitation, un échec ou une incertitude importante doit être signalé de manière visible et honnête.

### I6 — Les données restent maîtrisables

Les données du projet et des utilisateurs ne doivent pas être captées, bloquées, vendues ou transmises sans base claire, information appropriée et justification compatible avec le projet.

### I7 — Les dépendances importantes sont déclarées

Toute dépendance essentielle doit être identifiable, documentée et évaluée selon son utilité, ses risques et les possibilités de remplacement.

### I8 — La complexité doit être justifiée

Aucune complexité importante ne doit être introduite sans bénéfice démontré pour le projet.

### I9 — Les utilisateurs ne sont pas artificiellement enfermés

Le projet ne doit pas imposer un verrouillage technique, contractuel ou documentaire sans nécessité explicite et proportionnée.

### I10 — Les décisions importantes restent sous responsabilité humaine

Aucun outil automatique ou système d’intelligence artificielle ne devient seul l’autorité finale sur une décision importante.

### I11 — La documentation doit rester cohérente

Une modification structurante du projet doit entraîner la mise à jour des documents concernés.

Le code, les documents, les décisions et le résultat réel ne doivent pas volontairement décrire des projets différents.

### I12 — La pérennité ne justifie pas la violation des principes

Aucun objectif de revenu, de croissance, de rapidité ou de visibilité ne peut justifier une violation des invariants précédents.

## Hiérarchie des règles

En cas de contradiction, l’ordre d’autorité est le suivant :

1. la constitution ;
2. les décisions d’architecture validées ;
3. la définition du résultat attendu ;
4. le périmètre du projet ;
5. les politiques spécialisées ;
6. la roadmap ;
7. les tâches ;
8. les choix d’implémentation.

Un document de niveau inférieur ne peut pas contredire un document de niveau supérieur sans décision explicite.

## Contre-exemples

### Fonctionnalité sans rapport avec le besoin

Le projet ajoute une fonction uniquement parce qu’elle est populaire ou techniquement intéressante, alors qu’elle ne contribue pas au résultat attendu.

**Violation :** I1 et I8.

### Décision non documentée

Une technologie centrale est remplacée sans expliquer pourquoi, sans enregistrer les conséquences et sans mettre à jour la documentation.

**Violation :** I3, I7 et I11.

### Hypothèse présentée comme un fait

Une supposition issue d’une discussion ou d’une IA est intégrée dans la documentation comme si elle avait été vérifiée.

**Violation :** I4 et I10.

### Erreur masquée

Une anomalie est ignorée pour présenter le projet comme terminé ou pleinement fonctionnel.

**Violation :** I5.

### Captation des données

Le projet collecte ou transmet des données sans que cela soit nécessaire, clairement expliqué ou maîtrisable par l’utilisateur.

**Violation :** I6 et I9.

### Dépendance artificielle

Les données sont conservées dans un format volontairement difficile à exporter afin d’empêcher l’utilisateur de partir.

**Violation :** I6 et I9.

### Complexité prématurée

Une architecture très lourde est imposée dès le départ pour anticiper des besoins hypothétiques qui ne figurent ni dans le périmètre ni dans la roadmap.

**Violation :** I1 et I8.

### Décision automatique non validée

Une intelligence artificielle modifie seule une règle importante, un contrat, une donnée sensible ou une décision de gouvernance.

**Violation :** I10.

### Modèle économique contraire aux principes

Le projet finance son développement par la vente cachée de données personnelles.

**Violation :** I6, I9 et I12.

## Critères d’acceptation

Un élément du projet respecte la constitution lorsqu’il satisfait au minimum les conditions suivantes :

* il contribue clairement au besoin ou au résultat attendu ;
* sa responsabilité est définie ;
* sa complexité est proportionnée ;
* ses dépendances importantes sont connues ;
* les décisions associées sont traçables ;
* les faits et les propositions restent distingués ;
* les erreurs ou limites ne sont pas masquées ;
* les données restent maîtrisables ;
* aucune dépendance artificielle n’est créée ;
* les décisions importantes restent validées humainement ;
* la documentation concernée reste cohérente ;
* le modèle économique éventuel reste compatible avec les principes fondateurs.

## Questions de contrôle

Avant de valider une évolution importante, vérifier :

1. À quel besoin cette évolution répond-elle ?
2. Contribue-t-elle réellement au résultat attendu ?
3. Est-elle nécessaire maintenant ?
4. Existe-t-il une solution plus simple ?
5. Quelle responsabilité remplit-elle ?
6. Crée-t-elle une nouvelle dépendance ?
7. Cette dépendance est-elle justifiée et remplaçable ?
8. Modifie-t-elle la manière dont les données sont utilisées ?
9. Crée-t-elle un enfermement ou une perte de contrôle ?
10. La décision est-elle documentée ?
11. Les limites ou incertitudes sont-elles visibles ?
12. Une validation humaine est-elle nécessaire ?
13. Quels autres documents doivent être mis à jour ?
14. Cette évolution reste-t-elle compatible avec tous les invariants ?

## Modification de la constitution

La constitution peut évoluer, mais jamais implicitement.

Toute modification doit :

* être volontaire ;
* être documentée ;
* préciser la raison du changement ;
* identifier les principes ou invariants concernés ;
* évaluer les conséquences sur le projet ;
* être validée par l’autorité de décision définie dans la gouvernance ;
* être enregistrée dans l’historique du projet ;
* entraîner la mise à jour des documents incompatibles.

Une fonctionnalité existante ne peut pas modifier de fait la constitution simplement parce qu’elle a déjà été développée.

## Check-list

Voir `23_CHECKLISTS` pour les contrôles applicables :

* aux décisions ;
* aux contributions ;
* aux versions ;
* aux publications ;
* aux modifications structurantes.

Chaque contrôle important doit pouvoir être relié à un principe ou à un invariant.

## Références

* `02_VISION`
* `03_RESULTAT_ATTENDU`
* `04_ARCHITECTURE`
* `05_PERIMETRE`
* `07_ROADMAP`
* `13_LICENSE_POLICY`
* `21_ANTI_PATTERNS`
* `23_CHECKLISTS`
* `32_CHARTE_DONNEES`
* `99_PHILOSOPHIE_DE_LA_CONNAISSANCE`

<!-- Vision, raison d’être, principes fondateurs et invariants universels du projet. -->
