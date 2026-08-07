# 03_RESULTAT_ATTENDU

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** définition du résultat attendu du projet

## Objectif

Définir précisément :

* le besoin ou le problème auquel le projet répond ;
* le résultat concret que le projet doit produire ;
* les personnes auxquelles ce résultat est destiné ;
* les critères permettant de reconnaître un résultat correct.

Ce document doit permettre à un développeur, à un contributeur, à un responsable de projet ou à une IA de vérifier que le projet reste centré sur son objectif principal.

## Périmètre

Ce document décrit le **quoi** : le résultat que le projet doit produire.

Il ne décrit pas en détail :

* la manière de construire la solution ;
* l’organisation technique du projet ;
* les technologies employées ;
* le planning de réalisation ;
* la répartition des responsabilités.

Ces éléments sont décrits dans les autres documents de Fondation, notamment :

* `04_ARCHITECTURE` pour l’organisation générale de la solution ;
* `05_PERIMETRE` pour les limites du projet ;
* `07_ROADMAP` pour les étapes de réalisation ;
* `08_CRITERES_ACCEPTATION` pour les validations détaillées.

## Principe

Le projet doit conserver une relation claire entre trois éléments :

```text
Besoin ou problème → projet → résultat attendu
```

Toute fonctionnalité, tout module, tout document ou toute évolution doit pouvoir être relié au besoin initial.

Avant d’ajouter un élément au projet, il faut se poser les questions suivantes :

1. Cet élément répond-il directement au besoin identifié ?
2. Contribue-t-il réellement au résultat attendu ?
3. Est-il nécessaire dans la version actuelle du projet ?
4. Simplifie-t-il l’usage ou la réalisation du projet ?
5. Risque-t-il de compliquer inutilement le projet ?
6. Peut-il être reporté, rendu optionnel ou placé hors du cœur du projet ?

Un élément qui ne contribue pas clairement au résultat attendu ne doit pas être intégré sans justification.

## Besoin ou problème

Décrire ici le besoin réel auquel le projet doit répondre.

Le besoin doit être formulé du point de vue de l’utilisateur, du bénéficiaire ou de l’organisation concernée, sans commencer directement par une solution technique.

### Questions à traiter

* Quel problème existe aujourd’hui ?
* Qui rencontre ce problème ?
* Dans quelles circonstances apparaît-il ?
* Quelles sont les conséquences du problème ?
* Pourquoi les solutions actuelles sont-elles insuffisantes ?
* Quel changement concret est recherché ?

### Formulation

```text
Aujourd’hui, [personne ou groupe concerné] rencontre [problème constaté]
dans [contexte].

Cela entraîne [conséquences principales].

Le projet doit permettre de [amélioration recherchée], sans imposer
[contrainte ou conséquence indésirable].
```

## Public concerné

Décrire les principales personnes ou organisations auxquelles le résultat est destiné.

### Utilisateurs principaux

* [Type d’utilisateur principal]
* [Type d’utilisateur principal]
* [Type d’utilisateur principal]

### Utilisateurs secondaires

* [Type d’utilisateur secondaire]
* [Type d’utilisateur secondaire]

### Parties concernées

* [Responsable du projet]
* [Contributeur]
* [Partenaire]
* [Administrateur]
* [Autorité ou organisme concerné]

## Résultat attendu

Décrire ici le résultat final que le projet doit rendre disponible.

Le résultat attendu doit être :

* compréhensible ;
* observable ;
* vérifiable ;
* utile ;
* cohérent avec le besoin ;
* suffisamment précis pour éviter plusieurs interprétations incompatibles.

### Formulation

```text
Le projet doit produire [livrable, service, outil, méthode ou résultat].

Ce résultat doit permettre à [public concerné] de [action ou bénéfice attendu]
dans [contexte d’utilisation].

Le résultat est considéré comme correct lorsque [condition principale de réussite].
```

## Livrables attendus

Lister les éléments concrets que le projet doit produire.

Un livrable peut être, par exemple :

* une application ;
* un site internet ;
* une bibliothèque logicielle ;
* une documentation ;
* une méthode ;
* une étude ;
* un rapport ;
* une base de données ;
* un modèle réutilisable ;
* un service ;
* un prototype ;
* une interface ;
* un ensemble de fichiers ;
* une combinaison de plusieurs éléments.

### Livrable principal

* **Nom :** [nom du livrable]
* **Description :** [description du résultat concret]
* **Destinataire :** [public concerné]
* **Format ou forme :** [application, document, service, dépôt, objet, autre]
* **Condition de réussite :** [résultat observable]

### Livrables complémentaires

| Livrable     | Rôle      | Obligatoire | Destinataire |
| ------------ | --------- | ----------: | ------------ |
| [Livrable 1] | [Utilité] |   Oui / Non | [Public]     |
| [Livrable 2] | [Utilité] |   Oui / Non | [Public]     |
| [Livrable 3] | [Utilité] |   Oui / Non | [Public]     |

## Fonctions ou capacités attendues

Décrire ce que le résultat doit permettre de faire, sans imposer prématurément une solution technique.

| Capacité attendue | Utilisateur concerné | Résultat observable | Priorité    |
| ----------------- | -------------------- | ------------------- | ----------- |
| [Capacité 1]      | [Utilisateur]        | [Résultat]          | Essentielle |
| [Capacité 2]      | [Utilisateur]        | [Résultat]          | Importante  |
| [Capacité 3]      | [Utilisateur]        | [Résultat]          | Optionnelle |

## Qualités attendues

Le résultat ne doit pas seulement fonctionner. Il doit également respecter les qualités importantes pour le projet.

Selon le contexte, ces qualités peuvent inclure :

* la simplicité ;
* la fiabilité ;
* la sécurité ;
* la clarté ;
* la rapidité ;
* l’accessibilité ;
* la sobriété ;
* la maintenabilité ;
* la portabilité ;
* la confidentialité ;
* l’interopérabilité ;
* la résilience ;
* la traçabilité ;
* la réutilisabilité ;
* la pérennité.

| Qualité     | Attente           | Méthode de vérification         |
| ----------- | ----------------- | ------------------------------- |
| [Qualité 1] | [Attente précise] | [Test, contrôle ou observation] |
| [Qualité 2] | [Attente précise] | [Test, contrôle ou observation] |
| [Qualité 3] | [Attente précise] | [Test, contrôle ou observation] |

## Hiérarchie des priorités

Lorsque toutes les attentes ne peuvent pas être satisfaites simultanément, les priorités doivent être explicites.

### Priorité 1 — Indispensable

Ce qui doit absolument être présent pour que le projet réponde à son besoin principal.

* [Élément indispensable]
* [Élément indispensable]
* [Élément indispensable]

### Priorité 2 — Important

Ce qui améliore fortement le projet sans être indispensable à son premier fonctionnement.

* [Élément important]
* [Élément important]

### Priorité 3 — Souhaitable

Ce qui peut être ajouté lorsque le cœur du projet est stable.

* [Élément souhaitable]
* [Élément souhaitable]

### Hors priorité actuelle

Ce qui peut être intéressant, mais ne doit pas détourner le projet de son objectif principal.

* [Élément reporté]
* [Élément reporté]

## Exemple

### Besoin

Une petite organisation possède de nombreux documents importants répartis dans plusieurs dossiers et ne dispose d’aucune vue d’ensemble fiable.

### Résultat attendu

Le projet doit produire un système simple permettant de classer, retrouver et consulter ces documents sans modifier les fichiers originaux.

### Critères principaux

Le résultat est correct lorsque :

* un utilisateur peut retrouver rapidement un document ;
* les documents restent organisés selon des règles compréhensibles ;
* aucune source originale n’est perdue ;
* le système peut être utilisé sans compétence technique avancée.

## Contre-exemple

Le besoin consiste à permettre à des utilisateurs de retrouver facilement leurs documents.

Le projet ajoute ensuite :

* un réseau social interne ;
* une messagerie complète ;
* un système de visioconférence ;
* une place de marché ;
* un moteur de recommandations complexe.

Ces fonctions peuvent être intéressantes séparément, mais elles ne répondent pas directement au besoin principal.

Elles augmentent :

* la complexité ;
* les coûts ;
* les risques ;
* le temps de développement ;
* les besoins de maintenance.

Le projet s’éloigne alors de son résultat attendu.

## Cas limites

### Le besoin évolue

Si le besoin change de manière importante, ce document doit être révisé avant d’adapter l’architecture ou la roadmap.

La modification doit être clairement documentée et validée.

### Plusieurs publics ont des besoins différents

Le projet doit distinguer :

* le besoin principal ;
* les besoins secondaires ;
* les éventuelles attentes contradictoires.

Le résultat principal ne doit pas devenir illisible en essayant de satisfaire tous les publics de la même manière.

### Le résultat dépend d’un service externe

La dépendance doit être identifiée.

Le projet doit préciser :

* ce qui se passe si le service devient indisponible ;
* les données qui en dépendent ;
* les possibilités de remplacement ;
* les limites acceptables.

### Le résultat ne peut pas être entièrement automatisé

Les étapes nécessitant une intervention humaine doivent être clairement indiquées.

Le projet ne doit pas présenter comme automatique une action qui dépend en réalité d’une validation, d’un contrôle ou d’une décision humaine.

### Le résultat est partiellement atteint

Le projet doit distinguer :

* ce qui fonctionne complètement ;
* ce qui fonctionne partiellement ;
* ce qui reste expérimental ;
* ce qui n’est pas encore réalisé.

Un résultat partiel ne doit pas être présenté comme complet.

### Une fonctionnalité utile complique fortement le projet

La fonctionnalité doit être évaluée selon :

* sa contribution au besoin principal ;
* son coût de réalisation ;
* son coût de maintenance ;
* son effet sur la sécurité ;
* son effet sur la simplicité ;
* la possibilité de la rendre optionnelle.

## Critères d’acceptation généraux

Le résultat attendu est suffisamment défini lorsque :

* le besoin est clairement formulé ;
* le public concerné est identifié ;
* le livrable principal est décrit ;
* les capacités indispensables sont listées ;
* les qualités attendues sont précisées ;
* les priorités sont explicites ;
* les limites du résultat sont connues ;
* les cas limites principaux sont anticipés ;
* un tiers peut reconnaître si le résultat est conforme ;
* une IA ou un développeur peut travailler sans devoir inventer l’objectif du projet ;
* les fonctionnalités inutiles peuvent être identifiées et écartées.

## Questions de contrôle

Avant de valider ce document, vérifier les points suivants :

1. Le besoin est-il formulé sans imposer directement une technologie ?
2. Le résultat attendu répond-il réellement au besoin ?
3. Le livrable principal est-il clairement identifiable ?
4. Les utilisateurs concernés sont-ils connus ?
5. Les fonctions indispensables sont-elles séparées des fonctions optionnelles ?
6. Les qualités attendues sont-elles vérifiables ?
7. Les critères de réussite sont-ils observables ?
8. Le résultat peut-il être expliqué simplement à une personne extérieure au projet ?
9. Les éléments qui ne répondent pas au besoin peuvent-ils être repérés ?
10. Ce document permet-il d’éviter de compliquer inutilement le projet ?

## Références

* `01_CONSTITUTION`
* `02_VISION`
* `04_ARCHITECTURE`
* `05_PERIMETRE`
* `07_ROADMAP`
* `08_CRITERES_ACCEPTATION`

<!-- Définition universelle du besoin, du livrable et du résultat attendu du projet. -->
