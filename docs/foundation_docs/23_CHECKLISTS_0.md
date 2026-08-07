# 23_CHECKLISTS

> Statut : modèle universel à adapter · Source d’autorité : **listes de contrôle transversales du projet**

## Objectif

Centraliser les principales listes de contrôle utilisées dans le projet afin de :

- réduire les oublis ;
- rendre les validations reproductibles ;
- clarifier ce qui doit être vérifié, par qui et à quel moment ;
- éviter la duplication de check-lists contradictoires ;
- conserver une trace des contrôles réellement effectués.

Ce document ne remplace ni le jugement humain, ni les validations spécialisées, ni les obligations légales. Une case cochée signifie qu’un point a été vérifié avec un niveau de preuve adapté ; elle ne doit jamais être cochée automatiquement ou par habitude.

## Champ d’application

Ces check-lists peuvent être utilisées pour un projet :

- documentaire ;
- logiciel ou numérique ;
- commercial ;
- associatif ou institutionnel ;
- culturel ou événementiel ;
- scientifique ou pédagogique ;
- matériel, immobilier ou logistique ;
- individuel ou collectif.

Les rubriques non applicables peuvent être marquées `N/A`, avec une justification lorsque leur absence pourrait prêter à confusion.

## Règles d’utilisation

### Une check-list est un contrôle, pas une preuve

Pour les points importants, conserver la preuve correspondante : lien, document, capture, résultat de test, validation écrite, facture, décision ou référence réglementaire.

### Ne pas recopier inutilement

Les documents spécialisés peuvent renvoyer vers cette collection. Une check-list locale ne doit être créée que lorsqu’elle répond à un contexte précis qui ne peut pas être couvert ici.

### États recommandés

- `[ ]` non vérifié ;
- `[x]` vérifié et conforme ;
- `[!]` anomalie ou réserve ;
- `[~]` en cours ;
- `N/A` non applicable, avec justification si nécessaire.

### En cas de doute

Un doute important ne doit pas être transformé en case cochée. Il doit être :

1. documenté ;
2. attribué à une personne compétente ;
3. traité avant l’échéance pertinente ;
4. escaladé si le risque dépasse l’autorité disponible.

Voir `22_DECISION_TREE.md`.

---

# 1. Check-list de cadrage initial

```text
[ ] Le problème ou le besoin est décrit avec des mots simples.
[ ] Les bénéficiaires, utilisateurs ou personnes concernées sont identifiés.
[ ] Le résultat attendu est défini.
[ ] Les résultats explicitement exclus sont indiqués.
[ ] Le périmètre initial est compréhensible.
[ ] Les contraintes majeures sont connues : délai, budget, droit, sécurité, ressources.
[ ] Les hypothèses importantes sont distinguées des faits établis.
[ ] Les critères de réussite sont mesurables ou vérifiables.
[ ] Les principaux risques et inconnues sont enregistrés.
[ ] Une personne ou instance porte la responsabilité du projet.
[ ] Les personnes habilitées à décider sont identifiées.
[ ] Les moyens disponibles sont compatibles avec l’ambition annoncée.
[ ] Les dépendances externes essentielles sont identifiées.
[ ] La décision de démarrer est formalisée.
```

Documents liés : `01_CONSTITUTION_0.md`, `03_RESULTAT_ATTENDU_0.md`, `04_ARCHITECTURE_0.md`, `06_REGISTRE_0.md`.

# 2. Check-list avant de prendre une décision structurante

```text
[ ] La question à décider est formulée clairement.
[ ] La décision est réellement nécessaire maintenant.
[ ] Les faits, hypothèses, contraintes et préférences sont séparés.
[ ] Les personnes concernées ont été entendues lorsque nécessaire.
[ ] Les options réalistes ont été examinées.
[ ] L’option de ne rien faire a été considérée.
[ ] Les conséquences positives et négatives sont décrites.
[ ] Les effets humains, financiers, juridiques, techniques et environnementaux sont examinés.
[ ] Les risques irréversibles sont identifiés.
[ ] L’autorité de décision est légitime et suffisante.
[ ] Les conflits d’intérêts éventuels sont déclarés.
[ ] La décision respecte la constitution et les engagements du projet.
[ ] Les conditions de réexamen ou de remplacement sont définies.
[ ] La décision est enregistrée dans le bon document.
[ ] Les personnes chargées de l’appliquer sont informées.
```

Documents liés : `19_ARCHITECTURE_DECISIONS_0.md`, `22_DECISION_TREE.md`, `35_GOUVERNANCE_0.md`.

# 3. Check-list avant de commencer une tâche

```text
[ ] L’objectif de la tâche est compris.
[ ] Le livrable ou résultat attendu est identifié.
[ ] La priorité et l’échéance sont connues.
[ ] Les dépendances nécessaires sont disponibles.
[ ] Les accès et autorisations utiles sont accordés.
[ ] Les données ou documents d’entrée sont les bonnes versions.
[ ] Les critères de fin sont définis.
[ ] Les risques particuliers sont connus.
[ ] La personne responsable est identifiée.
[ ] Les personnes à consulter ou informer sont connues.
[ ] La tâche ne contredit pas une décision existante.
[ ] La tâche n’est pas déjà réalisée ailleurs.
```

# 4. Check-list avant de modifier un document d’autorité

```text
[ ] Le document modifié est bien la source d’autorité concernée.
[ ] La version la plus récente est utilisée.
[ ] Le besoin de modification est expliqué.
[ ] Les faits ne sont pas confondus avec des propositions.
[ ] Les décisions déjà validées ne sont pas modifiées silencieusement.
[ ] Les références croisées ont été repérées.
[ ] Les termes définis restent cohérents avec le glossaire.
[ ] Les liens, titres et chemins concernés sont mis à jour.
[ ] La lisibilité pour un lecteur non spécialiste est vérifiée.
[ ] Les informations personnelles ou confidentielles sont protégées.
[ ] La date, l’auteur ou le responsable de la modification sont traçables.
[ ] Le changement est inscrit dans le changelog si nécessaire.
[ ] Une relecture par la bonne personne est prévue.
```

# 5. Check-list avant de créer un nouveau document

```text
[ ] Le besoin ne peut pas être satisfait par un document existant.
[ ] La responsabilité du nouveau document est unique et claire.
[ ] Son emplacement est cohérent avec l’organisation du projet.
[ ] Son nom est explicite et suit les conventions du projet.
[ ] Sa source d’autorité est indiquée.
[ ] Son public principal est identifié.
[ ] Son statut initial est indiqué.
[ ] Les documents qu’il complète ou remplace sont mentionnés.
[ ] Il ne crée pas un doublon concurrent.
[ ] Son maintien futur est attribué à une personne ou un rôle.
[ ] Il est ajouté à l’inventaire lorsque celui-ci existe.
```

# 6. Check-list avant d’utiliser des données

```text
[ ] La source des données est connue.
[ ] Le droit d’utiliser les données est établi.
[ ] La finalité d’utilisation est claire et légitime.
[ ] Seules les données nécessaires sont utilisées.
[ ] La qualité et la fraîcheur des données sont suffisantes.
[ ] Les données sensibles ou personnelles sont identifiées.
[ ] Les accès sont limités aux personnes autorisées.
[ ] La durée de conservation est définie.
[ ] Les règles de correction, export et suppression sont prévues.
[ ] Les transferts à des tiers sont identifiés et encadrés.
[ ] Les sauvegardes et restaurations sont prévues si nécessaires.
[ ] Les données de test ne révèlent pas de données réelles inutilement.
[ ] Les biais ou limites connus sont documentés.
[ ] Une procédure existe en cas de fuite, perte ou erreur.
```

Documents liés : `05_MODELES_DE_DONNEES_0.md`, `12_SECURITY_0.md`, `37_CONTENUS_SENSIBLES_0.md`, `38_DROITS_DES_PERSONNES_0.md`.

# 7. Check-list avant d’utiliser une IA

```text
[ ] L’usage prévu de l’IA est clairement défini.
[ ] Une IA est réellement utile pour ce besoin.
[ ] Le niveau de risque de l’usage a été évalué.
[ ] La responsabilité humaine finale est attribuée.
[ ] Les données transmises peuvent légalement et raisonnablement l’être.
[ ] Aucune information secrète ou personnelle inutile n’est envoyée.
[ ] Le fournisseur, ses conditions et ses limites sont connus.
[ ] Les résultats seront vérifiés par une personne compétente.
[ ] Les faits, citations, calculs et références seront contrôlés.
[ ] Les biais et risques de discrimination ont été considérés.
[ ] Les droits d’auteur, licences et droits à l’image sont respectés.
[ ] Une intervention humaine est possible avant toute action importante.
[ ] L’usage est traçable lorsque sa portée le justifie.
[ ] Une solution de repli existe si l’outil devient indisponible.
[ ] L’usage respecte `20_CHARTE_IA_0.md`.
```

# 8. Check-list avant d’ajouter un fournisseur, outil ou dépendance

```text
[ ] Le besoin réel est démontré.
[ ] Les solutions déjà disponibles ont été examinées.
[ ] Le coût total est connu : achat, abonnement, intégration, maintenance, sortie.
[ ] Les conditions contractuelles sont accessibles et comprises.
[ ] Les licences sont compatibles avec le projet.
[ ] La sécurité et la réputation du fournisseur sont évaluées.
[ ] Le lieu de stockage et de traitement des données est connu.
[ ] Les sous-traitants critiques sont identifiés si nécessaire.
[ ] Le niveau de service attendu est défini.
[ ] Le risque de dépendance ou d’enfermement est évalué.
[ ] Les formats d’export et possibilités de récupération sont testés.
[ ] Une procédure de remplacement ou de sortie est prévue.
[ ] Le responsable du contrat et du renouvellement est identifié.
[ ] La dépendance est ajoutée au registre approprié.
```

Documents liés : `13_LICENSE_POLICY_0.md`, `14_DEPENDANCES_0.md`, `18_INTERFACES_0.md`, `39_PLAN_DE_CESSATION_0.md`.

# 9. Check-list avant un achat ou un engagement financier

```text
[ ] Le besoin est validé.
[ ] Le budget disponible est confirmé.
[ ] Le coût total, taxes et frais compris, est connu.
[ ] Les alternatives raisonnables ont été comparées.
[ ] Le fournisseur est identifiable et fiable.
[ ] Les conditions de paiement et d’annulation sont comprises.
[ ] Les délais et conditions de livraison sont acceptables.
[ ] Les garanties, assurances et responsabilités sont vérifiées.
[ ] Les obligations de mise en concurrence sont respectées si applicables.
[ ] Le signataire dispose de l’autorité nécessaire.
[ ] Les conflits d’intérêts éventuels sont déclarés.
[ ] La facture, le contrat et les preuves seront conservés.
[ ] Les coûts récurrents et dates de renouvellement sont enregistrés.
```

# 10. Check-list avant de développer ou modifier du code

```text
[ ] Le comportement attendu est défini.
[ ] La modification respecte l’architecture décidée.
[ ] Le code concerné et ses dépendances sont identifiés.
[ ] Une sauvegarde ou un mécanisme de retour arrière existe.
[ ] Les données réelles ne seront pas utilisées inutilement pour tester.
[ ] Les conventions de codage applicables sont connues.
[ ] Les risques de sécurité sont évalués.
[ ] Les cas normal, vide, invalide et limite sont prévus.
[ ] Les erreurs seront visibles et exploitables.
[ ] Les migrations nécessaires sont planifiées.
[ ] Les interfaces modifiées sont recensées.
[ ] Les documents et tests à mettre à jour sont identifiés.
```

Documents liés : `17_CONVENTIONS_DE_CODAGE_0.md`, `18_INTERFACES_0.md`, `19_ARCHITECTURE_DECISIONS_0.md`.

# 11. Check-list avant une modification de base de données

```text
[ ] Le besoin de modification est validé.
[ ] Le schéma actuel et les usages réels sont connus.
[ ] Les données concernées sont identifiées.
[ ] Une sauvegarde vérifiée existe.
[ ] La migration est limitée au périmètre voulu.
[ ] Les opérations destructrices sont explicitement signalées.
[ ] Un retour arrière ou plan de restauration est prévu.
[ ] Les contraintes, index et relations sont vérifiés.
[ ] Les performances ont été considérées.
[ ] Les accès et permissions restent corrects.
[ ] Les données personnelles et durées de conservation sont respectées.
[ ] La migration est testée sur une copie ou un environnement adapté.
[ ] Les contrôles après migration sont définis.
[ ] La modification est documentée.
```

# 12. Check-list avant un test

```text
[ ] L’objectif du test est clair.
[ ] Le comportement attendu est écrit avant le résultat.
[ ] L’environnement de test est identifié.
[ ] Les données de test sont adaptées et autorisées.
[ ] Les préconditions sont réunies.
[ ] Les cas normaux sont couverts.
[ ] Les cas vides, invalides et limites sont couverts.
[ ] Les erreurs et interruptions sont testées lorsque pertinent.
[ ] Les effets secondaires sont contrôlés.
[ ] Le test est reproductible autant que possible.
[ ] Les résultats et preuves seront conservés.
[ ] Les anomalies seront enregistrées et attribuées.
[ ] Les critères de réussite et d’échec sont connus.
```

Document lié : `15_TESTS_0.md`.

# 13. Check-list avant une revue qualité

```text
[ ] Le livrable à examiner est clairement identifié.
[ ] La bonne version est fournie.
[ ] Les critères qualité applicables sont connus.
[ ] Les preuves nécessaires sont accessibles.
[ ] Les réserves déjà connues sont déclarées.
[ ] Les personnes compétentes participent à la revue.
[ ] Les conflits d’intérêts sont gérés.
[ ] Les défauts critiques sont distingués des améliorations facultatives.
[ ] Les décisions sont consignées.
[ ] Les corrections sont attribuées et datées.
[ ] La validation finale est donnée par l’autorité compétente.
```

Document lié : `16_QUALITY_GATE_0.md`.

# 14. Check-list avant publication

```text
[ ] Le contenu est complet pour son objectif.
[ ] Les faits, chiffres, dates et citations sont vérifiés.
[ ] Les sources nécessaires sont mentionnées.
[ ] Les noms, coordonnées et liens sont corrects.
[ ] Le contenu ne révèle aucune information confidentielle inutile.
[ ] Les données personnelles et droits des personnes sont respectés.
[ ] Les droits d’auteur, licences et droits à l’image sont vérifiés.
[ ] Les mentions légales obligatoires sont présentes.
[ ] Le contenu est compréhensible par le public visé.
[ ] L’accessibilité a été contrôlée selon le support.
[ ] Les versions linguistiques sont cohérentes.
[ ] L’affichage est testé sur les supports pertinents.
[ ] Les responsabilités de réponse et de modération sont prévues.
[ ] La date de révision ou de retrait est définie si nécessaire.
[ ] La publication a reçu l’autorisation requise.
```

# 15. Check-list avant envoi d’une communication importante

```text
[ ] Le destinataire est le bon.
[ ] L’objectif du message est clair.
[ ] Le ton est adapté à la relation et au contexte.
[ ] Les faits sont vérifiés.
[ ] Les demandes sont explicites.
[ ] Les échéances sont précises.
[ ] Les pièces jointes annoncées sont présentes.
[ ] Aucune donnée sensible n’est envoyée au mauvais canal.
[ ] Les personnes en copie ont une raison légitime d’y être.
[ ] Le message ne crée pas d’engagement non autorisé.
[ ] Une trace sera conservée si nécessaire.
```

# 16. Check-list avant une réunion ou un atelier

```text
[ ] L’objectif est défini.
[ ] Les décisions attendues sont identifiées.
[ ] Les bonnes personnes sont invitées.
[ ] Les documents utiles sont transmis à temps.
[ ] L’ordre du jour est proportionné au temps disponible.
[ ] Les rôles sont connus : animation, décision, prise de notes.
[ ] Les besoins d’accessibilité ou de participation à distance sont couverts.
[ ] Les conflits ou sujets sensibles sont préparés.
[ ] Les décisions, actions, responsables et échéances seront consignés.
[ ] Un compte rendu sera diffusé aux personnes concernées.
```

# 17. Check-list avant livraison ou mise en service

```text
[ ] Le périmètre livré correspond à ce qui a été validé.
[ ] Les critères d’acceptation sont satisfaits.
[ ] Les tests obligatoires sont réussis.
[ ] Les anomalies restantes sont connues et acceptées.
[ ] Les données et contenus nécessaires sont présents.
[ ] Les accès et permissions sont corrects.
[ ] Les sauvegardes et procédures de restauration sont opérationnelles.
[ ] Les procédures d’exploitation sont disponibles.
[ ] Les personnes chargées du support sont informées.
[ ] Les utilisateurs concernés ont reçu les informations utiles.
[ ] La sécurité, la conformité et l’accessibilité sont validées.
[ ] Le plan de retour arrière est prêt lorsque nécessaire.
[ ] Les responsabilités après livraison sont attribuées.
[ ] La décision de mise en service est enregistrée.
```

# 18. Check-list après mise en service

```text
[ ] Le fonctionnement réel est surveillé.
[ ] Les erreurs ou incidents sont visibles.
[ ] Les indicateurs essentiels sont suivis.
[ ] Les retours des utilisateurs sont recueillis.
[ ] Les effets indésirables sont recherchés.
[ ] Les données produites sont cohérentes.
[ ] Les sauvegardes sont vérifiées.
[ ] Les réserves de livraison sont suivies.
[ ] Les corrections urgentes sont priorisées.
[ ] La documentation reflète la réalité mise en service.
[ ] Un bilan initial est planifié.
```

# 19. Check-list de gestion d’incident

```text
[ ] La sécurité des personnes est prioritaire.
[ ] L’incident est qualifié sans minimisation prématurée.
[ ] Les effets en cours sont contenus lorsque possible.
[ ] Les preuves et journaux utiles sont préservés.
[ ] Les personnes responsables sont alertées.
[ ] Les obligations de notification sont vérifiées.
[ ] Les personnes affectées reçoivent une information adaptée.
[ ] Les décisions urgentes sont consignées.
[ ] Les actions destructrices ou irréversibles sont contrôlées.
[ ] Le service peut être arrêté si sa poursuite aggrave le risque.
[ ] La cause profonde sera analysée après stabilisation.
[ ] Les mesures correctives et préventives seront suivies.
```

# 20. Check-list avant une sauvegarde ou une restauration

```text
[ ] Le périmètre des données est connu.
[ ] La sauvegarde est complète pour l’objectif visé.
[ ] Le support de sauvegarde est protégé.
[ ] Le chiffrement est utilisé lorsque nécessaire.
[ ] Les accès sont limités.
[ ] La date et la version sont identifiables.
[ ] La durée de conservation est conforme aux règles du projet.
[ ] L’intégrité de la sauvegarde est vérifiée.
[ ] Une restauration a été testée ou est testable.
[ ] La restauration ne détruira pas silencieusement des données plus récentes.
[ ] Les personnes concernées sont informées avant une restauration importante.
[ ] Le résultat de la restauration sera contrôlé.
```

# 21. Check-list avant une action irréversible

```text
[ ] L’action est réellement nécessaire.
[ ] Son caractère irréversible est explicitement reconnu.
[ ] L’autorité requise a donné son accord.
[ ] Les conséquences directes et indirectes sont connues.
[ ] Les personnes affectées ont été informées lorsque possible.
[ ] Une sauvegarde, copie ou preuve est conservée si pertinente.
[ ] Les obligations légales et contractuelles sont respectées.
[ ] Une seconde vérification indépendante a été effectuée.
[ ] La cible exacte de l’action est confirmée.
[ ] La date, le responsable et le motif seront consignés.
```

# 22. Check-list de clôture d’une tâche

```text
[ ] Le résultat attendu est atteint.
[ ] Les critères de fin sont satisfaits.
[ ] Les tests ou contrôles nécessaires sont réalisés.
[ ] Les anomalies restantes sont enregistrées.
[ ] Les décisions prises sont documentées.
[ ] Les fichiers et données sont rangés au bon endroit.
[ ] La documentation utile est mise à jour.
[ ] Les personnes concernées sont informées.
[ ] Les suites éventuelles ont un responsable et une échéance.
[ ] Aucun accès temporaire ou secret inutile ne reste actif.
[ ] La tâche peut être comprise et reprise par une autre personne.
```

# 23. Check-list de fin d’étape ou de jalon

```text
[ ] Les livrables prévus sont disponibles.
[ ] Les écarts par rapport au plan sont expliqués.
[ ] Les dépenses et ressources consommées sont connues.
[ ] Les risques ont été réévalués.
[ ] Les décisions nécessaires pour l’étape suivante sont prises.
[ ] Les réserves sont enregistrées et attribuées.
[ ] Les parties prenantes ont reçu une information adaptée.
[ ] Les apprentissages utiles sont documentés.
[ ] Le passage à l’étape suivante est explicitement validé.
```

# 24. Check-list de clôture du projet

```text
[ ] Le résultat final est comparé au résultat attendu.
[ ] Les livrables sont remis et acceptés.
[ ] Les engagements ouverts sont identifiés.
[ ] Les contrats, abonnements et accès sont clôturés ou transférés.
[ ] Les données sont conservées, transférées ou supprimées selon les règles.
[ ] Les documents d’autorité sont à jour.
[ ] Les décisions et changements majeurs sont archivés.
[ ] Les responsabilités d’exploitation ou de maintenance sont transférées.
[ ] Les personnes concernées sont informées de la clôture.
[ ] Les obligations financières, juridiques et administratives sont terminées.
[ ] Les incidents, réserves et dettes restantes sont enregistrés.
[ ] Un bilan des résultats et apprentissages est réalisé.
[ ] Les éléments réutilisables sont identifiés.
[ ] La décision de clôture est formalisée.
```

Document lié : `39_PLAN_DE_CESSATION_0.md`.

# 25. Check-list de contrôle d’un ZIP ou dossier livré

```text
[ ] Le dossier s’ouvre sans erreur.
[ ] L’arborescence attendue est présente.
[ ] Les fichiers annoncés existent.
[ ] Aucun fichier essentiel ne manque.
[ ] Aucun doublon ou ancienne version ambiguë ne subsiste.
[ ] Aucun fichier temporaire, cache ou secret n’est inclus.
[ ] Les noms de fichiers sont cohérents.
[ ] Les liens internes et chemins relatifs fonctionnent.
[ ] Les inventaires correspondent au contenu réel.
[ ] Les licences et attributions nécessaires sont incluses.
[ ] Le contenu sensible est absent ou correctement protégé.
[ ] Le ZIP a été testé après création.
[ ] Une empreinte ou une version est conservée si nécessaire.
```

# 26. Check-list de relecture d’une check-list

Une check-list doit elle-même rester utile et proportionnée.

```text
[ ] Son objectif est clair.
[ ] Elle intervient à un moment précis.
[ ] Chaque point correspond à une vérification concrète.
[ ] Les formulations sont compréhensibles.
[ ] Les doublons ont été supprimés.
[ ] Les points critiques sont visibles.
[ ] Les rubriques non applicables peuvent être justifiées.
[ ] Les preuves attendues sont précisées lorsque nécessaire.
[ ] Le responsable de son maintien est connu.
[ ] Elle reflète encore la réalité du projet.
```

---

# Modèle de fiche de contrôle

```markdown
## Fiche de contrôle — [nom]

- Élément contrôlé :
- Version ou date :
- Check-list utilisée :
- Responsable du contrôle :
- Date du contrôle :
- Résultat : conforme / conforme avec réserves / non conforme / incomplet

### Contrôles

- [ ] Point 1
- [ ] Point 2
- [ ] Point 3

### Réserves ou anomalies

| Référence | Description | Gravité | Responsable | Échéance | Statut |
|---|---|---|---|---|---|
| | | | | | |

### Preuves

- 

### Décision

- [ ] accepté ;
- [ ] accepté avec réserves ;
- [ ] correction requise ;
- [ ] refusé ;
- [ ] décision escaladée.

Décidé par :  
Date :  
Commentaire :
```

# Registre des check-lists spécifiques

Lorsque le projet crée des check-lists spécialisées, les référencer ici.

| Identifiant | Intitulé | Domaine | Emplacement | Responsable | Dernière révision |
|---|---|---|---|---|---|
| | | | | | |

# Entretien du document

Ce document doit être révisé lorsque :

- une étape importante du projet n’est pas couverte ;
- un incident révèle un contrôle manquant ;
- plusieurs documents contiennent des check-lists contradictoires ;
- une obligation nouvelle apparaît ;
- des cases sont régulièrement cochées sans vérification réelle ;
- la taille du document nuit à son usage.

Une nouvelle check-list n’est utile que si elle aide réellement à décider, vérifier ou transmettre. Elle ne doit pas servir à produire une illusion de conformité.

## Références internes

- `01_CONSTITUTION_0.md` — principes supérieurs ;
- `06_REGISTRE_0.md` — traçabilité documentaire ;
- `12_SECURITY_0.md` — sécurité ;
- `13_LICENSE_POLICY_0.md` — licences ;
- `14_DEPENDANCES_0.md` — dépendances ;
- `15_TESTS_0.md` — stratégie de tests ;
- `16_QUALITY_GATE_0.md` — portes qualité ;
- `17_CONVENTIONS_DE_CODAGE_0.md` — conventions techniques ;
- `18_INTERFACES_0.md` — interfaces ;
- `19_ARCHITECTURE_DECISIONS_0.md` — décisions structurantes ;
- `20_CHARTE_IA_0.md` — usages de l’IA ;
- `21_ANTI_PATTERNS.md` — mauvaises pratiques ;
- `22_DECISION_TREE.md` — orientation des décisions ;
- `35_GOUVERNANCE_0.md` — responsabilités ;
- `39_PLAN_DE_CESSATION_0.md` — arrêt ou transfert.

<!-- Collection universelle de check-lists. Adapter au contexte sans cocher mécaniquement. -->
