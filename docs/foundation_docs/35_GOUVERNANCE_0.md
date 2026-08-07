# 35_GOUVERNANCE

> Statut : V0 pré-rempli — à adapter puis valider  
> Source d’autorité : **répartition des pouvoirs, responsabilités, contrôles et procédures de décision**
>
> Ce document est un modèle universel. Il doit être adapté aux personnes, instances, obligations et risques réels du projet avant son passage en V1.

## Objectif

Définir clairement :

- qui porte le projet ;
- qui peut décider ;
- qui peut engager des ressources ;
- qui réalise le travail ;
- qui contrôle ou valide ;
- qui peut publier, signer, acheter, payer, recruter, transmettre, modifier, suspendre ou arrêter ;
- comment les désaccords, urgences et conflits d’intérêts sont traités ;
- comment le projet continue lorsqu’une personne clé est absente.

La gouvernance évite notamment :

- les décisions implicites ;
- les responsabilités supposées mais jamais attribuées ;
- la concentration invisible du pouvoir ;
- les validations de façade ;
- les conflits d’intérêts non déclarés ;
- les engagements financiers ou juridiques non autorisés ;
- les changements arbitraires ;
- l’écart entre les règles écrites et les pratiques réelles ;
- la dépendance totale à une seule personne ;
- l’impossibilité de savoir qui doit agir en cas de problème.

La gouvernance ne remplace ni la loi, ni les contrats, ni `01_CONSTITUTION_0.md`. Elle traduit les règles supérieures en responsabilités et procédures concrètes.

---

## 1. Périmètre

Ce document couvre :

- les personnes, rôles, équipes et instances ;
- les pouvoirs associés à chaque rôle ;
- les délégations et remplacements ;
- les décisions ordinaires, importantes et critiques ;
- les validations et contrôles ;
- les engagements financiers, contractuels ou publics ;
- les conflits d’intérêts ;
- les décisions urgentes ;
- les contestations et réexamens ;
- la continuité et la transmission du projet.

Il peut s’appliquer à :

- un projet individuel ;
- une équipe informelle ;
- une entreprise ou un commerce ;
- une association ;
- une administration ;
- un projet logiciel ou documentaire ;
- un événement ;
- un service ;
- un projet culturel, scientifique, éducatif ou matériel.

Les politiques spécialisées restent décrites dans leurs documents d’autorité, notamment :

- sécurité : `12_SECURITY_0.md` ;
- décisions structurantes : `19_ARCHITECTURE_DECISIONS_0.md` ;
- IA : `20_CHARTE_IA_0.md` ;
- RGPD et obligations de publication : `33_RGPD_ET_MENTIONS_LEGALES_0.md` ;
- modération : `36_MODERATION_0.md` ;
- contenus sensibles : `37_CONTENUS_SENSIBLES_0.md` ;
- droits des personnes : `38_DROITS_DES_PERSONNES_0.md` ;
- cessation ou transmission : `39_PLAN_DE_CESSATION_0.md`.

---

## 2. Principes de gouvernance

1. **Toute responsabilité importante doit être attribuée.**
2. **Toute décision importante doit être traçable.**
3. **Le pouvoir réel doit correspondre aux permissions, mandats et moyens réels.**
4. **La personne qui exécute ne doit pas toujours être la seule à contrôler.**
5. **Le cumul de rôles est possible, mais doit être visible.**
6. **Une personne directement concernée par un litige ne devrait pas décider seule.**
7. **Une décision urgente doit être proportionnée, temporaire si possible et réexaminée.**
8. **Une validation ne vaut que si la personne dispose des informations et de l’autorité nécessaires.**
9. **Aucun outil, fournisseur ou système automatisé ne détient une autorité implicite.**
10. **Les décisions concernant des personnes, la sécurité, l’argent ou des engagements irréversibles reçoivent une prudence renforcée.**
11. **Les sujets nécessaires mais non tranchés sont enregistrés dans `25_PARKING_0.md`.**
12. **La gouvernance réelle prime sur l’organigramme décoratif.**

---

## 3. Hiérarchie des autorités

Les décisions respectent l’ordre suivant :

1. lois, règlements, décisions judiciaires et obligations externes applicables ;
2. statuts, contrats, conventions, mandats ou actes constitutifs applicables ;
3. `01_CONSTITUTION_0.md` ;
4. présent document de gouvernance ;
5. politiques spécialisées ;
6. décisions formellement enregistrées ;
7. procédures opérationnelles ;
8. choix d’organisation ou d’implémentation.

Une règle inférieure ne peut pas contredire une règle supérieure.

En cas de conflit :

- suspendre l’application contestée si le risque le justifie ;
- identifier les règles concernées ;
- demander l’autorité compétente ;
- enregistrer l’arbitrage ;
- corriger les documents devenus incohérents.

---

## 4. Rôles génériques

Les rôles ci-dessous sont des fonctions, pas nécessairement des postes. Une même personne peut en cumuler plusieurs dans un petit projet.

### 4.1 Porteur ou propriétaire du projet

Garantit la finalité, la continuité et l’arbitrage général.

Responsabilités possibles :

- maintenir la vision ;
- arbitrer les priorités générales ;
- approuver les changements majeurs de périmètre ;
- désigner les responsables ;
- assurer la continuité ou la transmission ;
- garantir que les responsabilités légales et financières sont attribuées.

Limites :

- ne peut pas écarter une obligation supérieure au nom de la vision ;
- ne devrait pas décider seul lorsqu’il est directement intéressé ;
- doit rendre visibles les délégations importantes.

### 4.2 Responsable de projet

Coordonne la réalisation et la circulation de l’information.

Responsabilités possibles :

- planifier et suivre ;
- coordonner les responsables ;
- préparer les arbitrages ;
- signaler les écarts, risques et blocages ;
- maintenir les documents de suivi ;
- vérifier que les décisions sont appliquées.

Il ne reçoit pas automatiquement le pouvoir de signer, payer, engager juridiquement ou modifier la finalité du projet.

### 4.3 Responsable métier ou fonctionnel

Garantit que le résultat répond au besoin réel.

Responsabilités possibles :

- définir les règles métier ;
- valider les besoins ;
- accepter ou refuser les résultats fonctionnels ;
- arbitrer les priorités métier ;
- expliquer les exceptions.

### 4.4 Responsable technique ou opérationnel

Garantit la faisabilité, la fiabilité et l’exploitation du dispositif.

Responsabilités possibles :

- concevoir et mettre en œuvre ;
- assurer la maintenance ;
- gérer les accès techniques ;
- préserver les sauvegardes et journaux ;
- signaler les risques techniques ;
- proposer les évolutions structurantes.

Il ne doit pas créer seul des règles métier, juridiques ou éditoriales par simple choix technique.

### 4.5 Responsable financier

Contrôle les budgets, dépenses, recettes et engagements financiers.

Responsabilités possibles :

- vérifier la disponibilité budgétaire ;
- autoriser ou contrôler les dépenses selon les seuils ;
- suivre les engagements ;
- vérifier les pièces justificatives ;
- signaler les dépassements ;
- préparer les comptes ou rapports nécessaires.

### 4.6 Responsable juridique, conformité ou données

Supervise les sujets juridiques, contractuels, réglementaires et les droits des personnes.

Responsabilités possibles :

- identifier les obligations applicables ;
- vérifier les contrats et conditions ;
- superviser les demandes relatives aux données ;
- proposer une suspension préventive ;
- recommander un avis professionnel externe ;
- documenter les limites ou incertitudes.

Ce rôle ne doit pas être présenté comme avocat, juriste, délégué à la protection des données ou autre qualité réglementée si cette qualité n’existe pas réellement.

### 4.7 Responsable éditorial, communication ou publication

Garantit la qualité, l’exactitude et l’adéquation des contenus diffusés.

Responsabilités possibles :

- valider les contenus publics ;
- distinguer faits, opinions, hypothèses et décisions ;
- contrôler les sources ;
- appliquer les règles de ton, marque et accessibilité ;
- gérer les corrections et retraits.

### 4.8 Responsable sécurité ou continuité

Coordonne la prévention, la réponse aux incidents et la continuité.

Responsabilités possibles :

- évaluer les risques ;
- définir les mesures minimales ;
- suspendre temporairement une action dangereuse ;
- coordonner la réponse à incident ;
- vérifier les sauvegardes et plans de reprise ;
- organiser les exercices utiles.

### 4.9 Réviseur, contrôleur ou validateur

Apporte une vérification indépendante ou complémentaire.

Il peut contrôler :

- la conformité ;
- la qualité ;
- les finances ;
- la sécurité ;
- le résultat métier ;
- la documentation ;
- les preuves.

Le validateur doit connaître le périmètre exact de sa validation.

### 4.10 Contributeur ou exécutant

Réalise une partie du travail ou propose une contribution.

Responsabilités :

- respecter le mandat reçu ;
- signaler les incertitudes ;
- conserver les preuves nécessaires ;
- ne pas présenter une proposition comme une décision ;
- demander un arbitrage lorsque le mandat est dépassé.

### 4.11 Utilisateur, bénéficiaire ou personne concernée

Peut recevoir, utiliser ou subir les effets du projet.

Selon le projet, il peut disposer de droits de :

- consultation ;
- retour ;
- contestation ;
- correction ;
- retrait ;
- participation ;
- représentation.

### 4.12 Conseil ou expertise externe

Un avis externe peut être demandé pour une question spécialisée.

La trace doit préciser :

- la question posée ;
- le périmètre ;
- les informations transmises ;
- l’avis reçu ;
- les éventuelles réserves ;
- la décision finale du projet.

L’avis aide à décider. Il ne remplace pas automatiquement l’autorité compétente.

---

## 5. Cartographie des responsabilités

Pour chaque activité importante, indiquer au minimum :

- qui **décide** ;
- qui **réalise** ;
- qui **valide ou contrôle** ;
- qui doit être **consulté** ;
- qui doit être **informé** ;
- qui assure le **remplacement**.

### Modèle de matrice

| Activité ou décision | Décide | Réalise | Contrôle/valide | Consulté | Informé | Remplaçant |
|---|---|---|---|---|---|---|
| `«ACTIVITE»` | `«ROLE»` | `«ROLE»` | `«ROLE»` | `«ROLE»` | `«ROLE»` | `«ROLE»` |

Une activité critique sans décideur ou sans remplaçant constitue un risque à traiter.

---

## 6. Mandats et délégations

Une délégation doit préciser :

- le délégant ;
- le délégataire ;
- le pouvoir transmis ;
- les limites ;
- le montant ou périmètre autorisé ;
- la date de début ;
- la date de fin ou condition de révocation ;
- les obligations de compte rendu ;
- les cas nécessitant un nouvel accord.

Une délégation :

- ne doit pas être supposée ;
- peut être retirée ;
- ne supprime pas nécessairement la responsabilité du délégant ;
- ne permet pas de déléguer à nouveau sans autorisation ;
- doit être compatible avec les permissions techniques et contractuelles.

---

## 7. Cumul des rôles et séparation des fonctions

Dans un projet individuel, une seule personne peut cumuler tous les rôles. Ce n’est pas interdit, mais cela doit être visible.

La séparation est particulièrement souhaitable lorsque la même personne pourrait :

- demander et approuver une dépense ;
- créer et valider un paiement ;
- produire et certifier seule un résultat sensible ;
- administrer et modifier les journaux ;
- publier et décider seule d’une contestation ;
- développer et accepter seule une fonction critique ;
- choisir un fournisseur dont elle tire un avantage personnel.

En l’absence de séparation possible :

- documenter le cumul ;
- renforcer les preuves ;
- prévoir une revue ultérieure ;
- limiter les actions irréversibles ;
- solliciter un contrôle externe lorsque l’enjeu le justifie.

---

## 8. Catégories de décisions

### 8.1 Décision opérationnelle

Décision réversible, à faible impact, conforme aux règles existantes.

Exemples :

- corriger une faute ;
- déplacer une réunion ;
- ajuster une tâche ;
- remplacer un consommable équivalent ;
- refuser une contribution manifestement hors périmètre.

Trace minimale : auteur, date, action si une trace est utile.

### 8.2 Décision importante

Change une règle, un budget, un responsable, une structure, une visibilité, une méthode ou un engagement significatif.

Exemples :

- modifier un document d’autorité ;
- choisir un fournisseur ;
- engager une dépense importante ;
- modifier une politique de conservation ;
- ajouter un public ou un usage ;
- changer une date majeure.

Trace minimale : contexte, options, décision, motif, responsable, date et impacts.

### 8.3 Décision critique

Présente un risque élevé, touche des personnes, engage fortement le projet ou est difficilement réversible.

Exemples :

- signer un contrat majeur ;
- publier une information sensible ;
- supprimer des données ou preuves ;
- licencier, exclure ou sanctionner ;
- lancer un service critique ;
- arrêter, vendre ou transmettre le projet ;
- modifier la constitution du projet.

Trace minimale renforcée : contexte, autorité, options, risques, avis, décision, justification, preuves, responsable de mise en œuvre et date de réexamen.

---

## 9. Procédure de décision

Une décision importante ou critique suit, sauf urgence :

1. **Question** — que faut-il réellement trancher ?
2. **Autorité** — qui a le pouvoir de décider ?
3. **Références** — quelles règles, obligations et décisions antérieures s’appliquent ?
4. **Informations** — les faits disponibles sont-ils suffisants ?
5. **Options** — quelles solutions réalistes existent ?
6. **Impacts** — quels effets humains, financiers, juridiques, environnementaux, techniques ou réputationnels ?
7. **Consultations** — qui doit être entendu ?
8. **Décision** — quelle option est retenue ?
9. **Motif** — pourquoi ?
10. **Application** — qui fait quoi et pour quand ?
11. **Communication** — qui doit être informé et comment ?
12. **Réexamen** — quand ou dans quelles conditions revoir la décision ?

### Modèle de fiche

```md
## DECISION-AAAA-MM-JJ-XXX — «TITRE»

- Catégorie : opérationnelle | importante | critique
- Statut : proposée | adoptée | refusée | suspendue | remplacée | annulée
- Autorité de décision :
- Responsable de mise en œuvre :
- Contrôle ou validation :
- Personnes consultées :
- Documents d’autorité :
- Contexte :
- Faits établis :
- Incertitudes :
- Options examinées :
- Décision :
- Motif :
- Impacts et risques acceptés :
- Ressources engagées :
- Date d’effet :
- Communication prévue :
- Date ou condition de réexamen :
```

Les décisions structurantes peuvent être enregistrées dans `19_ARCHITECTURE_DECISIONS_0.md` ou dans un registre dédié.

---

## 10. Modes de décision collective

Le projet choisit explicitement son mode selon le sujet :

- décision d’une personne mandatée ;
- consentement ;
- consensus ;
- vote à majorité simple ;
- majorité qualifiée ;
- unanimité ;
- avis consultatif suivi d’un arbitrage ;
- double validation ;
- décision provisoire expérimentale.

Pour chaque instance collective, préciser :

- les membres ;
- les droits de vote ;
- le quorum ;
- la majorité requise ;
- la gestion des abstentions ;
- le traitement des égalités ;
- le mode de convocation ;
- les délais ;
- la conservation des procès-verbaux ;
- les règles de confidentialité.

---

## 11. Gouvernance financière et contractuelle

À documenter :

- qui prépare un achat ou contrat ;
- qui compare les offres ;
- qui autorise l’engagement ;
- qui signe ;
- qui réceptionne ;
- qui vérifie la facture ;
- qui paie ;
- qui contrôle a posteriori ;
- les seuils nécessitant plusieurs validations ;
- les règles d’exception ;
- les conflits d’intérêts ;
- la propriété des actifs acquis.

### Exemple de seuils à adapter

| Montant ou niveau d’engagement | Autorité requise | Contrôle complémentaire |
|---|---|---|
| Faible | responsable désigné | trace simple |
| Moyen | responsable + budget | vérification indépendante |
| Élevé | instance compétente | décision formelle et contrat |
| Critique ou pluriannuel | autorité supérieure | avis financier/juridique |

Les montants réels ne doivent pas être inventés : ils sont définis par le projet.

---

## 12. Gouvernance documentaire

Chaque document d’autorité doit avoir :

- un objectif ;
- un périmètre ;
- un responsable ;
- un statut ;
- une version ou date de validation ;
- des références ;
- une procédure de modification ;
- un emplacement officiel.

Une règle ne doit pas être dupliquée comme si plusieurs sources étaient également souveraines. Les autres documents renvoient vers la source d’autorité.

---

## 13. Gouvernance technique, des données et des outils

À préciser lorsque pertinent :

- qui administre les outils ;
- qui attribue les accès ;
- qui possède les comptes maîtres ;
- qui détient les clés, domaines, licences et sauvegardes ;
- qui autorise une automatisation ;
- qui valide une migration ;
- qui peut restaurer, supprimer ou exporter ;
- qui contrôle les journaux ;
- qui décide de l’usage d’une IA ;
- qui accepte un composant tiers.

Le code, la configuration ou l’outil ne doit pas devenir une gouvernance cachée.

Les permissions techniques doivent refléter les rôles documentés et être revues lorsque les responsabilités changent.

---

## 14. Décisions urgentes

Une mesure d’urgence peut être prise pour :

- protéger une personne ;
- interrompre un danger ;
- préserver une preuve ;
- contenir un incident ;
- empêcher une dépense ou publication manifestement risquée ;
- assurer la continuité minimale.

Règles :

- l’urgence doit être réelle et documentée ;
- la mesure doit être proportionnée ;
- elle est temporaire lorsque la décision définitive n’est pas encore prise ;
- l’autorité normale est informée dès que possible ;
- la trace est créée sans délai injustifié ;
- un réexamen est obligatoire ;
- l’urgence ne sert pas à contourner durablement les règles.

---

## 15. Conflits d’intérêts

Un conflit d’intérêts existe lorsqu’une personne appelée à décider ou contrôler peut tirer un avantage personnel, financier, professionnel, familial, politique ou réputationnel du résultat.

La personne concernée doit :

- déclarer le conflit réel, potentiel ou apparent ;
- s’abstenir d’influencer la décision si nécessaire ;
- se récuser lorsque le risque est sérieux ;
- laisser une autre autorité décider lorsque possible ;
- conserver une trace de la gestion du conflit.

Dans un projet individuel sans alternative :

- expliquer pourquoi la décision ne pouvait pas être déléguée ;
- limiter sa portée ;
- renforcer la traçabilité ;
- prévoir un contrôle ultérieur.

---

## 16. Désaccords, contestations et appels

Le projet précise :

- qui peut contester ;
- dans quel délai ;
- par quel canal ;
- qui examine la contestation ;
- si l’exécution est suspendue ;
- quelles preuves sont recevables ;
- si un second niveau de recours existe ;
- comment la décision finale est communiquée.

Le réexamen vérifie :

- la compétence de l’autorité initiale ;
- la qualité des informations ;
- l’absence ou la gestion du conflit d’intérêts ;
- la proportionnalité ;
- l’existence d’une solution moins dommageable ;
- la cohérence avec les décisions antérieures ;
- la nécessité de maintenir, corriger, remplacer ou annuler.

---

## 17. Réunions et instances

Pour chaque réunion décisionnelle, préciser :

- l’objectif ;
- les personnes invitées ;
- les documents préparatoires ;
- les décisions attendues ;
- la personne qui anime ;
- la personne qui consigne ;
- le mode de validation du compte rendu ;
- les actions, responsables et échéances ;
- la confidentialité éventuelle.

Une réunion sans décision ni action attendue peut être remplacée par un autre mode de coordination.

---

## 18. Continuité et remplacement

Chaque rôle critique doit disposer, selon le risque, de :

- coordonnées à jour ;
- suppléant ou procédure d’escalade ;
- documentation minimale ;
- accès transférables ;
- sauvegardes ;
- procédure d’absence ;
- procédure de départ ;
- inventaire des actifs, contrats et secrets nécessaires.

Le projet ne doit pas devenir inutilisable parce qu’une seule personne détient :

- un mot de passe ;
- un domaine ;
- une clé ;
- un contrat ;
- une connaissance non documentée ;
- un accès bancaire ;
- la seule copie d’un document essentiel.

---

## 19. Révision de la gouvernance

La gouvernance est revue :

- à chaque changement majeur de périmètre ;
- lors de l’arrivée ou du départ d’une personne clé ;
- après un incident ;
- après une contestation importante ;
- lors d’une évolution juridique ou contractuelle ;
- avant une mise en production ou ouverture au public ;
- avant une transmission, fusion ou cessation ;
- périodiquement selon le niveau de risque.

La révision vérifie l’écart entre :

- les rôles écrits ;
- les pouvoirs techniques ;
- les pratiques réelles ;
- les contrats ;
- les attentes des personnes concernées.

---

## 20. Registre des rôles

| Rôle | Titulaire | Suppléant | Pouvoirs principaux | Limites | Début | Fin/revue |
|---|---|---|---|---|---|---|
| `«ROLE»` | `«PERSONNE»` | `«PERSONNE»` | `«POUVOIRS»` | `«LIMITES»` | `«DATE»` | `«DATE»` |

## 21. Registre des délégations

| ID | Délégant | Délégataire | Pouvoir délégué | Limites | Début | Fin | Statut |
|---|---|---|---|---|---|---|---|
| `DEL-001` | `«...»` | `«...»` | `«...»` | `«...»` | `«DATE»` | `«DATE»` | active |

## 22. Registre des conflits d’intérêts

| ID | Personne/rôle | Sujet | Nature du conflit | Mesure prise | Décideur de remplacement | Statut |
|---|---|---|---|---|---|---|
| `CI-001` | `«...»` | `«...»` | `«...»` | `«...»` | `«...»` | ouvert |

---

## 23. Invariants

- Aucune responsabilité critique sans titulaire ou procédure de remplacement.
- Aucune décision importante sans autorité identifiable.
- Aucun engagement financier ou contractuel sans mandat adapté.
- Aucun pouvoir sensible sans limite ni trace.
- Aucune décision définitive en présence d’un conflit d’intérêts grave non traité.
- Aucune automatisation ne devient décideur implicite.
- Aucune règle essentielle ne reste cachée uniquement dans un outil, un code ou une habitude.
- Aucune suppression de trace destinée à rendre une décision invisible.
- Aucun sujet nécessaire mais non tranché ne doit être oublié : il va dans `25_PARKING_0.md`.

---

## 24. Anti-patterns

- « Tout le monde est responsable », donc personne ne l’est réellement.
- Le fondateur possède tous les accès sans procédure de transmission.
- Une personne prépare, approuve et contrôle seule toutes les dépenses.
- Un prestataire décide de fait parce que personne en interne ne maîtrise l’outil.
- Un vote est organisé sans règles de quorum ni majorité.
- Une réunion conclut oralement sans trace ni responsable d’action.
- Une urgence temporaire devient permanente.
- Une validation est demandée à quelqu’un qui n’a ni les informations ni le mandat.
- Une responsabilité juridique est attribuée par habitude à une personne non qualifiée.
- Les rôles écrits ne correspondent pas aux permissions réelles.

---

## 25. Liste de contrôle avant validation

- [ ] Le porteur du projet est identifié.
- [ ] Les rôles réellement utiles sont attribués.
- [ ] Les rôles non applicables sont explicitement écartés.
- [ ] Les décisions ordinaires, importantes et critiques sont distinguées.
- [ ] Les pouvoirs de signature, achat, paiement, publication et suppression sont précisés.
- [ ] Les seuils ou limites sont définis lorsque nécessaire.
- [ ] Les délégations sont traçables.
- [ ] Les suppléants ou procédures d’escalade existent.
- [ ] Les conflits d’intérêts sont couverts.
- [ ] Les urgences ont une procédure.
- [ ] Les contestations ont un canal et une autorité de réexamen.
- [ ] Les permissions techniques correspondent aux rôles.
- [ ] Les comptes, contrats, clés et actifs critiques sont transmissibles.
- [ ] Les documents spécialisés sont reliés sans duplication contradictoire.
- [ ] Aucun exemple ou nom propre d’un autre projet ne subsiste.

---

## 26. Critères d’acceptation

Le document peut passer en V1 lorsque :

- les rôles réels sont nommés ;
- les pouvoirs et limites sont compréhensibles ;
- les activités critiques ont un décideur, un exécutant et un contrôle adaptés ;
- les délégations et remplacements sont possibles ;
- les décisions importantes disposent d’un format de trace ;
- les engagements financiers, juridiques et publics sont attribués ;
- les conflits d’intérêts et urgences sont couverts ;
- les droits de contestation sont adaptés au projet ;
- la continuité ne dépend pas d’un secret détenu par une seule personne ;
- les pratiques réelles correspondent au document.

---

## 27. Références

- `01_CONSTITUTION_0.md`
- `04_ARCHITECTURE_0.md`
- `06_REGISTRE_0.md`
- `12_SECURITY_0.md`
- `16_QUALITY_GATE_0.md`
- `19_ARCHITECTURE_DECISIONS_0.md`
- `20_CHARTE_IA_0.md`
- `22_DECISION_TREE.md`
- `25_PARKING_0.md`
- `33_RGPD_ET_MENTIONS_LEGALES_0.md`
- `36_MODERATION_0.md`
- `37_CONTENUS_SENSIBLES_0.md`
- `38_DROITS_DES_PERSONNES_0.md`
- `39_PLAN_DE_CESSATION_0.md`

<!-- Gouvernance : qui décide, qui agit, qui contrôle et comment le projet reste responsable et transmissible. -->
