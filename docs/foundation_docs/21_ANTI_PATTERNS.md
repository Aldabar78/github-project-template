# 21_ANTI_PATTERNS

> Statut : modèle universel à adapter · Source d’autorité : **erreurs récurrentes et pratiques à éviter**

## Objectif

Identifier les mauvaises pratiques qui fragilisent un projet, même lorsqu’elles semblent rapides, pratiques ou sans conséquence immédiate.

Un anti-pattern n’est pas seulement une erreur technique. Il peut concerner :

- la définition du besoin ;
- la gouvernance ;
- la documentation ;
- les décisions ;
- l’organisation du travail ;
- les données ;
- la sécurité ;
- la qualité ;
- les relations humaines ;
- les fournisseurs ;
- l’usage de l’intelligence artificielle ;
- la livraison, l’exploitation ou la clôture du projet.

Ce document sert à reconnaître rapidement les situations dangereuses et à choisir une pratique plus saine.

---

## Principe général

> Une solution qui masque un problème, déplace le risque ou empêche sa compréhension n’est pas une vraie solution.

Lorsqu’un anti-pattern est détecté :

1. décrire le fait sans accuser une personne ;
2. identifier le risque réel ;
3. chercher la cause, pas seulement le symptôme ;
4. choisir une correction proportionnée ;
5. noter la décision lorsqu’elle est structurante ;
6. vérifier que le même problème ne se reproduit pas ailleurs.

---

## Comment utiliser ce document

Chaque projet peut :

- conserver uniquement les anti-patterns pertinents ;
- en ajouter de nouveaux ;
- préciser les signes d’alerte propres à son contexte ;
- relier chaque règle à une procédure, une décision ou un contrôle qualité ;
- transformer un anti-pattern fréquent en critère bloquant dans `16_QUALITY_GATE_0.md`.

Un anti-pattern observé plusieurs fois doit devenir une règle explicite, un contrôle ou une action de prévention.

---

# 1. Anti-patterns de cadrage

## 1.1 Commencer par la solution

**Description**  
Choisir un outil, une technologie, un prestataire ou une forme de réalisation avant d’avoir défini le besoin.

**Signes d’alerte**

- « Il nous faut une application » sans besoin clairement décrit ;
- choix d’un logiciel avant analyse des usages ;
- cahier des charges construit autour d’un produit déjà choisi ;
- confusion entre objectif et moyen.

**Conséquences**

- solution inadaptée ;
- coûts inutiles ;
- dépendance prématurée ;
- besoins réels oubliés.

**À faire à la place**

Définir d’abord le problème, les personnes concernées, le résultat attendu et les contraintes. Comparer ensuite plusieurs options, y compris l’option de ne rien construire.

---

## 1.2 Vouloir tout faire dès le départ

**Description**  
Traiter simultanément tous les besoins, toutes les variantes et tous les cas possibles.

**Signes d’alerte**

- périmètre qui grandit à chaque réunion ;
- absence de priorités ;
- aucune version réellement livrable ;
- accumulation de fonctionnalités « indispensables ».

**Conséquences**

- retard permanent ;
- fatigue ;
- difficulté à tester ;
- abandon avant obtention d’un résultat utile.

**À faire à la place**

Définir une progression cohérente, des étapes vérifiables et un périmètre par version. Une version limitée ne doit pas être confondue avec la vision finale.

---

## 1.3 Confondre urgence et importance

**Description**  
Laisser les demandes les plus bruyantes remplacer les priorités du projet.

**Signes d’alerte**

- changement quotidien de priorité ;
- interruption constante du travail de fond ;
- décisions prises sous pression sans trace ;
- tâches importantes toujours reportées.

**À faire à la place**

Qualifier l’urgence, son impact, son responsable et sa date réelle. Maintenir une liste séparée pour les incidents urgents et les priorités stratégiques.

---

## 1.4 Promettre avant d’avoir vérifié

**Description**  
Annoncer une date, un résultat, un coût ou une conformité sans disposer des informations nécessaires.

**Conséquences**

- perte de confiance ;
- pression artificielle ;
- arbitrages cachés ;
- qualité sacrifiée.

**À faire à la place**

Distinguer clairement estimation, hypothèse, engagement et décision confirmée.

---

# 2. Anti-patterns de gouvernance et de décision

## 2.1 Tout le monde décide, donc personne ne décide

**Description**  
Les responsabilités sont floues et aucune personne n’est clairement habilitée à trancher.

**Signes d’alerte**

- réunions répétées sans conclusion ;
- validations contradictoires ;
- décisions remises en cause par des personnes absentes ;
- tâches bloquées faute d’arbitre.

**À faire à la place**

Définir qui propose, qui consulte, qui décide, qui exécute et qui doit être informé.

---

## 2.2 Décider sans garder de trace

**Description**  
Une décision importante reste dans une conversation, un message ou la mémoire d’une personne.

**Conséquences**

- mêmes débats recommencés ;
- raisons perdues ;
- incohérences ;
- dépendance à une personne.

**À faire à la place**

Documenter les décisions structurantes dans `19_ARCHITECTURE_DECISIONS_0.md` ou dans le registre prévu par le projet.

---

## 2.3 Transformer une préférence en règle absolue

**Description**  
Présenter une habitude personnelle ou un choix local comme une obligation universelle.

**Exemples**

- imposer un outil parce qu’une personne le connaît ;
- déclarer une présentation « professionnelle » uniquement selon un goût personnel ;
- interdire une solution sans critère vérifiable.

**À faire à la place**

Distinguer : faits, obligations, contraintes, préférences, hypothèses et décisions.

---

## 2.4 Décision irréversible prise trop tôt

**Description**  
Prendre un engagement difficile à annuler alors que des inconnues importantes subsistent.

**Exemples**

- contrat long sans phase d’essai ;
- suppression de données sans sauvegarde ;
- publication définitive sans validation ;
- migration sans retour arrière.

**À faire à la place**

Favoriser les décisions réversibles, les prototypes, les essais limités et les plans de retour arrière.

---

## 2.5 Validation de façade

**Description**  
Demander une approbation alors que le choix est déjà imposé ou que la personne ne dispose pas des informations nécessaires.

**À faire à la place**

Donner les options, les conséquences, les éléments encore inconnus et un délai raisonnable pour examiner la proposition.

---

# 3. Anti-patterns documentaires

## 3.1 Dupliquer une règle

**Description**  
Copier la même règle dans plusieurs documents qui deviennent progressivement contradictoires.

**À faire à la place**

Choisir une source d’autorité et créer des renvois depuis les autres documents.

---

## 3.2 Document « fourre-tout »

**Description**  
Placer dans un seul fichier la vision, les tâches, les décisions, les procédures, les notes et l’historique.

**Conséquences**

- lecture difficile ;
- responsabilités confondues ;
- mise à jour risquée ;
- information introuvable.

**À faire à la place**

Une responsabilité documentaire principale par fichier. Séparer notamment présentation, organisation, inventaire, suivi, décisions et historique.

---

## 3.3 Inventaire imaginaire

**Description**  
Décrire ce qui devrait exister au lieu de lister ce qui existe réellement.

**À faire à la place**

L’inventaire reflète les fichiers et éléments présents. Les éléments prévus vont dans une roadmap, une liste de tâches ou un parking.

---

## 3.4 Documentation non mise à jour

**Description**  
Modifier le projet sans mettre à jour les documents qui servent de référence.

**Signes d’alerte**

- chemins inexistants ;
- anciennes captures ;
- procédures qui ne fonctionnent plus ;
- statut « à faire » pour une tâche terminée.

**À faire à la place**

Inclure la documentation dans les critères de fin et dans la porte qualité.

---

## 3.5 Historique utilisé comme règle active

**Description**  
Conserver d’anciennes versions sans indiquer clairement qu’elles sont archivées ou remplacées.

**À faire à la place**

Séparer les sources actives, les archives, les brouillons et les matériaux historiques. Indiquer explicitement les documents remplacés.

---

## 3.6 Statuts ambigus

**Description**  
Utiliser des mentions comme « fini », « validé », « V1 » ou « final » sans définition partagée.

**À faire à la place**

Définir les statuts du projet et les conditions nécessaires pour passer de l’un à l’autre.

---

# 4. Anti-patterns d’organisation du travail

## 4.1 Travail invisible

**Description**  
Des tâches importantes sont réalisées sans être enregistrées ni reliées à un objectif.

**Conséquences**

- charge sous-estimée ;
- doublons ;
- difficultés de reprise ;
- impossibilité d’expliquer l’avancement.

**À faire à la place**

Tracer les travaux utiles avec un niveau de détail proportionné au projet.

---

## 4.2 Tâche sans responsable

**Description**  
Une action est notée mais personne ne sait qui doit la réaliser ou la suivre.

**À faire à la place**

Associer au minimum un responsable, un état et une prochaine étape.

---

## 4.3 Faux parallélisme

**Description**  
Lancer trop de chantiers simultanément alors qu’ils dépendent des mêmes personnes ou des mêmes décisions.

**Conséquences**

- dispersion ;
- temps de reprise ;
- travaux incomplets ;
- incohérences entre branches du projet.

**À faire à la place**

Limiter le nombre de travaux réellement actifs et identifier les dépendances.

---

## 4.4 Réunion comme substitut au travail

**Description**  
Multiplier les réunions sans décision, préparation ni résultat exploitable.

**À faire à la place**

Chaque réunion doit avoir un objectif, les informations nécessaires, un responsable et une sortie attendue : décision, validation, plan d’action ou information partagée.

---

## 4.5 Dépendance à une seule personne

**Description**  
Une personne est la seule à posséder les accès, les connaissances ou la capacité d’exécuter une opération essentielle.

**À faire à la place**

Documenter, partager de manière contrôlée, prévoir un remplacement et tester la reprise.

---

# 5. Anti-patterns humains et relationnels

## 5.1 Chercher un coupable plutôt qu’une cause

**Description**  
Réagir à un incident en accusant une personne sans analyser le système, les contraintes et les contrôles manquants.

**À faire à la place**

Décrire les faits, les impacts, les causes contributives et les améliorations nécessaires. La responsabilité individuelle peut être examinée sans empêcher l’analyse du système.

---

## 5.2 Confondre désaccord et opposition personnelle

**Description**  
Traiter une objection sur le projet comme une attaque contre une personne ou une équipe.

**À faire à la place**

Reformuler le besoin, les faits observés, les préoccupations et la demande concrète.

---

## 5.3 Solliciter sans donner de contexte

**Description**  
Demander une validation ou un travail sans expliquer l’objectif, le périmètre, les contraintes ou le niveau d’urgence.

**À faire à la place**

Fournir les éléments nécessaires pour que la personne puisse répondre utilement.

---

## 5.4 Ignorer les personnes affectées

**Description**  
Concevoir une solution sans consulter ou informer les personnes qui devront l’utiliser ou en subir les effets.

**Conséquences**

- rejet ;
- usages détournés ;
- risques éthiques ;
- besoins essentiels oubliés.

**À faire à la place**

Identifier les parties prenantes, prévoir une consultation proportionnée et documenter les impacts.

---

## 5.5 Accessibilité ajoutée à la fin

**Description**  
Considérer l’accessibilité comme une correction facultative après conception.

**À faire à la place**

Intégrer l’accessibilité dans les besoins, les interfaces, les contenus, les tests et les critères de validation.

---

# 6. Anti-patterns de données et d’information

## 6.1 Collecter « au cas où »

**Description**  
Conserver des données sans finalité claire, durée définie ou besoin réel.

**Conséquences**

- risque juridique ;
- exposition inutile ;
- coûts de stockage ;
- difficulté de nettoyage.

**À faire à la place**

Définir la finalité, la base de traitement, les accès, la durée, la suppression et les droits associés.

---

## 6.2 Mélanger faits, estimations et interprétations

**Description**  
Présenter une hypothèse ou une opinion comme une donnée certaine.

**À faire à la place**

Étiqueter clairement la nature de chaque information et sa source.

---

## 6.3 Modifier la source originale

**Description**  
Corriger directement un document, fichier ou jeu de données reçu sans conserver l’original.

**À faire à la place**

Conserver la source originale de manière protégée et produire une copie de travail, une transformation ou une version corrigée traçable.

---

## 6.4 Effacer silencieusement une anomalie

**Description**  
Nettoyer une donnée ou masquer une erreur sans conserver la trace du problème.

**À faire à la place**

Conserver l’information utile, signaler l’anomalie et documenter la correction appliquée.

---

## 6.5 Sauvegarde jamais restaurée

**Description**  
Déclarer les données protégées parce qu’une sauvegarde existe, sans avoir testé sa restauration.

**À faire à la place**

Tester périodiquement la restauration, les délais, les droits d’accès et l’intégrité des sauvegardes.

---

# 7. Anti-patterns techniques

## 7.1 Composant fourre-tout

**Description**  
Regrouper des responsabilités sans rapport dans un même module, fichier, classe, service ou script.

**À faire à la place**

Définir une responsabilité claire, des interfaces explicites et des limites compréhensibles.

---

## 7.2 Valeurs et chemins codés en dur

**Description**  
Inscrire directement dans le code des chemins, identifiants, adresses, mots de passe, dates ou paramètres qui varient selon l’environnement.

**À faire à la place**

Utiliser une configuration contrôlée, documentée et séparée des secrets.

---

## 7.3 Erreur avalée

**Description**  
Ignorer une erreur, retourner un succès trompeur ou masquer une anomalie à l’utilisateur.

**À faire à la place**

Gérer l’erreur au bon niveau, conserver une trace utile et fournir un message compréhensible sans exposer d’informations sensibles.

---

## 7.4 Correction sans test de non-régression

**Description**  
Corriger un défaut sans vérifier qu’il ne réapparaîtra pas.

**À faire à la place**

Ajouter un test ou un contrôle reproductible lorsqu’il est raisonnablement possible de le faire.

---

## 7.5 Dépendance implicite à l’environnement

**Description**  
Supposer un système, une locale, un ordre de fichiers, un fuseau horaire, un encodage ou une version d’outil sans le déclarer.

**À faire à la place**

Rendre les hypothèses explicites, les tester et documenter les environnements supportés.

---

## 7.6 Modification directe en production

**Description**  
Changer un système actif sans procédure, sauvegarde, validation ni possibilité de retour arrière.

**À faire à la place**

Préparer, tester, approuver, sauvegarder, déployer de manière contrôlée et vérifier le résultat.

---

## 7.7 Automatiser un processus incompris

**Description**  
Automatiser une opération dont les règles, exceptions et responsabilités ne sont pas stabilisées.

**À faire à la place**

Comprendre et documenter le processus avant de l’automatiser. Conserver une supervision humaine adaptée au risque.

---

# 8. Anti-patterns de sécurité

## 8.1 Sécurité par secret du fonctionnement

**Description**  
Croire qu’un système est sûr uniquement parce que son fonctionnement n’est pas public.

**À faire à la place**

Utiliser des protections vérifiables : contrôle d’accès, chiffrement adapté, journalisation, mises à jour, tests et procédures d’incident.

---

## 8.2 Secret dans le dépôt ou la documentation

**Description**  
Stocker un mot de passe, une clé, un jeton, une donnée privée ou un accès réel dans un espace partagé ou public.

**À faire à la place**

Utiliser un gestionnaire de secrets, des variables protégées et des exemples fictifs clairement identifiés.

---

## 8.3 Donner tous les droits par simplicité

**Description**  
Accorder des permissions excessives pour éviter de configurer des rôles précis.

**À faire à la place**

Appliquer le moindre privilège et réviser régulièrement les accès.

---

## 8.4 Exécuter un contenu reçu

**Description**  
Ouvrir, importer ou exécuter automatiquement un fichier, script, modèle ou contenu externe non vérifié.

**À faire à la place**

Traiter les entrées comme non fiables, valider les formats, isoler les traitements et empêcher les effets de bord non autorisés.

---

## 8.5 Reporter indéfiniment une vulnérabilité connue

**Description**  
Conserver un risque de sécurité sans responsable, échéance, protection temporaire ni décision formelle.

**À faire à la place**

Qualifier le risque, appliquer une mesure compensatoire, décider du traitement et suivre sa résolution.

---

# 9. Anti-patterns juridiques, éthiques et contractuels

## 9.1 Copier un modèle juridique sans adaptation

**Description**  
Publier des mentions légales, conditions, politiques ou contrats génériques sans vérifier leur adéquation réelle.

**À faire à la place**

Identifier les obligations applicables, adapter les modèles et faire valider les documents lorsque nécessaire.

---

## 9.2 Accepter des conditions non lues

**Description**  
Utiliser un service ou une ressource sans examiner les licences, restrictions, responsabilités, transferts de données ou conditions de sortie.

**À faire à la place**

Évaluer les clauses importantes avant engagement et conserver la preuve de la version acceptée.

---

## 9.3 Confondre possibilité technique et droit de faire

**Description**  
Considérer qu’une donnée ou un contenu accessible peut automatiquement être copié, analysé, publié ou réutilisé.

**À faire à la place**

Vérifier la finalité, les droits, la licence, la confidentialité, les règles contractuelles et les droits des personnes.

---

## 9.4 Consentement forcé ou trompeur

**Description**  
Présenter une option comme libre alors que le refus empêche abusivement l’accès au service ou que l’information est incomplète.

**À faire à la place**

Employer une base appropriée, une information claire et des choix réellement compréhensibles.

---

# 10. Anti-patterns liés à l’intelligence artificielle

## 10.1 Prendre une réponse d’IA pour une preuve

**Description**  
Utiliser une réponse générée comme source d’autorité sans vérification.

**À faire à la place**

Contrôler les faits, les calculs, les références, le contexte et les conséquences avant utilisation.

---

## 10.2 Confier une décision humaine à l’IA

**Description**  
Laisser un système génératif décider seul d’une action ayant un impact important sur une personne, un droit, une sécurité ou un engagement.

**À faire à la place**

Maintenir une décision humaine réelle, informée et traçable, avec possibilité de contestation lorsque nécessaire.

---

## 10.3 Envoyer des données sensibles sans contrôle

**Description**  
Copier dans un outil d’IA des données confidentielles, personnelles, contractuelles ou stratégiques sans connaître leur traitement.

**À faire à la place**

Minimiser, anonymiser ou exclure les données ; vérifier les paramètres, le fournisseur, les conditions et les règles du projet.

---

## 10.4 Cacher l’usage de l’IA lorsqu’il est significatif

**Description**  
Faire croire qu’un contenu, une analyse ou une décision est entièrement humaine alors que l’intervention de l’IA modifie substantiellement sa nature ou son niveau de confiance.

**À faire à la place**

Assurer une transparence proportionnée au contexte, au risque et aux attentes légitimes des personnes concernées.

---

## 10.5 Automatiser la publication sans garde-fou

**Description**  
Autoriser une IA à publier, envoyer, supprimer, acheter, modifier ou déclencher une action externe sans limites ni validation adaptées.

**À faire à la place**

Définir les actions autorisées, les seuils, les contrôles, les journaux, le bouton d’arrêt et le responsable humain.

---

# 11. Anti-patterns de fournisseurs et dépendances

## 11.1 Dépendance sans stratégie de sortie

**Description**  
Construire une partie essentielle du projet autour d’un fournisseur sans possibilité réaliste de récupérer les données ou de poursuivre autrement.

**À faire à la place**

Évaluer l’export, les formats, les coûts de sortie, les délais, la réversibilité et les solutions de remplacement.

---

## 11.2 Choisir uniquement sur le prix d’entrée

**Description**  
Ignorer les coûts d’intégration, de formation, d’exploitation, de maintenance, de migration et de sortie.

**À faire à la place**

Évaluer le coût total, les risques et la valeur réelle sur la durée pertinente.

---

## 11.3 Dépendance non suivie

**Description**  
Utiliser un logiciel, service, contenu ou composant sans responsable de suivi, version connue ni procédure de mise à jour.

**À faire à la place**

Maintenir un registre des dépendances, de leurs licences, versions, risques et responsables.

---

# 12. Anti-patterns de qualité et de test

## 12.1 Tester seulement le cas normal

**Description**  
Vérifier uniquement le scénario attendu et ignorer les cas vides, invalides, limites, indisponibles ou contradictoires.

**À faire à la place**

Tester les cas normaux, vides, invalides, limites, erreurs, reprises et usages réels pertinents.

---

## 12.2 Confondre démonstration et validation

**Description**  
Considérer qu’une présentation réussie prouve que le projet fonctionne dans toutes les conditions prévues.

**À faire à la place**

Définir des critères mesurables, des preuves et des conditions de test représentatives.

---

## 12.3 Qualité vérifiée uniquement à la fin

**Description**  
Reporter tous les contrôles à la veille de la livraison.

**Conséquences**

- corrections coûteuses ;
- défauts structurels ;
- choix impossibles à remettre en cause ;
- validation sous pression.

**À faire à la place**

Utiliser des portes qualité progressives et vérifier les éléments critiques dès qu’ils deviennent testables.

---

## 12.4 Corriger les symptômes uniquement

**Description**  
Appliquer des corrections locales répétées sans traiter la cause commune.

**À faire à la place**

Analyser les causes, chercher les occurrences similaires et mettre en place une prévention proportionnée.

---

# 13. Anti-patterns de livraison et d’exploitation

## 13.1 Livraison sans responsable après lancement

**Description**  
Le projet est livré sans personne chargée du support, des incidents, des mises à jour ou des décisions futures.

**À faire à la place**

Définir la propriété opérationnelle, les contacts, les procédures et les niveaux de service attendus.

---

## 13.2 Mise en service sans plan de retour arrière

**Description**  
Déployer un changement critique sans possibilité de revenir à l’état précédent.

**À faire à la place**

Prévoir sauvegarde, seuils d’arrêt, restauration, critères de succès et responsable de la décision de retour.

---

## 13.3 « Temporaire » permanent

**Description**  
Conserver indéfiniment une solution provisoire, un accès exceptionnel, une dérogation ou une copie de secours devenue active.

**À faire à la place**

Associer toute mesure temporaire à une échéance, un responsable et une condition de sortie.

---

## 13.4 Projet sans maintenance ni fin prévue

**Description**  
Créer un service, une documentation ou une infrastructure sans prévoir son entretien, son archivage ou son arrêt.

**À faire à la place**

Définir le cycle de vie complet, y compris la maintenance, la transmission, la cessation et la suppression contrôlée.

---

# 14. Anti-patterns de clôture

## 14.1 Déclarer le projet terminé parce que l’équipe s’arrête

**Description**  
Confondre fin des travaux et clôture réelle.

**À faire à la place**

Vérifier les livrables, les accès, les données, les contrats, les obligations, les archives, les responsabilités et les enseignements.

---

## 14.2 Abandon silencieux

**Description**  
Laisser un projet, une page, un service ou une documentation accessible alors qu’il n’est plus maintenu.

**À faire à la place**

Informer clairement, sécuriser, archiver, rediriger ou retirer selon le plan de cessation.

---

## 14.3 Ne pas apprendre du projet

**Description**  
Clôturer sans analyser ce qui a fonctionné, échoué ou devrait être transmis.

**À faire à la place**

Produire un retour d’expérience proportionné et transformer les enseignements utiles en décisions, modèles ou améliorations de Fondation.

---

# 15. Registre des anti-patterns observés

Utiliser ce tableau pour suivre les problèmes réellement rencontrés.

| Identifiant | Date | Anti-pattern observé | Contexte | Impact | Cause probable | Correction | Prévention | Responsable | État |
|---|---|---|---|---|---|---|---|---|---|
| AP-001 | AAAA-MM-JJ | À compléter | À compléter | faible / moyen / fort / critique | À analyser | À compléter | À compléter | À compléter | ouvert |

États possibles :

- signalé ;
- en analyse ;
- correction prévue ;
- corrigé ;
- prévention mise en place ;
- accepté temporairement ;
- clos.

---

# 16. Fiche d’analyse d’un anti-pattern

```markdown
# AP-XXX — Nom de l’anti-pattern

## Contexte

Décrire la situation sans jugement personnel.

## Faits observés

- ...

## Risques et conséquences

- ...

## Cause ou facteurs contributifs

- ...

## Correction immédiate

- ...

## Correction durable

- ...

## Prévention

- règle ;
- test ;
- automatisation ;
- documentation ;
- formation ;
- contrôle qualité ;
- autre.

## Responsable

...

## Échéance

AAAA-MM-JJ

## Vérification de clôture

...
```

---

# 17. Liste de contrôle rapide

Avant de valider une solution, vérifier :

- répond-elle au besoin plutôt qu’à une préférence ?
- masque-t-elle une erreur ou un risque ?
- crée-t-elle une dépendance difficile à quitter ?
- la décision est-elle comprise et traçable ?
- les personnes concernées ont-elles été prises en compte ?
- les données collectées sont-elles réellement nécessaires ?
- les responsabilités sont-elles explicites ?
- la solution peut-elle être testée et reprise ?
- la documentation active sera-t-elle mise à jour ?
- existe-t-il un plan d’exploitation, de maintenance et de fin ?

Une réponse négative n’interdit pas automatiquement la solution. Elle impose une analyse, une décision consciente et, si nécessaire, une mesure compensatoire.

---

## Documents liés

- `01_CONSTITUTION_0.md` — principes et invariants du projet ;
- `02_ROADMAP_CLAUDE_0.md` — progression et organisation de la réalisation ;
- `04_ARCHITECTURE_0.md` — composants, responsabilités et frontières ;
- `06_REGISTRE_0.md` — informations structurées et traçabilité ;
- `12_SECURITY_0.md` — sécurité ;
- `13_LICENSE_POLICY_0.md` — licences et droits d’utilisation ;
- `15_TESTS_0.md` — stratégie de test ;
- `16_QUALITY_GATE_0.md` — critères de validation ;
- `18_INTERFACES_0.md` — échanges et responsabilités aux frontières ;
- `19_ARCHITECTURE_DECISIONS_0.md` — décisions structurantes ;
- `20_CHARTE_IA_0.md` — usages de l’intelligence artificielle ;
- `22_DECISION_TREE.md` — aide à l’orientation ;
- `25_PARKING_0.md` — idées et demandes non retenues pour l’instant ;
- `35_GOUVERNANCE_0.md` — rôles, pouvoirs et arbitrages ;
- `39_PLAN_DE_CESSATION_0.md` — arrêt, transmission et clôture.

---

## Règle finale

> Le but n’est pas d’interdire toute imperfection. Le but est d’éviter qu’une facilité locale devienne une faiblesse durable et invisible.
