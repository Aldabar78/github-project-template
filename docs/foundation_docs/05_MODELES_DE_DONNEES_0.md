# 05_MODELES_DE_DONNEES

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** modèles, responsabilités et contrats de données du projet

## Objectif

Définir les principales données manipulées par le projet, leur structure, leur rôle, leur origine et leurs règles de gestion.

Ce document doit permettre de comprendre :

* quelles données existent ;
* pourquoi elles existent ;
* qui les produit ;
* qui peut les modifier ;
* où elles sont conservées ;
* comment elles circulent ;
* quelle donnée fait autorité ;
* quelles règles doivent toujours être respectées.

Les détails purement techniques de sérialisation, d’API ou de stockage peuvent être décrits dans les documents spécialisés.

## Périmètre

Ce document contient :

* les grandes catégories de données ;
* les entités principales ;
* leurs champs importants ;
* les relations entre les données ;
* les règles de validation ;
* les sources d’autorité ;
* les règles de conservation ;
* les contraintes de confidentialité ;
* les invariants de cohérence.

Il ne contient pas nécessairement :

* le schéma complet de la base de données ;
* les requêtes ;
* les signatures d’API ;
* les détails d’implémentation ;
* les procédures de migration détaillées ;
* les règles métier sans lien direct avec les données.

## Principes

### 1. Une donnée doit avoir une utilité

Aucune donnée ne doit être collectée, créée ou conservée sans raison identifiable.

Pour chaque donnée importante, le projet doit pouvoir préciser :

* son utilité ;
* son origine ;
* son responsable ;
* sa durée de conservation ;
* son niveau de sensibilité ;
* les usages autorisés.

### 2. Une source d’autorité identifiable

Lorsqu’une même information existe à plusieurs endroits, une source d’autorité doit être définie.

Les autres copies doivent être considérées comme :

* des représentations ;
* des caches ;
* des exports ;
* des index ;
* des copies de travail ;
* des archives.

Une copie ne doit pas devenir implicitement la source principale.

### 3. Séparer les données des représentations

Une donnée métier ne doit pas être confondue avec sa présentation.

Exemples :

* une date reste une date, indépendamment de son affichage ;
* un montant reste une valeur numérique, indépendamment du symbole affiché ;
* un statut reste une valeur définie, indépendamment de sa couleur ;
* un document original reste distinct de sa conversion ou de son résumé.

### 4. Validation explicite

Toute donnée reçue depuis une source externe doit être considérée comme non fiable tant qu’elle n’a pas été vérifiée.

La validation peut concerner :

* le type ;
* le format ;
* la présence ;
* la longueur ;
* les valeurs autorisées ;
* les relations ;
* l’unicité ;
* la cohérence ;
* les autorisations.

### 5. Minimisation

Le projet ne doit manipuler que les données réellement nécessaires à son fonctionnement.

Une donnée sensible ou personnelle ne doit pas être conservée simplement parce qu’elle pourrait être utile plus tard.

### 6. Traçabilité proportionnée

Les modifications importantes doivent pouvoir être comprises.

Selon le projet, il peut être nécessaire de conserver :

* l’auteur d’une modification ;
* la date ;
* l’ancienne valeur ;
* la nouvelle valeur ;
* la raison ;
* la source ;
* le statut de validation.

Cette traçabilité doit rester proportionnée au besoin et à la sensibilité des données.

### 7. Données déterministes et métadonnées variables

Les données décrivant un même objet doivent rester stables lorsqu’aucune information réelle n’a changé.

Les métadonnées variables, comme :

* la date de consultation ;
* la date de génération ;
* l’identifiant d’exécution ;
* le temps de traitement ;

doivent être distinguées des données métier.

### 8. Pas de mutation silencieuse

Une donnée importante ne doit pas être modifiée sans que le changement soit identifiable.

Selon le projet, une modification peut :

* remplacer la valeur courante ;
* créer une nouvelle version ;
* produire un événement ;
* conserver un historique ;
* nécessiter une validation.

La méthode choisie doit être documentée.

## Catégories de données

Lister les grandes catégories manipulées par le projet.

| Catégorie            | Description                                     | Exemple                     | Sensibilité               |
| -------------------- | ----------------------------------------------- | --------------------------- | ------------------------- |
| Données métier       | Données nécessaires au fonctionnement principal | [exemple]                   | Faible / moyenne / élevée |
| Données utilisateur  | Données liées à un utilisateur                  | [exemple]                   | Faible / moyenne / élevée |
| Données techniques   | Données nécessaires à l’exécution               | journaux, configuration     | Faible / moyenne          |
| Données de référence | Données servant de base commune                 | catalogue, liste officielle | Faible / moyenne          |
| Métadonnées          | Données décrivant d’autres données              | date, origine, format       | Variable                  |
| Données temporaires  | Données utilisées pendant un traitement         | cache, brouillon            | Variable                  |
| Données d’audit      | Données retraçant les actions importantes       | historique, événements      | Moyenne / élevée          |
| Données externes     | Données reçues depuis un autre système          | API, fichier importé        | Variable                  |

Toutes ces catégories ne sont pas obligatoires.

## Modèles principaux

Chaque donnée structurante doit être décrite selon le modèle suivant.

### `[NomDuModele]`

**Rôle :** [description courte de la donnée]

**Source d’autorité :** [fichier, base, service, personne ou système]

**Responsable :** [acteur ou composant responsable]

**Cycle de vie :**

```text
Création → validation → utilisation → modification éventuelle → archivage ou suppression
```

| Champ       | Type logique                               | Obligatoire | Rôle              |  Sensible | Modifiable |
| ----------- | ------------------------------------------ | ----------: | ----------------- | --------: | ---------: |
| `id`        | identifiant                                |         Oui | Identifie l’objet |       Non |        Non |
| `[champ_1]` | texte / nombre / date / booléen / relation |   Oui / Non | [rôle]            | Oui / Non |  Oui / Non |
| `[champ_2]` | texte / nombre / date / booléen / relation |   Oui / Non | [rôle]            | Oui / Non |  Oui / Non |
| `[champ_3]` | texte / nombre / date / booléen / relation |   Oui / Non | [rôle]            | Oui / Non |  Oui / Non |

**Règles de validation :**

* [règle]
* [règle]
* [règle]

**Relations :**

* [relation avec un autre modèle]
* [relation avec un autre modèle]

**Cas particuliers :**

* [cas]
* [cas]

Répéter cette section pour chaque modèle principal.

## Types logiques

Les types doivent être décrits indépendamment de la technologie utilisée.

Types génériques possibles :

* texte ;
* texte long ;
* entier ;
* nombre décimal ;
* montant ;
* booléen ;
* date ;
* date et heure ;
* durée ;
* identifiant ;
* statut ;
* énumération ;
* adresse ;
* coordonnées ;
* fichier ;
* image ;
* document ;
* liste ;
* objet ;
* relation ;
* donnée chiffrée ;
* secret ;
* valeur inconnue ou absente.

Le type technique réel peut être précisé dans l’implémentation.

## Identifiants

Chaque entité importante doit posséder un identifiant adapté.

### Types possibles

* identifiant interne ;
* identifiant naturel ;
* identifiant externe ;
* identifiant composite ;
* identifiant généré ;
* empreinte de contenu ;
* chemin ou nom unique.

### Règles

* Un identifiant stable ne doit pas changer sans nécessité.
* Un identifiant externe ne doit pas être utilisé comme clé unique sans vérifier sa stabilité.
* Les identifiants sensibles ne doivent pas être exposés inutilement.
* Deux objets distincts ne doivent pas recevoir le même identifiant.
* Un identifiant supprimé ne doit pas être réutilisé si cela crée une ambiguïté historique.

## Valeurs absentes

Le projet doit distinguer, lorsque cela est utile :

* valeur inconnue ;
* valeur non renseignée ;
* valeur inexistante ;
* valeur non applicable ;
* valeur supprimée ;
* valeur en attente ;
* valeur invalide.

Une chaîne vide, zéro ou `false` ne doivent pas être utilisés pour représenter arbitrairement tous les cas d’absence.

## Statuts

Les statuts doivent être définis par une liste explicite.

### Exemple

| Statut     | Signification             | Transition possible vers |
| ---------- | ------------------------- | ------------------------ |
| `draft`    | Brouillon                 | `pending`, `cancelled`   |
| `pending`  | En attente de validation  | `approved`, `rejected`   |
| `approved` | Validé                    | `archived`               |
| `rejected` | Refusé                    | `draft`, `archived`      |
| `archived` | Conservé hors usage actif | —                        |

Les transitions impossibles doivent être empêchées ou signalées.

## Relations entre données

Décrire les principales relations.

| Modèle source | Relation  | Modèle cible | Cardinalité           | Suppression |
| ------------- | --------- | ------------ | --------------------- | ----------- |
| [Modèle A]    | possède   | [Modèle B]   | 1 à plusieurs         | [règle]     |
| [Modèle A]    | référence | [Modèle C]   | plusieurs à 1         | [règle]     |
| [Modèle B]    | associé à | [Modèle D]   | plusieurs à plusieurs | [règle]     |

### Cardinalités

* un à un ;
* un à plusieurs ;
* plusieurs à un ;
* plusieurs à plusieurs ;
* relation optionnelle.

### Règles de suppression possibles

* interdire la suppression ;
* supprimer les dépendances ;
* conserver les dépendances ;
* anonymiser ;
* détacher la relation ;
* archiver ;
* demander une validation.

Les suppressions en cascade doivent être utilisées avec prudence.

## Données calculées

Une donnée calculée doit être distinguée d’une donnée saisie.

Pour chaque donnée calculée, préciser :

* les données sources ;
* la règle de calcul ;
* le moment du calcul ;
* les règles d’arrondi ;
* le comportement en cas de donnée manquante ;
* la nécessité ou non de la conserver.

### Exemple

| Donnée calculée | Sources                | Règle             |   Stockée |
| --------------- | ---------------------- | ----------------- | --------: |
| `[total]`       | `[prix]`, `[quantité]` | `prix × quantité` | Oui / Non |

Une valeur recalculable ne doit pas être dupliquée sans raison.

## Métadonnées

Les métadonnées doivent être clairement distinguées des données principales.

Exemples :

| Métadonnée   | Rôle                              | Fait autorité |
| ------------ | --------------------------------- | ------------: |
| `created_at` | Date de création                  |     Oui / Non |
| `updated_at` | Date de dernière modification     |     Oui / Non |
| `created_by` | Auteur de la création             |     Oui / Non |
| `source`     | Origine de la donnée              |     Oui / Non |
| `version`    | Version du modèle ou de la donnée |     Oui / Non |
| `checksum`   | Vérification d’intégrité          |     Oui / Non |

Une date d’exécution ne doit pas modifier artificiellement l’identité d’une donnée stable.

## Historique et versionnement

Préciser si les modifications doivent être conservées.

### Modes possibles

#### État courant uniquement

Seule la dernière valeur est conservée.

Adapté aux données simples et non critiques.

#### Historique des modifications

Chaque changement important est enregistré.

Adapté aux données nécessitant une traçabilité.

#### Versionnement complet

Chaque version reste consultable.

Adapté aux documents, décisions, contrats ou contenus sensibles.

#### Journal d’événements

Chaque action produit un événement immuable.

Adapté aux systèmes nécessitant un audit précis.

### Règles à définir

* quelles données sont versionnées ;
* qui peut modifier ;
* qui peut consulter l’historique ;
* combien de temps il est conservé ;
* comment une correction est effectuée ;
* si une version peut être restaurée.

## Import

Les données importées doivent être contrôlées avant leur intégration.

### Vérifications possibles

* format du fichier ;
* encodage ;
* colonnes attendues ;
* types ;
* valeurs obligatoires ;
* doublons ;
* références inconnues ;
* données sensibles ;
* taille ;
* provenance ;
* cohérence avec les données existantes.

### Résultat d’un import

L’import doit distinguer :

* les éléments acceptés ;
* les éléments ignorés ;
* les éléments corrigés ;
* les éléments rejetés ;
* les avertissements ;
* les erreurs bloquantes.

Un import partiel ne doit pas être présenté comme entièrement réussi.

## Export

Les exports doivent préciser :

* les données incluses ;
* les données exclues ;
* le format ;
* l’encodage ;
* le niveau de confidentialité ;
* la date ou version ;
* la possibilité de réimporter ;
* les transformations appliquées.

Un export ne doit pas exposer involontairement :

* des secrets ;
* des mots de passe ;
* des jetons ;
* des données personnelles inutiles ;
* des identifiants internes sensibles ;
* des informations techniques non destinées au public.

## Données personnelles et sensibles

Chaque donnée personnelle ou sensible doit être identifiée.

| Donnée   | Finalité   | Base ou justification | Accès     | Conservation | Suppression |
| -------- | ---------- | --------------------- | --------- | ------------ | ----------- |
| [Donnée] | [Finalité] | [Justification]       | [Acteurs] | [Durée]      | [Règle]     |

### Catégories à surveiller

* identité ;
* coordonnées ;
* localisation ;
* données financières ;
* données de santé ;
* données scolaires ;
* données professionnelles ;
* données de connexion ;
* contenu privé ;
* données relatives à des mineurs ;
* secrets techniques.

Les exigences détaillées sont définies dans les documents consacrés aux données, à la sécurité et à la conformité.

## Secrets

Les secrets ne doivent pas être traités comme des données ordinaires.

Exemples :

* mots de passe ;
* clés privées ;
* jetons ;
* clés d’API ;
* certificats ;
* identifiants de connexion ;
* réponses de récupération.

### Règles générales

* ne pas les conserver dans le code ;
* ne pas les publier dans le dépôt ;
* limiter leur accès ;
* permettre leur rotation ;
* éviter leur affichage dans les journaux ;
* les chiffrer lorsque cela est nécessaire ;
* les supprimer lorsqu’ils ne sont plus utiles.

## Stockage

Pour chaque catégorie importante, préciser l’emplacement principal.

| Donnée     | Stockage                 | Format   | Chiffrement | Sauvegarde |
| ---------- | ------------------------ | -------- | ----------: | ---------: |
| [Donnée 1] | [Base, fichier, service] | [Format] |   Oui / Non |  Oui / Non |
| [Donnée 2] | [Base, fichier, service] | [Format] |   Oui / Non |  Oui / Non |

Le choix technique détaillé appartient à l’architecture ou à la documentation d’implémentation.

## Conservation

Les durées de conservation doivent être proportionnées au besoin.

| Catégorie   | Durée active | Archivage | Suppression |
| ----------- | ------------ | --------- | ----------- |
| [Catégorie] | [Durée]      | [Règle]   | [Règle]     |

Une durée indéfinie doit être explicitement justifiée.

## Suppression

La suppression peut prendre plusieurs formes :

* suppression immédiate ;
* suppression différée ;
* archivage ;
* anonymisation ;
* pseudonymisation ;
* désactivation ;
* retrait de l’usage actif.

Le comportement choisi doit être clair pour l’utilisateur et les administrateurs.

## Qualité des données

La qualité peut être évaluée selon :

* complétude ;
* exactitude ;
* cohérence ;
* fraîcheur ;
* unicité ;
* validité ;
* traçabilité ;
* disponibilité.

| Critère    | Attente   | Contrôle   |
| ---------- | --------- | ---------- |
| Complétude | [attente] | [contrôle] |
| Cohérence  | [attente] | [contrôle] |
| Unicité    | [attente] | [contrôle] |
| Fraîcheur  | [attente] | [contrôle] |

## Invariants

### D1 — Utilité identifiable

Toute donnée conservée possède une finalité connue.

### D2 — Source d’autorité définie

Toute donnée importante possède une source principale identifiable.

### D3 — Validation des entrées

Aucune donnée externe n’est considérée comme fiable sans contrôle adapté.

### D4 — Types cohérents

Une même donnée conserve une signification et un type logique stables.

### D5 — Identifiants uniques

Deux objets distincts ne partagent pas le même identifiant principal.

### D6 — Relations valides

Aucune relation ne référence volontairement un objet inexistant, sauf cas explicitement autorisé.

### D7 — Données sensibles identifiées

Les données personnelles, sensibles ou secrètes sont clairement distinguées.

### D8 — Absence de secret dans les sorties publiques

Aucun secret ne doit apparaître dans un export, un journal ou un dépôt public.

### D9 — Modifications traçables

Les modifications critiques sont enregistrées selon la politique du projet.

### D10 — Suppression cohérente

Une suppression ne doit pas créer de données incohérentes ou orphelines sans règle explicite.

### D11 — Métadonnées séparées

Les métadonnées d’exécution ne modifient pas artificiellement l’identité des données métier.

### D12 — Documentation synchronisée

Toute modification structurante d’un modèle entraîne la mise à jour des interfaces, migrations, tests et documents concernés.

## Exemple

Un projet gère des utilisateurs et des commandes.

### `Utilisateur`

| Champ        | Type logique         | Obligatoire | Rôle                            |
| ------------ | -------------------- | ----------: | ------------------------------- |
| `id`         | identifiant          |         Oui | Identifiant interne stable      |
| `nom`        | texte                |         Oui | Nom affiché                     |
| `email`      | adresse électronique |         Oui | Contact et connexion            |
| `statut`     | énumération          |         Oui | `actif`, `suspendu`, `supprimé` |
| `created_at` | date et heure        |         Oui | Date de création                |

### `Commande`

| Champ            | Type logique  | Obligatoire | Rôle                    |
| ---------------- | ------------- | ----------: | ----------------------- |
| `id`             | identifiant   |         Oui | Identifiant de commande |
| `utilisateur_id` | relation      |         Oui | Utilisateur concerné    |
| `montant`        | montant       |         Oui | Total validé            |
| `statut`         | énumération   |         Oui | État de la commande     |
| `created_at`     | date et heure |         Oui | Date de création        |

Une commande doit toujours référencer un utilisateur existant ou un utilisateur anonymisé conservé pour des raisons historiques.

## Contre-exemple

Une application stocke dans une seule colonne texte :

```text
"Jean Dupont, commande payée, 42,50 €, créée hier"
```

Cette donnée mélange :

* l’identité ;
* le statut ;
* le montant ;
* la date ;
* la présentation.

Elle devient difficile à :

* valider ;
* rechercher ;
* modifier ;
* traduire ;
* auditer ;
* exporter.

Les données doivent être séparées selon leur rôle.

## Cas limites

### Donnée inconnue

Lorsqu’une valeur n’est pas connue, le projet doit utiliser une représentation explicite plutôt qu’une valeur arbitraire.

### Doublon probable

Deux enregistrements ressemblants ne doivent pas être fusionnés automatiquement sans règle fiable ou validation humaine.

### Donnée externe modifiée

Lorsqu’une source externe change, le projet doit définir s’il :

* met à jour automatiquement ;
* demande une validation ;
* conserve l’ancienne version ;
* signale le conflit.

### Suppression d’un objet référencé

Le projet doit choisir entre :

* empêcher la suppression ;
* supprimer les dépendances ;
* anonymiser ;
* archiver ;
* conserver une référence historique.

### Changement de type

La transformation d’un champ, par exemple de texte vers nombre, doit prévoir :

* la migration ;
* les valeurs incompatibles ;
* les tests ;
* le retour arrière éventuel ;
* la mise à jour des interfaces.

### Donnée très volumineuse

Les fichiers, images ou contenus importants peuvent être stockés séparément des métadonnées.

### Date et heure

Le projet doit préciser :

* le fuseau de référence ;
* le format de stockage ;
* le format d’affichage ;
* la gestion de l’heure d’été ;
* la différence entre date métier et date technique.

## Critères d’acceptation

Les modèles de données sont suffisamment définis lorsque :

* les principales entités sont identifiées ;
* leurs responsabilités sont claires ;
* les champs essentiels sont décrits ;
* les types logiques sont cohérents ;
* les relations sont documentées ;
* les sources d’autorité sont connues ;
* les statuts et transitions sont définis ;
* les données personnelles et sensibles sont identifiées ;
* les règles de validation sont précisées ;
* les règles d’import et d’export sont connues ;
* les règles de conservation et de suppression sont définies ;
* les invariants sont vérifiables ;
* un tiers peut comprendre les données sans lire toute l’implémentation.

## Questions de contrôle

1. Quelles sont les données indispensables au projet ?
2. Pourquoi chaque donnée est-elle conservée ?
3. Quelle est la source d’autorité ?
4. Qui peut créer, consulter, modifier ou supprimer la donnée ?
5. Les types sont-ils clairement définis ?
6. Les valeurs absentes sont-elles correctement représentées ?
7. Les statuts et transitions sont-ils explicites ?
8. Les relations sont-elles cohérentes ?
9. Les données calculées doivent-elles réellement être stockées ?
10. Quelles données sont personnelles, sensibles ou secrètes ?
11. Quelles données peuvent quitter le système ?
12. Combien de temps doivent-elles être conservées ?
13. Que se passe-t-il lors d’une suppression ?
14. Les imports sont-ils validés ?
15. Les exports excluent-ils les données inutiles ou sensibles ?
16. Les modifications importantes sont-elles traçables ?
17. Une migration est-elle nécessaire en cas d’évolution ?
18. Les tests couvrent-ils les invariants principaux ?

## Références

* `01_CONSTITUTION`
* `03_RESULTAT_ATTENDU`
* `04_ARCHITECTURE`
* `09_EXPORTS`
* `12_SECURITE`
* `15_TESTS`
* `18_INTERFACES`
* `28_LOG_SPEC`
* `32_CHARTE_DONNEES`

<!-- Modèles, responsabilités, relations, cycle de vie et règles de gestion des données du projet. -->
