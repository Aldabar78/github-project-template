# 15_TESTS

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** stratégie générale de vérification et de tests du projet

## Objectif

Définir comment le projet vérifie que ses comportements, résultats et contraintes sont respectés.

Les tests doivent permettre de :

* confirmer que le résultat attendu est produit ;
* détecter les erreurs ;
* éviter les régressions ;
* vérifier les cas limites ;
* contrôler les règles de sécurité ;
* valider les interfaces ;
* vérifier les données ;
* faciliter les évolutions ;
* démontrer qu’une fonctionnalité peut être considérée comme terminée.

Un comportement important ne doit pas être considéré comme fiable uniquement parce qu’il a fonctionné une fois.

## Applicabilité

Ce document s’applique notamment :

* aux logiciels ;
* aux sites internet ;
* aux API ;
* aux scripts ;
* aux bibliothèques ;
* aux extensions ;
* aux infrastructures ;
* aux bases de données ;
* aux imports et exports ;
* aux automatisations ;
* aux interfaces utilisateur ;
* aux projets documentaires nécessitant une validation structurée ;
* aux projets matériels ou mixtes.

La nature des tests doit être adaptée au projet.

Un projet sans code peut utiliser :

* des relectures ;
* des contrôles documentaires ;
* des simulations ;
* des check-lists ;
* des validations humaines ;
* des essais terrain ;
* des comparaisons ;
* des tests d’usage.

## Périmètre

Ce document définit :

* les principes généraux de test ;
* les niveaux de test ;
* les catégories de cas à couvrir ;
* les responsabilités ;
* l’organisation des tests ;
* les données de test ;
* la gestion des régressions ;
* les critères d’acceptation ;
* les preuves attendues.

Il ne contient pas nécessairement :

* tous les scénarios détaillés ;
* toutes les commandes d’exécution ;
* le code des tests ;
* les résultats de chaque campagne ;
* les procédures propres à chaque environnement.

Ces éléments peuvent être conservés dans :

* les fichiers de test ;
* les check-lists ;
* les rapports ;
* les documents spécialisés ;
* le système d’intégration continue.

## Principe général

Toute fonction ou capacité importante doit être vérifiée selon plusieurs situations.

### Cas minimaux

Pour chaque comportement important, examiner au minimum :

* le cas normal ;
* le cas vide ;
* le cas invalide ;
* le cas limite ;
* le cas d’erreur ;
* le cas non autorisé, lorsque pertinent.

### Exemple

Pour un formulaire :

| Cas                      | Résultat attendu            |
| ------------------------ | --------------------------- |
| Données valides          | enregistrement réussi       |
| Champ facultatif vide    | enregistrement accepté      |
| Champ obligatoire vide   | erreur explicite            |
| Format invalide          | refus sans perte de données |
| Valeur maximale          | traitement conforme         |
| Utilisateur non autorisé | accès refusé                |

## Objectifs des tests

La stratégie de tests doit permettre de vérifier notamment :

### Fonctionnement

Le projet produit le résultat attendu.

### Non-régression

Une modification ne casse pas un comportement précédemment validé.

### Sécurité

Les entrées malveillantes, accès interdits et situations dangereuses sont traités correctement.

### Intégrité des données

Les données restent cohérentes avant, pendant et après une opération.

### Compatibilité

Le projet fonctionne dans les environnements, versions ou formats annoncés.

### Utilisabilité

L’utilisateur peut comprendre et accomplir les actions prévues.

### Performance

Les temps, volumes et ressources restent dans les limites définies.

### Résilience

Le projet réagit correctement aux interruptions, indisponibilités et erreurs externes.

## Pyramide de tests

Selon le projet, plusieurs niveaux peuvent être utilisés.

## Tests unitaires

Ils vérifient une fonction, une règle ou un composant isolé.

Ils doivent être :

* rapides ;
* ciblés ;
* reproductibles ;
* faciles à comprendre ;
* indépendants autant que possible.

### Exemples

* validation d’un champ ;
* calcul ;
* conversion ;
* transition de statut ;
* génération d’un identifiant ;
* règle métier.

## Tests d’intégration

Ils vérifient que plusieurs composants fonctionnent correctement ensemble.

### Exemples

* application et base de données ;
* service et API externe simulée ;
* import et stockage ;
* interface et logique métier ;
* extension et cœur du projet.

## Tests de système

Ils vérifient le projet dans son ensemble.

### Exemples

* parcours utilisateur complet ;
* génération d’un export ;
* création puis suppression d’un compte ;
* déploiement ;
* restauration ;
* synchronisation complète.

## Tests d’acceptation

Ils vérifient que le résultat répond au besoin défini dans `03_RESULTAT_ATTENDU_0.md`.

Ils doivent être formulés autant que possible du point de vue de l’utilisateur ou du bénéficiaire.

### Exemple

```text
Étant donné un utilisateur autorisé,
lorsqu’il demande un export de ses données,
alors il reçoit uniquement ses données
dans le format annoncé.
```

## Tests manuels

Ils sont utiles lorsque l’automatisation est difficile ou disproportionnée.

Exemples :

* contrôle visuel ;
* accessibilité ;
* ergonomie ;
* impression ;
* comportement matériel ;
* validation éditoriale ;
* parcours inhabituel.

Un test manuel important doit être décrit suffisamment clairement pour être reproduit.

## Tests exploratoires

Ils permettent de rechercher des comportements inattendus sans suivre uniquement un scénario prédéfini.

Ils doivent conserver une trace minimale :

* objectif ;
* périmètre ;
* environnement ;
* observations ;
* erreurs trouvées ;
* suites à donner.

## Tests statiques

Ils analysent le projet sans l’exécuter entièrement.

Exemples :

* vérification syntaxique ;
* analyse de types ;
* lint ;
* validation de schéma ;
* contrôle des liens ;
* analyse de dépendances ;
* recherche de secrets ;
* vérification documentaire.

## Tests de sécurité

Ils vérifient notamment :

* les autorisations ;
* les accès directs ;
* les entrées malveillantes ;
* les fichiers ;
* les chemins ;
* les archives ;
* les injections ;
* les sessions ;
* les secrets ;
* les limites de ressources ;
* les erreurs ;
* les exports ;
* les dépendances.

Les exigences générales sont définies dans `12_SECURITY_0.md`.

## Tests de performance

Ils peuvent mesurer :

* temps de réponse ;
* temps de traitement ;
* consommation mémoire ;
* espace disque ;
* débit ;
* nombre d’utilisateurs ;
* nombre d’éléments ;
* taille des fichiers ;
* charge réseau.

Les seuils doivent provenir d’un besoin réel.

### Exemple

| Mesure                     | Seuil attendu        |
| -------------------------- | -------------------- |
| Temps de réponse principal | inférieur à [valeur] |
| Taille maximale traitée    | [valeur]             |
| Utilisateurs simultanés    | [valeur]             |

## Tests de charge

Ils vérifient le comportement sous une utilisation importante mais prévue.

## Tests de stress

Ils vérifient le comportement au-delà des limites normales.

Le projet doit échouer proprement plutôt que :

* se bloquer silencieusement ;
* corrompre les données ;
* produire un faux succès ;
* exposer des informations.

## Tests de compatibilité

Ils peuvent concerner :

* systèmes d’exploitation ;
* navigateurs ;
* appareils ;
* tailles d’écran ;
* versions de base de données ;
* versions d’API ;
* formats ;
* encodages ;
* fuseaux horaires ;
* langues ;
* dépendances.

La matrice de compatibilité doit rester proportionnée au public réel.

## Tests d’accessibilité

Pour une interface ou une publication, vérifier selon le besoin :

* navigation au clavier ;
* contrastes ;
* textes alternatifs ;
* structure des titres ;
* formulaires ;
* messages d’erreur ;
* lecteur d’écran ;
* zoom ;
* compréhension ;
* langue.

## Tests documentaires

La documentation peut être testée.

### Vérifications possibles

* liens valides ;
* noms de fichiers corrects ;
* exemples exécutables ;
* commandes à jour ;
* références cohérentes ;
* absence de doublon d’autorité ;
* statut correct ;
* structure Markdown valide ;
* cohérence avec l’implémentation ;
* orthographe et lisibilité.

## Tests des modèles de données

Ils doivent vérifier notamment :

* types ;
* valeurs obligatoires ;
* unicité ;
* relations ;
* statuts ;
* transitions ;
* suppressions ;
* migrations ;
* valeurs absentes ;
* données sensibles.

## Tests des interfaces

Ils doivent vérifier :

* entrées ;
* sorties ;
* erreurs ;
* compatibilité ;
* version ;
* autorisations ;
* délais ;
* données inattendues ;
* interruption ;
* indisponibilité.

Les contrats sont définis dans `18_INTERFACES_0.md`.

## Tests des imports

Un import doit être testé avec :

* fichier valide ;
* fichier vide ;
* colonne absente ;
* colonne supplémentaire ;
* encodage différent ;
* donnée invalide ;
* doublon ;
* fichier trop volumineux ;
* interruption ;
* import partiel ;
* contenu malveillant.

## Tests des exports

Un export doit être testé avec :

* données normales ;
* aucune donnée ;
* données sensibles ;
* volume important ;
* caractères spéciaux ;
* erreur pendant la génération ;
* résultat partiel ;
* format et version ;
* réouverture ou réimport lorsque prévu.

## Tests de synchronisation

Lorsqu’une synchronisation existe, vérifier :

* premier cycle ;
* aucun changement ;
* ajout ;
* modification ;
* suppression ;
* absence temporaire ;
* conflit ;
* interruption ;
* reprise ;
* rejeu ;
* indisponibilité externe ;
* données concurrentes.

## Cas de test obligatoires

Chaque projet doit définir sa propre liste de cas obligatoires.

### Modèle

| Identifiant | Cas   | Précondition   | Action   | Résultat attendu |
| ----------- | ----- | -------------- | -------- | ---------------- |
| T-001       | [cas] | [état initial] | [action] | [résultat]       |
| T-002       | [cas] | [état initial] | [action] | [résultat]       |

### Statuts possibles

* à écrire ;
* écrit ;
* réussi ;
* échoué ;
* bloqué ;
* non applicable ;
* à mettre à jour.

## Données de test

Les données de test doivent être :

* maîtrisées ;
* documentées ;
* reproductibles ;
* séparées des données réelles ;
* dépourvues de secrets ;
* dépourvues de données personnelles inutiles ;
* suffisamment variées.

### Catégories possibles

* données minimales ;
* données normales ;
* données invalides ;
* données limites ;
* données volumineuses ;
* données malveillantes ;
* données historiques ;
* données multilingues ;
* données avec caractères spéciaux.

## Données personnelles dans les tests

Les vraies données personnelles doivent être évitées.

Il faut privilégier :

* données fictives ;
* anonymisation ;
* pseudonymisation ;
* jeux synthétiques ;
* extraits minimaux.

Une copie de production ne doit pas être utilisée en test sans contrôle adapté.

## Fixtures

Les fixtures sont des états ou données préparés pour les tests.

Elles doivent être :

* stables ;
* lisibles ;
* limitées ;
* nommées clairement ;
* versionnées lorsque pertinent ;
* dépourvues de secrets.

### Exemple d’organisation

```text
tests/
├── unit/
├── integration/
├── acceptance/
├── fixtures/
├── expected/
└── manual/
```

Cette structure est indicative.

## Résultats de référence

Certains tests comparent le résultat produit à une sortie attendue.

Ils peuvent être appelés :

* golden tests ;
* snapshots ;
* fichiers de référence ;
* résultats attendus.

### Règles

* Le résultat de référence doit être relu avant validation.
* Une différence ne doit pas être acceptée automatiquement.
* Une mise à jour du résultat attendu doit être justifiée.
* Les éléments variables doivent être isolés.
* Le test doit rester compréhensible.

## Déterminisme

Lorsqu’un résultat doit être déterministe, deux exécutions avec :

* les mêmes entrées ;
* la même configuration ;
* la même version ;
* le même environnement pertinent ;

doivent produire le même résultat logique.

Le projet doit distinguer :

* égalité fonctionnelle ;
* égalité textuelle ;
* égalité octet par octet.

Une exigence octet par octet ne doit être imposée que lorsqu’elle est réellement nécessaire.

## Idempotence

Lorsqu’une opération doit être idempotente, la répéter ne doit pas créer de nouvel effet métier.

### Exemples

* appliquer deux fois la même migration déjà enregistrée ;
* synchroniser deux états identiques ;
* générer deux fois un fichier stable ;
* soumettre deux fois une requête portant la même clé d’idempotence.

## Non-altération

Lorsqu’une opération est censée lire, analyser ou exporter sans modifier les sources, les tests doivent le vérifier.

### Méthodes possibles

* empreintes avant et après ;
* comparaison de fichiers ;
* contrôle des dates pertinentes ;
* vérification de la base ;
* environnement en lecture seule ;
* audit des écritures.

## Régression

Chaque bug corrigé doit produire un test de non-régression lorsque cela est raisonnablement possible.

Le test doit :

* échouer avant la correction ;
* réussir après la correction ;
* décrire le comportement attendu ;
* rester dans la suite de tests.

Lorsqu’un test automatisé n’est pas possible, une vérification manuelle ou une check-list doit être documentée.

## Couverture

La couverture de code peut être un indicateur, mais elle ne prouve pas la qualité des tests.

Une couverture élevée peut encore laisser non vérifiés :

* les mauvais scénarios ;
* les règles métier ;
* les erreurs ;
* les données ;
* les interactions ;
* les limites ;
* la sécurité.

La couverture doit être utilisée comme un signal, pas comme l’unique objectif.

## Priorité des tests

Les tests doivent être priorisés selon :

* criticité ;
* fréquence d’usage ;
* risque de perte ;
* risque de sécurité ;
* complexité ;
* historique de bugs ;
* difficulté de correction ;
* exposition publique.

### Priorité haute

* authentification ;
* paiements ;
* données personnelles ;
* suppressions ;
* migrations ;
* sauvegardes ;
* décisions métier importantes.

### Priorité moyenne

* parcours fréquents ;
* exports ;
* recherches ;
* intégrations ;
* administration.

### Priorité basse

* fonctions secondaires ;
* améliorations visuelles mineures ;
* cas très improbables sans impact important.

## Environnements de test

Les environnements peuvent être :

* local ;
* intégration ;
* préproduction ;
* production limitée ;
* matériel de test ;
* environnement simulé.

Les différences importantes avec la production doivent être connues.

Un test réussi uniquement dans un environnement irréaliste peut être insuffisant.

## Services externes

Les tests ne doivent pas dépendre inutilement d’un service externe réel.

Selon le besoin, utiliser :

* simulation ;
* mock ;
* fake ;
* environnement de test fournisseur ;
* enregistrement contrôlé ;
* contrat local.

Des tests réels d’intégration peuvent rester nécessaires pour vérifier :

* l’authentification ;
* la compatibilité ;
* les limites ;
* les erreurs ;
* les changements du fournisseur.

## Temps et dates

Les tests doivent contrôler le temps lorsqu’il influence le comportement.

Cas possibles :

* changement de jour ;
* fin de mois ;
* année bissextile ;
* heure d’été ;
* fuseaux horaires ;
* expiration ;
* date passée ;
* date future ;
* horloge incorrecte.

Le temps courant ne doit pas rendre les tests instables sans nécessité.

## Aléatoire

Lorsqu’un comportement utilise un aléa :

* fixer une graine lorsque possible ;
* tester les propriétés plutôt qu’une valeur unique ;
* vérifier les limites ;
* documenter la variabilité.

Un test aléatoire doit pouvoir être reproduit après un échec.

## Tests instables

Un test qui réussit ou échoue sans changement réel doit être traité comme un problème.

Il ne doit pas être simplement relancé jusqu’à réussite.

### Causes possibles

* dépendance réseau ;
* temps ;
* concurrence ;
* ordre ;
* données partagées ;
* état non nettoyé ;
* attente insuffisante ;
* dépendance externe ;
* aléa non contrôlé.

## Isolation

Les tests doivent limiter les influences entre eux.

Ils ne doivent pas dépendre :

* de l’ordre d’exécution ;
* d’un test précédent ;
* d’une donnée persistante non prévue ;
* d’un compte partagé ;
* d’un fichier laissé sur le système ;
* d’un service non réinitialisé.

## Nettoyage

Les tests doivent nettoyer les ressources créées :

* fichiers ;
* données ;
* comptes ;
* sessions ;
* conteneurs ;
* dossiers temporaires ;
* messages ;
* files d’attente.

Un échec de test ne doit pas empêcher le nettoyage lorsque cela est possible.

## Automatisation

Les tests adaptés doivent être exécutés automatiquement :

* avant intégration ;
* lors d’une demande de fusion ;
* lors d’un déploiement ;
* lors d’une publication ;
* selon une fréquence planifiée.

Tous les tests ne doivent pas nécessairement être exécutés à chaque modification.

La sélection dépend :

* de leur durée ;
* de leur coût ;
* de leur criticité ;
* de leur périmètre.

## Intégration continue

Une chaîne d’intégration continue peut exécuter :

1. validation de la structure ;
2. analyse statique ;
3. tests unitaires ;
4. tests d’intégration ;
5. tests de sécurité ;
6. construction ;
7. tests d’acceptation ;
8. génération des rapports.

L’échec d’un contrôle obligatoire doit bloquer l’étape prévue.

## Rapports de tests

Un rapport doit permettre de connaître :

* la version testée ;
* l’environnement ;
* les tests exécutés ;
* les réussites ;
* les échecs ;
* les tests ignorés ;
* les tests instables ;
* les durées ;
* les limites ;
* les points non vérifiés.

## Preuves

Selon la nature du projet, les preuves peuvent être :

* résultat automatisé ;
* journal ;
* capture ;
* rapport ;
* vidéo ;
* fichier généré ;
* signature ;
* validation humaine ;
* mesure ;
* check-list signée.

La preuve doit être proportionnée à l’importance du comportement.

## Gestion des échecs

Un test échoué doit être :

* analysé ;
* relié à une cause ou à une investigation ;
* corrigé ou explicitement accepté ;
* non masqué ;
* non supprimé uniquement pour rendre la suite verte.

Un test obsolète peut être modifié ou supprimé si le comportement attendu a changé par décision validée.

## Tests ignorés

Un test ignoré doit avoir :

* une raison ;
* un responsable ou une suite ;
* une condition de réactivation ;
* un statut visible.

Les tests ignorés durablement doivent être réévalués.

## Définition de terminé

Une fonctionnalité ou modification est testée lorsque :

* les cas normaux sont couverts ;
* les erreurs principales sont couvertes ;
* les cas limites pertinents sont couverts ;
* les règles de sécurité applicables sont vérifiées ;
* les tests existants restent réussis ;
* un test de non-régression existe pour les bugs corrigés lorsque possible ;
* les tests manuels nécessaires sont documentés ;
* les résultats sont compréhensibles ;
* aucun échec bloquant n’est masqué.

Le niveau exact est précisé dans `16_QUALITY_GATE_0.md`.

## Invariants

### T1 — Comportements critiques vérifiés

Tout comportement critique possède au moins une méthode de vérification.

### T2 — Cas d’erreur couverts

Les tests ne couvrent pas uniquement les réussites.

### T3 — Régressions protégées

Un bug corrigé donne lieu à un test de non-régression lorsque cela est raisonnablement possible.

### T4 — Données de test maîtrisées

Les données de test ne contiennent pas de secret ni de données personnelles inutiles.

### T5 — Résultats reproductibles

Les tests automatisés doivent être suffisamment stables pour distinguer un vrai problème d’une variation parasite.

### T6 — Tests indépendants

Les tests ne doivent pas dépendre inutilement de leur ordre.

### T7 — Nettoyage assuré

Les ressources temporaires créées par les tests sont nettoyées.

### T8 — Échecs visibles

Un test en échec ne doit pas être masqué ou supprimé sans justification.

### T9 — Attentes relues

Les sorties de référence ne sont pas mises à jour automatiquement sans contrôle.

### T10 — Sécurité incluse

Les contrôles de sécurité adaptés font partie de la stratégie de tests.

### T11 — Environnement identifiable

La version et l’environnement testés doivent pouvoir être connus.

### T12 — Tests proportionnés

La quantité et la complexité des tests restent adaptées au risque et à l’importance du projet.

## Exemple

Un projet permet de créer, modifier et supprimer un document.

Les tests couvrent :

* création normale ;
* titre obligatoire manquant ;
* contenu vide autorisé ;
* titre trop long ;
* modification par le propriétaire ;
* modification par un utilisateur non autorisé ;
* suppression ;
* double suppression ;
* restauration éventuelle ;
* erreur de base de données ;
* conservation des autres documents ;
* absence de secret dans les journaux.

Un bug permettant à un autre utilisateur de modifier le document entraîne l’ajout d’un test de non-régression.

## Contre-exemple

Un projet possède uniquement un test :

```text
L’application démarre.
```

Ce test ne vérifie pas :

* les règles métier ;
* les autorisations ;
* les erreurs ;
* les données ;
* les cas limites ;
* les suppressions ;
* les exports ;
* la sécurité.

Le démarrage réussi ne démontre pas que le projet répond à son besoin.

## Cas limites

### Prototype

Un prototype peut avoir une couverture limitée.

Il doit néanmoins vérifier :

* l’hypothèse principale ;
* les risques critiques ;
* l’absence de présentation trompeuse.

### Projet ancien sans tests

Les tests doivent être ajoutés progressivement en commençant par :

* les zones critiques ;
* les bugs corrigés ;
* les fonctions fréquemment modifiées ;
* les comportements difficiles à vérifier manuellement.

### Fonction difficile à automatiser

Utiliser une procédure manuelle reproductible ou un test de niveau différent.

### Service payant

Éviter que chaque test appelle inutilement un service facturé.

Prévoir des simulations et quelques tests réels contrôlés.

### Matériel

Les tests peuvent nécessiter :

* un appareil réel ;
* un simulateur ;
* des mesures ;
* des essais de durée ;
* des conditions environnementales.

### Fonction non déterministe

Tester les propriétés, limites et règles plutôt qu’une sortie unique.

### Correction urgente

Une correction urgente peut être appliquée avant la rédaction complète du test uniquement si le risque le justifie.

Le test de non-régression doit ensuite être ajouté dès que possible et la dette rester visible.

## Critères d’acceptation

La stratégie de tests est suffisamment définie lorsque :

* les niveaux de test utiles sont identifiés ;
* les comportements critiques sont connus ;
* les cas normaux, invalides et limites sont prévus ;
* les tests de sécurité sont inclus ;
* les données de test sont maîtrisées ;
* la stratégie de non-régression est définie ;
* les environnements de test sont connus ;
* les tests automatisés et manuels sont distingués ;
* les résultats et preuves sont conservés lorsque nécessaire ;
* la définition de terminé est compatible avec le quality gate ;
* les invariants sont vérifiables.

## Questions de contrôle

1. Quels comportements sont critiques ?
2. Quels comportements ne sont pas encore testés ?
3. Les cas d’erreur sont-ils couverts ?
4. Les cas vides sont-ils couverts ?
5. Les limites sont-elles testées ?
6. Les autorisations sont-elles testées ?
7. Les entrées malveillantes sont-elles testées ?
8. Les imports et exports sont-ils testés ?
9. Les données de test contiennent-elles des informations réelles ?
10. Les tests dépendent-ils de leur ordre ?
11. Les ressources temporaires sont-elles nettoyées ?
12. Les tests utilisent-ils inutilement un service externe ?
13. Les dates et fuseaux horaires sont-ils maîtrisés ?
14. Les tests sont-ils parfois instables ?
15. Chaque bug corrigé possède-t-il un test de non-régression ?
16. Les résultats de référence ont-ils été relus ?
17. Les tests correspondent-ils encore au besoin actuel ?
18. Les tests manuels sont-ils reproductibles ?
19. L’environnement testé correspond-il suffisamment à l’environnement réel ?
20. Une fonctionnalité peut-elle réellement être déclarée terminée ?

## Références

* `01_CONSTITUTION_0.md`
* `03_RESULTAT_ATTENDU_0.md`
* `04_ARCHITECTURE_0.md`
* `05_MODELES_DE_DONNEES_0.md`
* `09_EXPORTS_0.md`
* `11_SYNCHRONISATION_0.md`
* `12_SECURITY_0.md`
* `14_DEPENDANCES_0.md`
* `16_QUALITY_GATE_0.md`
* `18_INTERFACES_0.md`
* `21_ANTI_PATTERNS.md`
* `23_CHECKLISTS_0.md`

<!-- Stratégie universelle de tests, de vérification, de non-régression et d’acceptation du projet. -->
