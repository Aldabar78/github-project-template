# 16_QUALITY_GATE

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1  
> **Source d’autorité :** critères généraux permettant de déclarer un livrable acceptable, publiable ou prêt à passer à l’étape suivante

## Objectif

Définir les conditions minimales qu’un travail, un livrable, une version ou une décision doit respecter avant d’être accepté.

Une **porte qualité** — ou *quality gate* — est un point de contrôle explicite.

Elle permet de répondre à une question simple :

> Le résultat est-il suffisamment correct, complet, sûr, compréhensible et vérifié pour poursuivre ?

Une porte qualité ne garantit pas qu’un projet est parfait. Elle évite qu’un élément manifestement incomplet, incohérent, non vérifié ou dangereux soit considéré comme terminé.

## Applicabilité

Ce document peut être utilisé pour :

* un logiciel ;
* un site internet ;
* une application ;
* une API ;
* un service ;
* un produit ;
* un événement ;
* une association ;
* une activité commerciale ;
* un projet culturel ;
* un projet éditorial ;
* une étude ;
* un processus interne ;
* un projet documentaire ;
* un projet matériel ;
* un projet mixte.

Les critères doivent être adaptés à la nature, aux risques et au niveau de maturité du projet.

Un petit projet peut utiliser une porte qualité courte. Un projet critique, réglementé ou exposant des personnes à un risque important doit utiliser des contrôles plus stricts et des validations spécialisées.

## Périmètre

Ce document définit :

* les principes généraux d’acceptation ;
* les critères minimaux communs ;
* les catégories de contrôle ;
* les niveaux de décision ;
* les preuves attendues ;
* les règles de dérogation ;
* les responsabilités ;
* la manière de consigner le résultat.

Il ne remplace pas :

* la stratégie de tests ;
* les procédures opérationnelles ;
* les check-lists détaillées ;
* les obligations légales ;
* les audits spécialisés ;
* les validations métier ;
* les décisions humaines nécessaires.

## Principe général

Un élément ne doit pas être considéré comme terminé uniquement parce qu’il existe, fonctionne une fois ou semble satisfaisant.

Il doit être évalué au regard de critères définis avant sa validation.

La validation repose sur trois éléments :

1. **des critères connus** ;
2. **des vérifications réalisées** ;
3. **une décision traçable**.

## Ce qui peut passer une porte qualité

La porte qualité peut s’appliquer à :

* une idée ;
* une exigence ;
* une décision ;
* un document ;
* une maquette ;
* une fonctionnalité ;
* un composant ;
* une campagne ;
* un contrat ;
* un jeu de données ;
* une migration ;
* une publication ;
* une version ;
* une mise en production ;
* une clôture de projet.

La nature de l’élément contrôlé doit être indiquée dans la fiche ou le rapport de validation.

## Niveaux de porte qualité

Le projet peut définir plusieurs portes successives.

### Porte 1 — recevabilité

Vérifier que la demande ou l’idée est suffisamment claire pour être étudiée.

Exemples :

* le besoin est compréhensible ;
* le demandeur est identifié ;
* le périmètre initial existe ;
* les contraintes majeures sont connues ;
* aucune incompatibilité évidente n’est ignorée.

### Porte 2 — préparation

Vérifier que le travail peut commencer dans de bonnes conditions.

Exemples :

* les objectifs sont définis ;
* les rôles sont attribués ;
* les ressources principales sont disponibles ;
* les dépendances sont identifiées ;
* les risques critiques sont connus ;
* les critères d’acceptation sont fixés.

### Porte 3 — réalisation

Vérifier qu’un élément produit respecte les règles prévues avant son intégration.

Exemples :

* le résultat est conforme ;
* les contrôles ont été effectués ;
* les défauts bloquants sont corrigés ;
* la documentation associée existe ;
* les impacts sont maîtrisés.

### Porte 4 — livraison ou publication

Vérifier que le livrable peut être remis, publié, déployé ou utilisé.

Exemples :

* la version est identifiable ;
* les instructions sont disponibles ;
* les données sensibles sont protégées ;
* les obligations légales sont traitées ;
* le retour arrière est possible lorsque nécessaire ;
* les utilisateurs concernés sont informés.

### Porte 5 — clôture

Vérifier qu’une étape ou un projet peut être clôturé proprement.

Exemples :

* les livrables sont remis ;
* les décisions finales sont consignées ;
* les éléments non terminés sont transférés ou archivés ;
* les accès inutiles sont retirés ;
* les données sont conservées ou supprimées selon les règles ;
* le retour d’expérience est enregistré.

Le projet peut ajouter, supprimer ou renommer ces niveaux.

## États possibles

Chaque passage de porte qualité doit aboutir à un état explicite.

| État | Signification |
| --- | --- |
| **Accepté** | tous les critères obligatoires sont satisfaits |
| **Accepté avec réserves** | aucun blocage critique, mais des actions de suivi sont imposées |
| **À corriger** | un ou plusieurs critères importants ne sont pas satisfaits |
| **Refusé** | le résultat ne peut pas être utilisé ou poursuivi en l’état |
| **Non applicable** | le critère ne concerne pas cet élément, avec justification |
| **Non évalué** | le contrôle n’a pas encore été réalisé |

Un critère obligatoire ne doit jamais être marqué « non applicable » uniquement pour éviter de le traiter.

## Critères généraux d’acceptation

Un élément peut être accepté uniquement si les critères obligatoires applicables sont satisfaits.

## 1. Adéquation au besoin

Le résultat répond au besoin défini.

À vérifier :

* le problème traité est toujours le bon ;
* le résultat attendu est identifiable ;
* le périmètre est respecté ;
* les exclusions sont connues ;
* les critères d’acceptation sont couverts ;
* aucune fonction essentielle n’est absente sans décision explicite.

Questions utiles :

* À quel besoin ce résultat répond-il ?
* Pour qui ?
* Dans quelle situation ?
* Comment sait-on que le besoin est satisfait ?

## 2. Conformité aux décisions

Le résultat respecte les décisions validées du projet.

À vérifier :

* les décisions applicables ont été consultées ;
* aucune décision active n’est contredite silencieusement ;
* les modifications de direction sont documentées ;
* les arbitrages importants sont traçables ;
* les anciennes décisions remplacées sont clairement identifiées.

Une divergence peut être légitime, mais elle doit devenir une nouvelle décision plutôt qu’une exception invisible.

## 3. Cohérence

Le résultat est cohérent avec les autres parties du projet.

À vérifier :

* les termes utilisés ont le même sens ;
* les noms et identifiants sont cohérents ;
* les documents ne se contredisent pas ;
* les interfaces correspondent ;
* les dépendances sont compatibles ;
* les dates, versions et statuts concordent ;
* les règles communes sont appliquées de la même manière.

## 4. Complétude

Le travail contient tout ce qui est nécessaire pour son usage prévu.

À vérifier :

* les sections obligatoires sont remplies ;
* les données indispensables sont présentes ;
* les cas importants sont couverts ;
* les limites connues sont indiquées ;
* les éléments temporaires sont identifiés ;
* les tâches restantes sont enregistrées ;
* aucun contenu factice n’est présenté comme définitif.

Les mentions suivantes doivent être recherchées avant validation :

* `TODO` ;
* `FIXME` ;
* `À FAIRE` ;
* `À COMPLÉTER` ;
* `EXEMPLE` ;
* `TEMPORAIRE` ;
* texte factice ;
* données de démonstration ;
* liens provisoires.

Elles ne sont pas toujours interdites, mais leur présence doit être volontaire et connue.

## 5. Exactitude

Les informations, calculs, comportements et résultats sont suffisamment exacts pour l’usage prévu.

À vérifier :

* les sources sont fiables ;
* les calculs ont été contrôlés ;
* les données sont à jour ;
* les hypothèses sont identifiées ;
* les approximations sont annoncées ;
* les résultats sont reproductibles lorsque nécessaire ;
* les informations incertaines ne sont pas présentées comme certaines.

## 6. Vérification et tests

Les contrôles prévus ont été réalisés.

À vérifier :

* les cas normaux sont couverts ;
* les cas vides sont examinés ;
* les entrées invalides sont traitées ;
* les cas limites sont testés ;
* les erreurs attendues sont vérifiées ;
* les accès non autorisés sont contrôlés lorsque pertinent ;
* les régressions importantes sont testées ;
* les résultats des tests sont disponibles.

Les méthodes de vérification peuvent inclure :

* tests automatisés ;
* tests manuels ;
* relecture ;
* simulation ;
* essai terrain ;
* comparaison ;
* audit ;
* revue par un pair ;
* validation par un utilisateur ;
* contrôle documentaire.

Voir `15_TESTS_0.md`.

## 7. Gestion des erreurs

Les erreurs ne sont ni ignorées ni dissimulées.

À vérifier :

* les erreurs importantes sont détectées ;
* elles produisent un message compréhensible ;
* elles sont enregistrées lorsque nécessaire ;
* l’utilisateur sait quoi faire ;
* aucune perte silencieuse n’est connue ;
* les erreurs partielles ne sont pas présentées comme un succès complet ;
* les mécanismes de reprise sont définis lorsque nécessaire.

## 8. Sécurité

Les risques de sécurité applicables ont été examinés.

À vérifier selon le projet :

* contrôle des accès ;
* protection des comptes ;
* validation des entrées ;
* protection des données ;
* gestion des secrets ;
* sécurité physique ;
* sauvegarde ;
* restauration ;
* limitation des privilèges ;
* dépendances fiables ;
* traitement des incidents ;
* suppression sécurisée ;
* protection contre les usages abusifs.

Un risque critique non maîtrisé bloque l’acceptation.

Voir `12_SECURITY_0.md`.

## 9. Respect des personnes

Le résultat ne doit pas exposer inutilement des personnes à un dommage, une discrimination, une humiliation ou une perte de contrôle sur leurs informations.

À vérifier :

* les personnes concernées sont identifiées ;
* les impacts négatifs ont été examinés ;
* les données personnelles sont limitées ;
* les informations sensibles sont protégées ;
* les droits d’accès, de correction ou de retrait sont prévus lorsque nécessaires ;
* les contenus problématiques sont encadrés ;
* les décisions automatisées sont supervisées lorsque nécessaire ;
* l’accessibilité a été prise en compte.

Voir notamment `35_GOUVERNANCE_0.md`, `36_MODERATION_0.md`, `37_CONTENUS_SENSIBLES_0.md` et `38_DROITS_DES_PERSONNES_0.md` lorsque ces documents sont applicables.

## 10. Conformité légale et réglementaire

Les obligations applicables ont été identifiées et traitées.

Cela peut concerner :

* la protection des données ;
* le droit d’auteur ;
* les licences ;
* la consommation ;
* l’accessibilité ;
* la sécurité ;
* les obligations contractuelles ;
* les règles professionnelles ;
* les autorisations ;
* l’archivage ;
* la fiscalité ;
* les mentions obligatoires.

Une validation interne ne remplace pas l’avis d’un professionnel compétent lorsque celui-ci est nécessaire.

## 11. Licences et propriété intellectuelle

Les droits d’utilisation sont clairs.

À vérifier :

* les auteurs et titulaires sont connus lorsque nécessaire ;
* les licences sont compatibles ;
* les obligations d’attribution sont respectées ;
* les contenus tiers sont identifiés ;
* les autorisations nécessaires existent ;
* le périmètre de publication est défini ;
* les éléments non publiables sont exclus ;
* les marques, images, textes, données et logiciels sont utilisés légalement.

Voir `13_LICENSE_POLICY_0.md`.

## 12. Dépendances

Les dépendances nécessaires sont maîtrisées.

À vérifier :

* chaque dépendance a une utilité ;
* son propriétaire ou fournisseur est identifié ;
* sa disponibilité est acceptable ;
* sa licence est connue ;
* sa version est maîtrisée lorsque nécessaire ;
* ses risques sont évalués ;
* une défaillance est prise en compte ;
* les dépendances inutiles ont été retirées ;
* les alternatives critiques sont connues.

Une dépendance peut être :

* un logiciel ;
* une bibliothèque ;
* une personne ;
* un fournisseur ;
* un service ;
* un financement ;
* une autorisation ;
* un équipement ;
* une donnée ;
* une infrastructure.

Voir `14_DEPENDANCES_0.md`.

## 13. Données

Les données utilisées, produites ou modifiées sont maîtrisées.

À vérifier :

* leur origine est connue ;
* leur format est défini ;
* leur qualité est suffisante ;
* leur intégrité est protégée ;
* leur durée de conservation est connue ;
* leur suppression est possible lorsque nécessaire ;
* les doublons sont traités ;
* les migrations sont vérifiées ;
* les sauvegardes existent ;
* les données réelles ne sont pas confondues avec les données de test.

## 14. Documentation

Le résultat est suffisamment documenté pour être compris, utilisé, entretenu et transmis.

À vérifier :

* la finalité est expliquée ;
* l’utilisation est décrite ;
* les prérequis sont indiqués ;
* les limites sont connues ;
* les décisions importantes sont référencées ;
* les changements sont consignés ;
* les procédures critiques existent ;
* les noms et versions correspondent au livrable ;
* les informations obsolètes sont corrigées ou archivées.

La quantité de documentation doit être proportionnée au projet. Une documentation courte mais exacte vaut mieux qu’un volume important devenu faux.

## 15. Utilisabilité

Le résultat peut être utilisé par ses destinataires réels.

À vérifier :

* le parcours principal est compréhensible ;
* les actions importantes sont visibles ;
* les messages sont clairs ;
* les erreurs permettent de se corriger ;
* le vocabulaire est adapté ;
* les instructions sont accessibles ;
* les utilisateurs ciblés ont été consultés ou représentés ;
* les contraintes mobiles, matérielles ou contextuelles sont prises en compte.

## 16. Accessibilité

Le projet examine les obstacles pouvant empêcher certaines personnes d’utiliser le résultat.

Selon le projet, vérifier :

* lisibilité ;
* contraste ;
* navigation au clavier ;
* alternatives textuelles ;
* sous-titres ;
* langage clair ;
* taille des éléments ;
* compatibilité avec les aides techniques ;
* accessibilité physique ;
* simplicité des procédures ;
* solutions alternatives.

Les exigences applicables doivent être définies avant publication lorsque l’accessibilité est obligatoire ou critique.

## 17. Performance et capacité

Le résultat supporte les volumes, délais et charges prévus.

À vérifier selon le projet :

* temps de réponse ;
* durée d’exécution ;
* capacité d’accueil ;
* volume de données ;
* consommation de ressources ;
* autonomie ;
* débit ;
* taille des fichiers ;
* capacité humaine ;
* délais de traitement.

Les objectifs doivent être chiffrés lorsque la performance est importante.

## 18. Fiabilité et continuité

Le résultat reste utilisable dans les situations raisonnablement prévisibles.

À vérifier :

* interruptions ;
* pannes ;
* indisponibilité d’un service ;
* erreur humaine ;
* perte de connexion ;
* perte d’alimentation ;
* absence d’une personne clé ;
* données incomplètes ;
* reprise après incident ;
* sauvegarde et restauration ;
* plan de continuité ou solution manuelle.

## 19. Compatibilité

Le résultat fonctionne dans le périmètre annoncé.

À vérifier selon le projet :

* appareils ;
* systèmes ;
* navigateurs ;
* versions ;
* formats ;
* langues ;
* unités ;
* zones géographiques ;
* infrastructures ;
* normes ;
* composants associés.

Le périmètre non pris en charge doit être clairement annoncé.

## 20. Maintenabilité

Le résultat peut être corrigé et faire évoluer sans dépendance excessive à une seule personne ou à une connaissance implicite.

À vérifier :

* l’organisation est compréhensible ;
* les responsabilités sont séparées ;
* les choix complexes sont expliqués ;
* les éléments critiques sont identifiables ;
* les procédures de mise à jour existent ;
* les versions sont maîtrisées ;
* les outils nécessaires sont disponibles ;
* les compétences requises sont connues ;
* la dette volontaire est enregistrée.

## 21. Réversibilité

Une modification importante peut être annulée ou compensée lorsque cela est nécessaire.

À vérifier :

* sauvegarde préalable ;
* procédure de retour arrière ;
* conservation de la version précédente ;
* migration inverse ou plan correctif ;
* export des données ;
* absence de verrouillage non maîtrisé ;
* conséquences d’un abandon connues.

La réversibilité peut être impossible dans certains projets. Cette impossibilité doit être connue avant décision.

## 22. Traçabilité

Il est possible de comprendre ce qui a été décidé, réalisé, vérifié et accepté.

À vérifier :

* version contrôlée ;
* date de validation ;
* personne ou rôle ayant validé ;
* critères utilisés ;
* résultats des contrôles ;
* réserves éventuelles ;
* actions restantes ;
* références aux décisions et preuves.

## 23. Préparation de l’exploitation

Le résultat peut être pris en charge après sa livraison.

À vérifier :

* responsable identifié ;
* procédure de démarrage ;
* surveillance adaptée ;
* gestion des incidents ;
* support ;
* sauvegarde ;
* maintenance ;
* mises à jour ;
* approvisionnement ;
* coûts récurrents ;
* durée de vie ;
* fin de service.

## 24. Communication

Les personnes concernées disposent des informations nécessaires.

À vérifier :

* ce qui change ;
* la date d’effet ;
* les personnes concernées ;
* les actions attendues ;
* les limites connues ;
* les points de contact ;
* la procédure en cas de problème ;
* les conséquences d’un refus ou d’une absence d’action.

## Critères bloquants

Le projet doit définir les critères qui empêchent automatiquement une acceptation.

Exemples fréquents :

* risque grave pour une personne ;
* violation légale connue ;
* perte ou corruption de données ;
* faille de sécurité critique ;
* absence de sauvegarde avant une opération irréversible ;
* résultat principal non fonctionnel ;
* information essentielle fausse ;
* licence incompatible ;
* absence d’autorisation obligatoire ;
* impossibilité d’identifier la version livrée ;
* test critique non réalisé ;
* contradiction avec une décision fondamentale non révisée.

Un critère bloquant ne peut pas être transformé en simple réserve sans décision explicite d’une autorité compétente.

## Critères obligatoires, recommandés et optionnels

Chaque projet peut classer ses critères.

### Obligatoire

Doit être satisfait pour accepter.

### Recommandé

Doit normalement être satisfait. Une exception est possible avec justification.

### Optionnel

Améliore le résultat sans conditionner son acceptation.

### Non applicable

Ne concerne réellement pas l’élément évalué. La raison doit être indiquée.

## Adapter la porte qualité au risque

Le niveau de contrôle doit être proportionné :

* à l’impact potentiel ;
* au nombre de personnes concernées ;
* à la sensibilité des données ;
* au caractère réversible ou irréversible ;
* aux obligations légales ;
* à la complexité ;
* au coût d’une erreur ;
* à la visibilité publique ;
* à la durée d’utilisation ;
* au niveau d’incertitude.

### Niveau faible

Exemple : document interne sans données sensibles.

Contrôle possible : relecture, cohérence, version, validation du responsable.

### Niveau moyen

Exemple : fonctionnalité utilisée par plusieurs personnes.

Contrôle possible : tests, revue, sécurité de base, documentation, validation utilisateur.

### Niveau élevé

Exemple : traitement de données sensibles, opération financière ou fonction critique.

Contrôle possible : séparation des validations, audit, tests renforcés, plan de reprise, conformité, décision formelle.

## Définition de « terminé »

La porte qualité complète la définition de terminé.

Un élément peut être considéré comme terminé lorsque :

* le résultat attendu est atteint ;
* les critères obligatoires sont satisfaits ;
* les tests requis sont réussis ;
* les défauts bloquants sont corrigés ;
* la documentation nécessaire est à jour ;
* les décisions et changements sont consignés ;
* les réserves sont acceptées et attribuées ;
* le responsable de validation a donné son accord.

La mention « terminé » ne signifie pas que plus aucune amélioration n’est possible.

## Preuves attendues

Une validation doit s’appuyer sur des éléments vérifiables.

Exemples :

* rapport de test ;
* capture ;
* journal ;
* fichier produit ;
* comparaison avant/après ;
* procès-verbal ;
* signature ;
* approbation écrite ;
* démonstration ;
* retour utilisateur ;
* mesure ;
* audit ;
* résultat d’une check-list ;
* référence à une décision.

La preuve doit être proportionnée à l’importance du contrôle.

## Responsabilités

Les rôles peuvent être cumulés dans un petit projet, mais ils doivent rester compréhensibles.

### Auteur ou réalisateur

* produit le résultat ;
* effectue les contrôles de premier niveau ;
* déclare les limites connues ;
* corrige les écarts ;
* fournit les preuves.

### Vérificateur

* contrôle le résultat ;
* examine les critères ;
* signale les écarts ;
* ne masque pas les incertitudes ;
* confirme les preuves.

### Responsable métier ou utilisateur représentant

* confirme l’adéquation au besoin ;
* valide les règles métier ;
* évalue l’utilisabilité ;
* accepte ou refuse les réserves métier.

### Responsable de décision

* prononce l’état final ;
* accepte les risques résiduels autorisés ;
* impose les actions de suivi ;
* bloque la livraison lorsque nécessaire.

### Expert spécialisé

Peut être requis pour :

* la sécurité ;
* le droit ;
* la protection des données ;
* l’accessibilité ;
* la comptabilité ;
* la santé ;
* la sûreté ;
* l’ingénierie ;
* tout domaine nécessitant une compétence professionnelle.

## Indépendance de la validation

Pour un élément important, la personne qui valide ne devrait pas être uniquement celle qui a réalisé le travail.

Une revue indépendante réduit :

* les oublis ;
* les biais ;
* les erreurs d’interprétation ;
* la validation par habitude ;
* la pression à livrer trop tôt.

Dans un projet individuel, cette indépendance peut être remplacée par :

* une seconde lecture différée ;
* une check-list stricte ;
* un test automatisé ;
* une revue externe ponctuelle ;
* une validation par un utilisateur.

## Procédure de passage

### Étape 1 — identifier l’élément

Indiquer :

* le nom ;
* la version ;
* le périmètre ;
* le responsable ;
* la porte concernée.

### Étape 2 — sélectionner les critères

Classer chaque critère :

* obligatoire ;
* recommandé ;
* optionnel ;
* non applicable.

### Étape 3 — réaliser les contrôles

Chaque contrôle doit produire un résultat compréhensible.

### Étape 4 — enregistrer les écarts

Pour chaque écart :

* description ;
* gravité ;
* impact ;
* responsable ;
* action ;
* échéance ;
* décision.

### Étape 5 — décider

Attribuer un état : accepté, accepté avec réserves, à corriger, refusé ou non évalué.

### Étape 6 — conserver la trace

Enregistrer la validation dans le support choisi par le projet.

## Dérogations

Une dérogation permet exceptionnellement d’accepter un critère non satisfait.

Elle doit rester rare et explicite.

Toute dérogation doit préciser :

* le critère concerné ;
* la raison ;
* le risque ;
* les conséquences possibles ;
* les mesures compensatoires ;
* le responsable qui l’accepte ;
* la durée de validité ;
* la date de réexamen ;
* l’action corrective prévue.

Une dérogation ne doit pas :

* masquer un défaut ;
* remplacer durablement une correction ;
* contourner une obligation légale ;
* accepter un danger grave sans autorité compétente ;
* rester ouverte sans suivi.

## Réserves

Une acceptation avec réserves est possible lorsque :

* le résultat principal est utilisable ;
* aucun critère bloquant n’échoue ;
* les risques sont compris ;
* les actions restantes sont enregistrées ;
* un responsable et une échéance sont définis ;
* la personne compétente accepte la situation.

Chaque réserve doit pouvoir être suivie jusqu’à sa fermeture.

## Réévaluation

Une nouvelle évaluation est nécessaire lorsque :

* le périmètre change ;
* une dépendance importante change ;
* un risque nouveau apparaît ;
* un incident révèle une faiblesse ;
* la réglementation évolue ;
* le contexte d’utilisation change ;
* une version majeure est produite ;
* une réserve arrive à échéance ;
* les preuves deviennent obsolètes.

Une validation ancienne ne couvre pas automatiquement une nouvelle version.

## Mesures qualité

Le projet peut suivre des indicateurs, sans transformer la qualité en simple chiffre.

Exemples :

* nombre de critères satisfaits ;
* nombre de défauts bloquants ;
* nombre de réserves ouvertes ;
* délai de fermeture des réserves ;
* taux de tests réussis ;
* nombre de régressions ;
* incidents après livraison ;
* retours utilisateurs ;
* documentation à jour ;
* temps de reprise après incident.

Un indicateur doit aider à décider. Il ne doit pas être optimisé au détriment du résultat réel.

## Modèle de fiche de passage

```markdown
# VALIDATION_QUALITE — [nom de l’élément]

## Identification

- Élément :
- Version :
- Date :
- Porte qualité :
- Responsable de réalisation :
- Responsable de validation :
- Périmètre :

## Résultat

- État : Accepté / Accepté avec réserves / À corriger / Refusé / Non évalué
- Décision :
- Date d’effet :

## Critères

| Critère | Niveau | Résultat | Preuve | Commentaire |
| --- | --- | --- | --- | --- |
| Adéquation au besoin | Obligatoire |  |  |  |
| Cohérence | Obligatoire |  |  |  |
| Complétude | Obligatoire |  |  |  |
| Tests | Obligatoire |  |  |  |
| Sécurité | Selon projet |  |  |  |
| Documentation | Obligatoire |  |  |  |

## Écarts et réserves

| Écart | Gravité | Action | Responsable | Échéance | Statut |
| --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |

## Dérogations

- Critère concerné :
- Justification :
- Risque accepté :
- Mesure compensatoire :
- Validité :
- Autorité d’acceptation :

## Preuves

- 

## Approbation

- Nom ou rôle :
- Décision :
- Date :
```

## Check-list minimale universelle

```text
[ ] Le besoin et le résultat attendu sont clairs.
[ ] Le périmètre livré est identifiable.
[ ] Les décisions actives sont respectées.
[ ] Aucun défaut bloquant connu ne reste ouvert.
[ ] Les contrôles et tests applicables sont réalisés.
[ ] Les erreurs importantes sont traitées explicitement.
[ ] Les risques de sécurité sont examinés.
[ ] Les données sont protégées et maîtrisées.
[ ] Les droits, licences et obligations applicables sont respectés.
[ ] Les dépendances importantes sont connues.
[ ] La documentation nécessaire est à jour.
[ ] Les limites et réserves sont visibles.
[ ] La version et la date sont identifiables.
[ ] Une personne ou un rôle compétent a pris la décision.
[ ] Les preuves de validation sont conservées.
```

## Check-list avant publication ou livraison

```text
[ ] Le contenu destiné au public est celui qui doit réellement être publié.
[ ] Aucun secret, mot de passe ou fichier privé n’est inclus.
[ ] Les données personnelles ont été contrôlées.
[ ] Les liens, fichiers et ressources sont accessibles.
[ ] Les noms, versions, dates et coordonnées sont corrects.
[ ] Les mentions légales et licences nécessaires sont présentes.
[ ] Les instructions d’utilisation sont disponibles.
[ ] Les limitations connues sont annoncées.
[ ] Une sauvegarde ou une version précédente existe si nécessaire.
[ ] La procédure de retrait ou de correction est connue.
[ ] Les personnes concernées ont été informées.
[ ] La validation finale est enregistrée.
```

## Check-list avant changement irréversible

```text
[ ] L’impact a été compris.
[ ] Les personnes compétentes ont été consultées.
[ ] Les données et éléments importants sont sauvegardés.
[ ] Les conséquences juridiques et humaines ont été examinées.
[ ] Les dépendances touchées sont connues.
[ ] Une solution de retour ou de compensation existe, ou son absence est acceptée.
[ ] Le moment de l’opération est approprié.
[ ] Les responsables sont disponibles en cas d’incident.
[ ] Les critères d’arrêt sont définis.
[ ] La décision est formellement autorisée.
```

## Relations avec les autres documents

Ce document doit être utilisé avec :

* `03_RESULTAT_ATTENDU_0.md` pour savoir ce qui doit être obtenu ;
* `04_ARCHITECTURE_0.md` pour vérifier la cohérence des composants et responsabilités ;
* `09_EXPORTS_0.md` lorsqu’un livrable est exporté ou transmis ;
* `12_SECURITY_0.md` pour les exigences de sécurité ;
* `13_LICENSE_POLICY_0.md` pour les licences et droits ;
* `14_DEPENDANCES_0.md` pour les dépendances ;
* `15_TESTS_0.md` pour la stratégie de vérification ;
* `19_ARCHITECTURE_DECISIONS_0.md` pour les décisions structurantes ;
* `23_CHECKLISTS_0.md` pour les contrôles opérationnels ;
* `35_GOUVERNANCE_0.md` pour les pouvoirs de validation et d’arbitrage ;
* `39_PLAN_DE_CESSATION_0.md` pour la fermeture ou l’arrêt du projet.

## Règles de maintien

Ce document doit être revu lorsque :

* les risques du projet changent ;
* de nouvelles obligations apparaissent ;
* des incidents révèlent des contrôles insuffisants ;
* les rôles de validation évoluent ;
* une nouvelle catégorie de livrable est créée ;
* les critères deviennent trop lourds ou trop faibles ;
* les check-lists opérationnelles ne correspondent plus aux pratiques.

Les critères universels doivent rester stables. Les règles spécifiques au projet doivent être documentées dans les fichiers du projet concerné, sans réduire silencieusement les exigences communes.

## Résultat attendu

À l’issue de l’application de ce document, le projet doit pouvoir répondre clairement :

* ce qui a été évalué ;
* selon quels critères ;
* par qui ;
* avec quelles preuves ;
* quels écarts restent ouverts ;
* quels risques ont été acceptés ;
* si le résultat peut réellement poursuivre son cycle de vie.

<!-- Porte qualité universelle de Fondation. -->
