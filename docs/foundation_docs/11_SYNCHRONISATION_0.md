# 11_SYNCHRONISATION

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** règles générales de synchronisation, de comparaison et d’historique du projet

## Objectif

Définir comment le projet compare, synchronise ou rapproche plusieurs états, sources ou systèmes.

Ce document doit préciser :

* les éléments concernés ;
* les sources comparées ;
* la source d’autorité ;
* les changements détectés ;
* les règles de résolution ;
* les validations nécessaires ;
* l’historique conservé ;
* le comportement en cas de conflit ou d’erreur.

La synchronisation ne doit jamais modifier silencieusement une donnée importante lorsque la règle applicable n’est pas clairement définie.

## Applicabilité

Ce document est applicable lorsque le projet doit synchroniser notamment :

* plusieurs dossiers ;
* plusieurs bases de données ;
* des données locales et distantes ;
* plusieurs appareils ;
* un dépôt et une copie de travail ;
* un service externe ;
* un catalogue ;
* un calendrier ;
* un stock ;
* des documents ;
* une configuration ;
* des contenus publiés ;
* des sauvegardes ;
* plusieurs versions d’une même information.

Un projet ne comportant aucun mécanisme de synchronisation peut marquer ce document :

```text
Statut : non applicable
```

## Périmètre

Ce document décrit :

* les sources à synchroniser ;
* les états comparés ;
* les types de changements ;
* les règles de priorité ;
* la détection des conflits ;
* la validation ;
* l’application ;
* l’historique ;
* les erreurs ;
* les modes automatiques ou manuels.

Il ne décrit pas nécessairement :

* les structures détaillées des données ;
* les contrats techniques complets ;
* les commandes d’implémentation ;
* les tâches de développement ;
* les procédures de sauvegarde ;
* le détail de chaque intégration externe.

## Principe général

La synchronisation doit distinguer clairement :

```text
Observer → comparer → proposer ou décider → appliquer → vérifier → historiser
```

Ces étapes ne doivent pas être confondues.

Détecter un changement ne signifie pas automatiquement qu’il faut l’appliquer.

Une différence peut correspondre à :

* une modification valide ;
* une suppression ;
* une erreur ;
* un retard de synchronisation ;
* un conflit ;
* une divergence volontaire ;
* une donnée obsolète ;
* une absence de connexion ;
* un changement encore non validé.


## Flux de synchronisation — Représentation visuelle

```mermaid
flowchart LR
    A["Observer<br/>(détecter)"]
    B["Comparer<br/>(analyser)"]
    C["Proposer/<br/>Décider"]
    D["Appliquer<br/>(intégrer)"]
    E["Vérifier<br/>(confirmer)"]
    F["Historiser<br/>(tracer)"]
    
    A --> B --> C --> D --> E --> F
    
    style A fill:#e1f5ff
    style F fill:#f3e5f5
```



## Sources concernées

Lister les sources participant à la synchronisation.

| Source     | Rôle   | Emplacement               |  Autorité | Modifiable |
| ---------- | ------ | ------------------------- | --------: | ---------: |
| [Source A] | [Rôle] | [Local, distant, service] | Oui / Non |  Oui / Non |
| [Source B] | [Rôle] | [Local, distant, service] | Oui / Non |  Oui / Non |

Une source peut être :

* principale ;
* secondaire ;
* en lecture seule ;
* temporaire ;
* distante ;
* locale ;
* historique ;
* générée ;
* externe au projet.

## Source d’autorité

Le projet doit préciser quelle source fait autorité pour chaque catégorie de données.

### Exemple

| Donnée        | Source d’autorité  | Copie synchronisée    |
| ------------- | ------------------ | --------------------- |
| Utilisateurs  | base principale    | cache local           |
| Documents     | dépôt documentaire | copie hors ligne      |
| Configuration | dépôt Git          | environnement déployé |
| Stock         | système de gestion | site internet         |

Lorsqu’aucune source unique ne fait autorité, une règle de résolution explicite est nécessaire.

## Sens de synchronisation

### Unidirectionnelle

```text
Source A → Source B
```

La source B reçoit les changements de A, mais ne renvoie pas de modification.

### Bidirectionnelle

```text
Source A ↔ Source B
```

Les deux sources peuvent être modifiées.

Ce mode exige une stratégie de conflit plus précise.

### Multidirectionnelle

```text
Source A ↔ Source B ↔ Source C
```

Plusieurs sources peuvent produire des changements.

Ce mode doit être justifié, car il augmente fortement la complexité.

### Publication

```text
Source de travail → version publiée
```

La version publiée ne doit pas nécessairement être modifiable directement.

### Réplication

```text
Source principale → copies de continuité
```

Les copies servent à la disponibilité ou à la sauvegarde, sans devenir automatiquement des sources concurrentes.

## Modes de déclenchement

La synchronisation peut être :

* manuelle ;
* automatique ;
* planifiée ;
* déclenchée par un événement ;
* déclenchée au démarrage ;
* déclenchée à la fermeture ;
* continue ;
* réalisée par lots.

| Mode   | Déclencheur | Fréquence   | Validation |
| ------ | ----------- | ----------- | ---------- |
| [Mode] | [Événement] | [Fréquence] | Oui / Non  |

Une synchronisation automatique doit toujours définir son comportement en cas d’échec ou de conflit.

## Phases de synchronisation

## 1. Observation

Chaque source est lue sans modification.

L’observation doit identifier, selon le projet :

* l’existence ;
* la version ;
* la date de modification ;
* l’identifiant ;
* l’empreinte ;
* le contenu ;
* le statut ;
* l’auteur ;
* les relations ;
* les suppressions connues.

Une erreur de lecture ne doit pas être interprétée automatiquement comme une suppression.

## 2. Comparaison

Les états sont comparés selon des critères explicites.

### Critères possibles

* identifiant ;
* empreinte ;
* version ;
* date ;
* contenu ;
* compteur de révision ;
* journal d’événements ;
* statut ;
* taille ;
* métadonnées pertinentes.

Une date seule ne constitue pas toujours une preuve suffisante qu’une version est plus correcte.

## 3. Détection des changements

Le résultat de comparaison doit classer les différences.

| Type       | Définition                                                             |
| ---------- | ---------------------------------------------------------------------- |
| `AJOUT`    | élément présent dans la source courante et absent dans la source cible |
| `MODIFIE`  | élément présent dans les deux sources avec un contenu différent        |
| `SUPPRIME` | suppression explicitement connue                                       |
| `ABSENT`   | élément non trouvé, sans preuve suffisante de suppression              |
| `INCHANGE` | aucune différence significative                                        |
| `CONFLIT`  | modifications incompatibles ou priorité impossible à déterminer        |
| `ERREUR`   | comparaison ou lecture impossible                                      |
| `IGNORE`   | changement volontairement exclu par une règle                          |

Le projet peut adapter ces statuts, mais leur signification doit rester explicite.

## 4. Proposition ou décision

Selon le niveau de risque, le système peut :

* produire une proposition ;
* demander une validation ;
* appliquer une règle automatique ;
* bloquer l’opération ;
* placer le changement en attente.

### Validation recommandée

Une validation humaine est généralement nécessaire pour :

* une suppression ;
* un conflit ;
* une modification massive ;
* une perte de données ;
* une donnée sensible ;
* une règle métier importante ;
* une modification irréversible ;
* une migration ;
* un changement de source d’autorité.

## 5. Application

L’application doit suivre une règle connue.

Pour chaque changement, préciser :

* la source utilisée ;
* la cible modifiée ;
* la transformation ;
* la validation ;
* la possibilité de retour arrière ;
* l’historique conservé.

Une application ne doit pas être déclarée réussie avant vérification.

## 6. Vérification

Après application, le projet doit contrôler :

* que la cible correspond au résultat prévu ;
* que les relations sont valides ;
* qu’aucune donnée non prévue n’a été modifiée ;
* que les erreurs sont enregistrées ;
* que le statut final est cohérent ;
* que les copies nécessaires ont été mises à jour.

## 7. Historique

Les synchronisations importantes doivent conserver une trace adaptée.

L’historique peut contenir :

* l’identifiant du cycle ;
* la date ;
* les sources ;
* le résultat ;
* les changements détectés ;
* les changements appliqués ;
* les changements rejetés ;
* les conflits ;
* les erreurs ;
* la personne ayant validé ;
* la version du mécanisme.

## Règles de priorité

Lorsque plusieurs sources proposent une valeur différente, la règle de priorité doit être définie.

### Stratégies possibles

#### Source principale prioritaire

La source déclarée comme autorité l’emporte.

#### Version la plus récente

La version la plus récente l’emporte.

Cette règle est risquée lorsque :

* les horloges ne sont pas synchronisées ;
* la dernière modification est erronée ;
* une ancienne donnée a été restaurée ;
* la date n’est pas fiable.

#### Version la plus élevée

Une version ou un compteur de révision détermine la priorité.

#### Fusion automatique

Les changements portant sur des parties distinctes peuvent être combinés.

#### Validation humaine

Un humain choisit la version correcte.

#### Refus

Aucune modification n’est appliquée tant que le conflit n’est pas résolu.

La stratégie doit être définie par type de donnée lorsque toutes les données ne peuvent pas suivre la même règle.

## Conflits

Un conflit existe lorsque plusieurs modifications incompatibles concernent le même élément ou lorsque la source correcte ne peut pas être déterminée.

### Exemples

* le même texte est modifié différemment dans deux sources ;
* une source modifie un élément pendant qu’une autre le supprime ;
* deux identifiants désignent potentiellement le même objet ;
* une donnée distante est plus récente mais invalide ;
* une relation pointe vers un élément absent ;
* deux sources se déclarent toutes deux comme autorité.

### Comportement attendu

Un conflit doit :

* être signalé ;
* rester visible ;
* conserver les versions concernées ;
* empêcher la perte silencieuse d’une version ;
* être résolu selon une règle ou une validation explicite.

Un conflit non résolu ne doit pas disparaître simplement parce qu’un nouveau cycle de synchronisation a été lancé.

## Suppressions

Une absence ne doit pas être confondue automatiquement avec une suppression.

Le projet doit distinguer :

* élément temporairement inaccessible ;
* élément filtré ;
* élément renommé ;
* élément déplacé ;
* élément supprimé ;
* erreur de lecture ;
* source partiellement disponible.

### Suppression douce

L’élément est marqué comme supprimé ou archivé.

### Suppression définitive

L’élément est réellement effacé.

Elle peut nécessiter :

* une validation ;
* un délai ;
* une sauvegarde ;
* une corbeille ;
* une trace historique ;
* une confirmation renforcée.

## Renommages et déplacements

Un renommage ne doit pas être détecté uniquement comme une suppression suivie d’un ajout lorsque le projet peut raisonnablement reconnaître l’identité de l’élément.

Critères possibles :

* identifiant stable ;
* empreinte identique ;
* historique ;
* relation connue ;
* correspondance manuelle.

Une reconnaissance incertaine doit être signalée comme hypothèse ou conflit.

## Synchronisation partielle

Le projet peut synchroniser uniquement :

* certaines catégories ;
* certains utilisateurs ;
* une période ;
* un dossier ;
* une région ;
* une version ;
* les changements depuis un point donné.

La portée réelle doit être visible.

Une synchronisation partielle ne doit pas être présentée comme une synchronisation complète.

## Filtres

Les filtres doivent être documentés.

Exemples :

* types exclus ;
* dossiers ignorés ;
* statuts non synchronisés ;
* données trop anciennes ;
* données confidentielles ;
* taille maximale ;
* éléments archivés.

Un filtre ne doit pas masquer silencieusement une donnée attendue.

## Transformation des données

Lorsque les sources utilisent des formats différents, une transformation peut être nécessaire.

Elle doit préciser :

* la correspondance des champs ;
* les conversions ;
* les valeurs par défaut ;
* les pertes possibles ;
* les erreurs ;
* les données non prises en charge ;
* le sens inverse éventuel.

Une transformation avec perte doit être signalée avant application.

## Synchronisation et données personnelles

Le mécanisme doit respecter :

* la minimisation ;
* les autorisations ;
* les finalités ;
* les durées de conservation ;
* la suppression ;
* la localisation des données ;
* les transferts externes ;
* la journalisation proportionnée.

Une donnée supprimée pour des raisons légitimes ne doit pas être recréée automatiquement depuis une ancienne copie sans règle explicite.

## Synchronisation hors ligne

Un fonctionnement hors ligne peut créer plusieurs versions concurrentes.

Le projet doit préciser :

* la durée possible hors ligne ;
* les données modifiables ;
* l’identifiant des modifications ;
* la reprise de connexion ;
* la gestion des conflits ;
* les limites de volume ;
* les données non disponibles hors ligne.

## Service externe indisponible

L’indisponibilité d’un service ne doit pas être interprétée comme une suppression de ses données.

Le projet doit prévoir :

* le délai d’attente ;
* les nouvelles tentatives ;
* le mode dégradé ;
* la file d’attente ;
* le message utilisateur ;
* la reprise ;
* l’abandon éventuel.

## Idempotence

Lorsque cela est attendu, rejouer la même synchronisation ne doit pas produire de nouveaux changements artificiels.

### Exemple

```text
Même état source + même état cible + même configuration
→ aucun nouveau changement métier
```

Les journaux d’exécution peuvent toutefois enregistrer une nouvelle tentative.

## Déterminisme

Une même comparaison entre les mêmes états doit produire le même ensemble logique de différences.

Les éléments variables doivent être séparés :

* heure d’exécution ;
* durée ;
* identifiant technique du cycle ;
* ordre des réponses réseau ;
* métadonnées temporaires.

## Transactions

Pour une opération critique, le projet doit définir si les changements sont :

* appliqués entièrement ;
* appliqués partiellement ;
* annulés en cas d’erreur ;
* repris après interruption.

### Tout ou rien

Tous les changements sont appliqués ou aucun.

### Partiel contrôlé

Les éléments valides sont appliqués, les autres sont signalés.

Le comportement choisi doit être connu avant l’exécution.

## Retour arrière

Selon le risque, la synchronisation peut prévoir :

* une sauvegarde préalable ;
* une version précédente ;
* un journal inverse ;
* une transaction ;
* une corbeille ;
* une commande d’annulation ;
* une procédure manuelle.

Un retour arrière impossible doit être signalé avant une opération destructive.

## Historique

L’historique peut prendre différentes formes.

### Journal append-only

Les événements sont ajoutés sans réécrire les précédents.

### Versions complètes

Chaque état important est conservé.

### Instantanés

Des états complets sont conservés à certains moments.

### Journal de différences

Seules les modifications sont enregistrées.

### Historique métier

Les changements importants sont enregistrés dans un format compréhensible par les utilisateurs.

Le mode choisi doit être proportionné au besoin, au volume et à la criticité.

## Journal de synchronisation

Un journal peut contenir :

| Champ         | Rôle                       |
| ------------- | -------------------------- |
| Cycle         | identifiant de l’opération |
| Début         | moment de début            |
| Fin           | moment de fin              |
| Source        | origine                    |
| Cible         | destination                |
| Statut        | réussi, partiel, échoué    |
| Ajouts        | nombre                     |
| Modifications | nombre                     |
| Suppressions  | nombre                     |
| Conflits      | nombre                     |
| Erreurs       | nombre                     |
| Validation    | acteur ou règle            |

Le journal ne doit pas exposer inutilement des secrets ou le contenu complet de données sensibles.

## États possibles d’un cycle

* préparé ;
* en cours ;
* en attente de validation ;
* appliqué ;
* partiellement appliqué ;
* échoué ;
* annulé ;
* en conflit ;
* restauré.

Un état final doit refléter ce qui s’est réellement produit.

## Gestion des erreurs

Une erreur doit préciser autant que possible :

* la source ;
* la cible ;
* l’élément ;
* l’étape ;
* la gravité ;
* la conséquence ;
* le caractère récupérable ;
* les changements déjà appliqués ;
* l’action attendue.

Une erreur de synchronisation ne doit pas être masquée derrière un statut général de réussite.

## Mode simulation

Une synchronisation importante peut proposer un mode de simulation.

Ce mode doit :

* comparer les états ;
* produire les changements prévus ;
* signaler les conflits ;
* ne rien modifier ;
* utiliser autant que possible les mêmes règles que l’application réelle.

Un mode de simulation ne garantit pas que l’application réelle sera exempte d’erreurs externes.

## Validation humaine

Une validation doit préciser :

* l’étendue ;
* les changements approuvés ;
* les changements rejetés ;
* l’acteur ;
* le moment ;
* les réserves éventuelles.

Une validation globale ne doit pas être supposée couvrir des changements apparus après sa réalisation.

## Automatisation

Une application automatique est acceptable lorsque :

* la règle est explicite ;
* le risque est faible ;
* le changement est réversible ou maîtrisé ;
* les erreurs restent visibles ;
* les conflits sont bloqués ;
* les données sensibles sont protégées ;
* la source d’autorité est claire.

L’automatisation ne doit pas remplacer silencieusement une décision humaine encore nécessaire.

## Invariants

### S1 — Sources identifiées

Les sources participant à la synchronisation sont connues.

### S2 — Autorité définie

La source d’autorité ou la règle de priorité est définie pour les données importantes.

### S3 — Observation séparée de l’application

La détection d’un changement ne modifie pas automatiquement les sources.

### S4 — Absence distincte de suppression

Une donnée introuvable n’est pas considérée comme supprimée sans preuve ou règle explicite.

### S5 — Conflits visibles

Un conflit non résolu ne doit pas être masqué ou supprimé.

### S6 — Pas de perte silencieuse

Une version divergente ne doit pas être écrasée sans règle ou validation.

### S7 — Résultats partiels signalés

Une synchronisation partielle ne doit pas être présentée comme totalement réussie.

### S8 — Historique proportionné

Les opérations importantes conservent une trace adaptée.

### S9 — Erreurs visibles

Une erreur ne doit pas être avalée ou convertie en fausse réussite.

### S10 — Application vérifiée

Une synchronisation n’est pas déclarée réussie avant contrôle du résultat.

### S11 — Filtres déclarés

Les exclusions et limites de synchronisation sont connues.

### S12 — Données sensibles protégées

La synchronisation respecte les règles de sécurité et de confidentialité.

### S13 — Rejeu maîtrisé

Rejouer une opération identique ne doit pas créer artificiellement de nouvelles données lorsque l’idempotence est attendue.

### S14 — Validation préservée

Une modification destructive ou conflictuelle ne doit pas être appliquée sans la validation prévue.

## Exemple

Une application locale synchronise des contacts avec un service distant.

Le service distant fait autorité pour :

* l’identifiant ;
* l’état du compte.

L’application locale peut modifier :

* le nom d’affichage ;
* les notes personnelles.

Lorsqu’un même nom est modifié localement et à distance :

* les deux valeurs sont conservées ;
* le changement est marqué `CONFLIT` ;
* aucune version n’écrase l’autre ;
* l’utilisateur choisit la valeur à conserver.

Une note locale qui n’est jamais destinée au service distant reste exclue de la synchronisation.

## Contre-exemple

Une synchronisation compare uniquement les dates des fichiers.

Elle considère toujours le fichier le plus récent comme correct et :

* écrase l’autre version ;
* supprime les fichiers absents ;
* ignore les erreurs de connexion ;
* ne conserve aucun historique ;
* ne signale aucun conflit.

Ce comportement peut entraîner une perte silencieuse de données et viole notamment S2, S4, S5, S6, S8 et S9.

## Cas limites

### Premier cycle

En l’absence d’état précédent, le projet doit préciser si :

* tous les éléments sont considérés comme nouveaux ;
* la source d’autorité remplace la cible ;
* une importation initiale est proposée ;
* une validation est requise.

### Suppression puis réapparition

L’historique doit permettre de distinguer :

* une restauration ;
* une recréation ;
* un retard de synchronisation ;
* une erreur de disponibilité.

### Modification simultanée

Deux changements sur le même élément doivent être comparés selon une stratégie explicite.

### Changement d’identifiant

Une modification d’identifiant peut être interprétée comme :

* un renommage ;
* une suppression et un ajout ;
* une migration ;
* un conflit.

### Horloges différentes

Les dates de modification peuvent être peu fiables.

Une autre méthode de versionnement peut être nécessaire.

### Synchronisation interrompue

Le projet doit connaître :

* ce qui a déjà été appliqué ;
* ce qui reste à appliquer ;
* si une reprise est possible ;
* si une restauration est nécessaire.

### Plusieurs conflits indépendants

Un conflit sur un élément ne doit pas nécessairement bloquer les changements indépendants, sauf si l’opération exige une transaction globale.

### Données très volumineuses

Le projet peut utiliser :

* des lots ;
* des curseurs ;
* des empreintes ;
* des pages ;
* des synchronisations incrémentales ;
* des limites explicites.

## Critères d’acceptation

La synchronisation est suffisamment définie lorsque :

* les sources sont identifiées ;
* le sens de synchronisation est connu ;
* la source d’autorité est définie ;
* les types de changement sont décrits ;
* les règles de priorité sont explicites ;
* les conflits sont détectés ;
* les suppressions sont traitées distinctement des absences ;
* les validations nécessaires sont identifiées ;
* le comportement automatique est encadré ;
* l’historique est défini ;
* les erreurs et résultats partiels sont visibles ;
* les règles de reprise et de retour arrière sont connues lorsque nécessaires ;
* les données sensibles sont protégées ;
* les invariants sont vérifiables.

## Questions de contrôle

1. Quelles sources sont synchronisées ?
2. Quelle source fait autorité ?
3. Le flux est-il unidirectionnel ou bidirectionnel ?
4. Qu’est-ce qui déclenche la synchronisation ?
5. Comment un changement est-il détecté ?
6. Comment distingue-t-on une absence d’une suppression ?
7. Comment reconnaît-on un renommage ?
8. Quelles modifications peuvent être appliquées automatiquement ?
9. Quelles modifications nécessitent une validation ?
10. Que se passe-t-il en cas de conflit ?
11. Les deux versions sont-elles conservées ?
12. Un conflit non résolu reste-t-il visible ?
13. Que se passe-t-il si une source est indisponible ?
14. La synchronisation peut-elle être partielle ?
15. Les filtres sont-ils documentés ?
16. Une opération peut-elle être rejouée sans créer de doublons ?
17. Que se passe-t-il en cas d’interruption ?
18. Un retour arrière est-il possible ?
19. Quel historique est conservé ?
20. Les journaux contiennent-ils des données sensibles ?
21. Comment vérifie-t-on que la synchronisation a réellement réussi ?
22. Le mécanisme est-il proportionné au besoin ?

## Références

* `01_CONSTITUTION_0.md`
* `04_ARCHITECTURE_0.md`
* `05_MODELES_DE_DONNEES_0.md`
* `09_EXPORTS_0.md`
* `12_SECURITY_0.md`
* `15_TESTS_0.md`
* `16_QUALITY_GATE_0.md`
* `18_INTERFACES_0.md`
* `19_ARCHITECTURE_DECISIONS_0.md`
* `21_ANTI_PATTERNS.md`
* `25_PARKING_0.md`
* `29_TIMELINE_SPEC_0.md`
* `32_CHARTE_DONNEES_0.md`

<!-- Règles universelles de comparaison, synchronisation, résolution des conflits et conservation de l’historique. -->
