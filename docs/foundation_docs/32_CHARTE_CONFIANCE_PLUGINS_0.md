# 32_CHARTE_CONFIANCE_PLUGINS

> Statut : modèle universel à adapter · Source d’autorité : **confiance, transparence et maîtrise des composants tiers**

## Objectif

Établir les conditions minimales de confiance applicables à tout composant ajouté au projet : plugin, extension, module, connecteur, script, thème, bibliothèque, service externe, automatisation, équipement ou intégration.

Cette charte vise à garantir que les responsables et les utilisateurs savent :

- qui fournit le composant ;
- ce qu’il fait réellement ;
- à quelles données et ressources il accède ;
- quelles informations quittent éventuellement le périmètre du projet ;
- quels risques, coûts et dépendances il introduit ;
- comment le désactiver, le remplacer ou le retirer.

La confiance ne repose pas sur une promesse vague. Elle repose sur des informations compréhensibles, des preuves proportionnées au risque, des permissions limitées et une responsabilité clairement attribuée.

---

## 1. Périmètre

La présente charte s’applique notamment :

- aux plugins et extensions logicielles ;
- aux modules optionnels ;
- aux bibliothèques et dépendances ;
- aux scripts internes ou fournis par un tiers ;
- aux API, webhooks et connecteurs ;
- aux services cloud ou hébergés ;
- aux outils d’intelligence artificielle ;
- aux thèmes, modèles et composants visuels ;
- aux équipements ou périphériques connectés ;
- aux prestataires ayant un accès technique ou opérationnel ;
- aux automatisations capables d’agir sur des données, comptes, fichiers ou systèmes.

Le terme **composant tiers** désigne ci-dessous tout élément qui n’est pas entièrement maîtrisé par l’équipe responsable du projet.

---

## 2. Principes fondamentaux

### 2.1 Transparence

Le fonctionnement utile, les accès, les destinations des données, les dépendances et les limites doivent être déclarés avant l’utilisation.

### 2.2 Consentement et autorisation

Aucun composant ne doit obtenir un accès sensible sans autorisation explicite de la personne ou du rôle compétent.

### 2.3 Moindre privilège

Le composant reçoit uniquement les permissions nécessaires à sa fonction, pour la durée nécessaire.

### 2.4 Proportionnalité

Le niveau de contrôle, de preuve et de validation augmente avec le niveau de risque.

### 2.5 Réversibilité

L’ajout d’un composant doit prévoir son arrêt, son retrait, la récupération des données et une solution de remplacement lorsque cela est nécessaire.

### 2.6 Responsabilité humaine

Un composant ne devient jamais responsable à la place du projet. Une personne ou un rôle humain reste responsable de son adoption, de son usage et de son suivi.

### 2.7 Absence de confiance implicite

La notoriété d’un fournisseur, la gratuité, l’ouverture du code ou la présence dans une boutique officielle ne suffisent pas à établir la confiance.

---

## 3. Déclaration obligatoire

Avant adoption, chaque composant doit disposer d’une fiche de confiance contenant au minimum les informations suivantes.

### 3.1 Identité

- nom du composant ;
- fonction principale ;
- éditeur, auteur ou fournisseur ;
- version utilisée ;
- source d’obtention ;
- licence et conditions d’utilisation ;
- contact ou canal de support ;
- date de dernière vérification.

### 3.2 Accès et permissions

- fichiers ou dossiers accessibles ;
- bases de données accessibles ;
- comptes, identités ou annuaires accessibles ;
- accès réseau ;
- accès au système, au matériel ou aux périphériques ;
- capacité de lire, créer, modifier, supprimer ou publier ;
- capacité d’agir automatiquement ;
- droits administrateur ou privilèges élevés éventuels.

### 3.3 Données traitées

- catégories de données utilisées ;
- données personnelles éventuelles ;
- données sensibles ou confidentielles éventuelles ;
- métadonnées collectées ;
- données générées ;
- données conservées ;
- durée et lieu de conservation ;
- destinations et sous-traitants éventuels.

### 3.4 Fonctionnement externe

- fonctionne entièrement localement : oui / non / partiellement ;
- utilise Internet : oui / non ;
- communique avec un réseau local : oui / non ;
- transmet des données à un service externe : oui / non ;
- utilise une IA locale ou distante : oui / non ;
- dépend d’un compte, d’une licence ou d’un abonnement : oui / non ;
- continue-t-il de fonctionner hors ligne : oui / non / partiellement.

### 3.5 Exploitation et continuité

- procédure d’installation ;
- procédure de mise à jour ;
- procédure de désactivation ;
- procédure de désinstallation ;
- méthode d’export ou de récupération des données ;
- solution de repli ;
- conséquences d’une panne, d’un retrait ou d’une hausse de prix.

---

## 4. Classification du niveau de confiance

Le projet peut adapter les niveaux suivants.

| Niveau | Description | Exigence minimale |
|---|---|---|
| **T0 — Inconnu** | Origine, comportement ou responsabilités insuffisamment documentés | ne pas utiliser en production |
| **T1 — Faible risque** | Fonction limitée, données non sensibles, permissions réduites | fiche de confiance et test de base |
| **T2 — Maîtrisé** | Accès significatif mais connu et contrôlé | validation formelle, tests et responsable nommé |
| **T3 — Sensible** | Données personnelles, accès en écriture, réseau externe ou automatisation importante | analyse de risque, preuves renforcées et plan de retrait |
| **T4 — Critique** | Sécurité, paiement, identité, santé, droits des personnes, décision importante ou infrastructure essentielle | validation spécialisée, contrôle continu et procédure d’urgence |

Un composant non classé reste au niveau **T0**.

---

## 5. Facteurs de risque

Le niveau doit tenir compte notamment :

- de la sensibilité des données ;
- de l’étendue des permissions ;
- de la capacité à modifier ou supprimer ;
- de la possibilité de publier ou communiquer à l’extérieur ;
- du degré d’autonomie ;
- de la dépendance à un fournisseur ;
- de l’opacité du fonctionnement ;
- de la fréquence des mises à jour ;
- de la qualité du support ;
- de la réversibilité ;
- des conséquences d’une panne ou d’un abus ;
- de l’existence d’alternatives ;
- de la juridiction et des engagements contractuels ;
- du nombre de personnes concernées.

---

## 6. Avertissement et information des utilisateurs

Un avertissement clair doit être présenté avant la première utilisation lorsqu’un composant :

- transmet des données hors du périmètre maîtrisé ;
- accède à des données personnelles ou sensibles ;
- effectue une action irréversible ;
- agit automatiquement au nom de l’utilisateur ;
- utilise une IA distante ;
- crée un coût, un engagement ou une dépendance ;
- nécessite des permissions élevées.

L’avertissement doit indiquer :

1. ce que le composant va faire ;
2. les données ou ressources concernées ;
3. la destination éventuelle des données ;
4. les risques principaux ;
5. l’existence d’une alternative ou d’un refus possible ;
6. la manière de revenir en arrière.

Une formulation générique du type « accepter les conditions » ne suffit pas lorsqu’un risque concret existe.

---

## 7. Permissions

### 7.1 Règle générale

Toute permission doit être :

- nécessaire ;
- explicitement décrite ;
- limitée au périmètre utile ;
- révocable ;
- réévaluée après une évolution majeure.

### 7.2 Permissions interdites par défaut

Sauf justification et validation spécifiques, un composant ne doit pas :

- accéder à l’ensemble d’un système lorsque seul un dossier est nécessaire ;
- lire des secrets sans nécessité ;
- réutiliser des données pour une autre finalité ;
- publier ou envoyer au nom d’une personne sans confirmation ;
- conserver indéfiniment des données ;
- installer silencieusement d’autres composants ;
- modifier ses propres permissions ;
- contourner une mesure de sécurité ou de contrôle.

---

## 8. Données et confidentialité

Avant l’utilisation d’un composant tiers, le projet doit déterminer :

- quelles données sont réellement nécessaires ;
- si une version anonymisée, pseudonymisée ou réduite suffit ;
- où les données sont traitées et conservées ;
- qui peut y accéder ;
- si elles servent à entraîner un modèle ou à améliorer un service ;
- comment demander leur suppression ou leur restitution ;
- quelles obligations légales ou contractuelles s’appliquent.

Aucun secret, mot de passe, clé, donnée de santé, information financière, donnée de mineur ou contenu confidentiel ne doit être transmis sans base claire, protection appropriée et autorisation compétente.

---

## 9. Composants utilisant l’intelligence artificielle

Tout composant utilisant une IA doit respecter `20_CHARTE_IA_0.md`.

La fiche de confiance doit préciser en plus :

- le fournisseur et le modèle lorsque connus ;
- le caractère local ou distant ;
- les données envoyées ;
- leur éventuelle conservation ;
- leur utilisation éventuelle pour l’entraînement ;
- la possibilité d’erreur, d’invention ou de biais ;
- le niveau de contrôle humain ;
- les actions que l’IA est autorisée à déclencher.

Une IA ne doit pas obtenir davantage de permissions qu’un autre composant pour une fonction équivalente.

---

## 10. Provenance et chaîne d’approvisionnement

Le projet doit pouvoir identifier autant que possible :

- la source officielle ;
- l’auteur ou l’éditeur ;
- la version exacte ;
- les dépendances principales ;
- l’intégrité du fichier ou paquet ;
- les signatures, empreintes ou mécanismes de vérification disponibles ;
- les vulnérabilités connues ;
- les changements importants entre versions.

Les téléchargements provenant de sources non vérifiées, les versions modifiées sans historique et les composants abandonnés doivent être considérés comme plus risqués.

---

## 11. Installation et mise à jour

Avant installation :

- effectuer une sauvegarde lorsque nécessaire ;
- vérifier la compatibilité ;
- lire les permissions demandées ;
- tester dans un environnement isolé si le risque le justifie ;
- documenter la version et la source ;
- prévoir le retour arrière.

Avant mise à jour :

- examiner les changements ;
- rechercher les ruptures de compatibilité ;
- vérifier si les permissions ou destinations ont changé ;
- sauvegarder les éléments nécessaires ;
- tester avant généralisation ;
- mettre à jour la fiche de confiance.

Les mises à jour automatiques doivent être encadrées selon la criticité du composant.

---

## 12. Tests et vérifications

Les vérifications sont proportionnées au risque et peuvent inclure :

- test fonctionnel ;
- comparaison entre comportement annoncé et observé ;
- contrôle des communications réseau ;
- test des permissions ;
- vérification des journaux ;
- test de retrait et de restauration ;
- analyse de dépendances ;
- revue du code lorsque possible ;
- test de charge ou de panne ;
- contrôle de sécurité spécialisé.

Une déclaration du fournisseur est une information utile, mais elle ne remplace pas toujours une vérification indépendante.

---

## 13. Responsabilités

| Rôle | Responsabilité minimale |
|---|---|
| **Proposant** | explique le besoin et les bénéfices attendus |
| **Évaluateur** | examine les risques, permissions et alternatives |
| **Décideur** | autorise, refuse ou limite l’usage |
| **Administrateur** | installe, configure, met à jour et retire |
| **Responsable des données** | valide les traitements et protections nécessaires |
| **Utilisateur** | respecte le périmètre autorisé et signale les anomalies |
| **Fournisseur** | décrit honnêtement le fonctionnement et corrige les défauts relevant de lui |

Une même personne peut tenir plusieurs rôles dans un petit projet, mais les responsabilités doivent rester explicites.

---

## 14. Surveillance et réévaluation

Un composant doit être réévalué lorsqu’un événement significatif survient :

- changement de propriétaire ou de fournisseur ;
- nouvelle version majeure ;
- modification des conditions d’utilisation ;
- changement de prix ;
- ajout de permissions ;
- changement de destination des données ;
- incident de sécurité ;
- vulnérabilité importante ;
- fin de support ;
- évolution du projet ou des obligations ;
- apparition d’une meilleure alternative.

La fréquence de revue doit être adaptée au niveau de confiance et de criticité.

---

## 15. Incident ou comportement inattendu

En cas de doute sérieux :

1. suspendre ou isoler le composant lorsque cela est possible ;
2. préserver les preuves et journaux utiles ;
3. limiter les accès et révoquer les secrets concernés ;
4. évaluer les données et personnes touchées ;
5. activer les procédures d’incident ;
6. informer les responsables compétents ;
7. corriger, remplacer ou retirer ;
8. documenter les causes et les décisions.

Un composant ne doit pas rester actif uniquement parce que son retrait est difficile.

---

## 16. Retrait et réversibilité

La procédure de retrait doit préciser :

- qui peut décider l’arrêt ;
- comment désactiver le composant ;
- comment récupérer les données ;
- comment supprimer les accès, clés et comptes ;
- comment vérifier qu’aucun traitement ne continue ;
- comment restaurer la situation précédente ;
- quelles traces doivent être conservées ;
- quelle solution prend le relais.

Pour un composant T3 ou T4, le plan de retrait doit être préparé avant l’adoption.

---

## 17. Dérogations

Une dérogation doit rester exceptionnelle et documenter :

- la règle non respectée ;
- la raison ;
- le risque accepté ;
- les mesures compensatoires ;
- le responsable ;
- la durée ;
- la date de réexamen.

Une urgence ne transforme pas une dérogation temporaire en autorisation permanente.

---

## 18. Registre des composants tiers

| ID | Composant | Type | Fournisseur | Version | Niveau | Responsable | Dernière revue | Statut |
|---|---|---|---|---|---|---|---|---|
| EXT-001 | À compléter | Plugin / service / module | À compléter | À compléter | T0–T4 | À compléter | AAAA-MM-JJ | proposé / actif / suspendu / retiré |

Le registre peut être tenu dans ce fichier ou dans un document spécialisé, à condition que sa source d’autorité soit clairement indiquée.

---

## 19. Modèle de fiche de confiance

```markdown
# FICHE_CONFIANCE_<IDENTIFIANT>

## Identification
- Nom :
- Type :
- Fournisseur / auteur :
- Version :
- Source :
- Licence / contrat :
- Responsable interne :

## Besoin
- Problème résolu :
- Bénéfice attendu :
- Alternatives examinées :

## Accès et permissions
- Fichiers :
- Données :
- Réseau :
- Comptes :
- Actions possibles :
- Privilèges élevés :

## Flux de données
- Données entrantes :
- Données sortantes :
- Destinations :
- Sous-traitants :
- Conservation :

## Évaluation
- Niveau proposé : T0 / T1 / T2 / T3 / T4
- Risques principaux :
- Mesures de maîtrise :
- Tests réalisés :
- Preuves :

## Continuité
- Sauvegarde :
- Export :
- Désactivation :
- Retrait :
- Alternative :

## Décision
- Statut : proposé / accepté / accepté sous conditions / refusé / suspendu / retiré
- Décideur :
- Date :
- Conditions :
- Prochaine revue :
```

---

## 20. Check-list avant adoption

- [ ] Le besoin est réel et documenté.
- [ ] Une alternative plus simple ou mieux maîtrisée a été examinée.
- [ ] L’identité, la version, la source et la licence sont connues.
- [ ] Les permissions sont comprises et proportionnées.
- [ ] Les flux et destinations des données sont connus.
- [ ] Les données personnelles ou sensibles sont identifiées.
- [ ] Le niveau de confiance est attribué.
- [ ] Les risques et dépendances sont documentés.
- [ ] Les tests requis ont été réalisés.
- [ ] Le responsable et le décideur sont nommés.
- [ ] La procédure de mise à jour est connue.
- [ ] La procédure de retrait et de récupération des données est possible.
- [ ] Les utilisateurs seront informés lorsque nécessaire.
- [ ] La prochaine date de revue est fixée.

---

## 21. Check-list de revue périodique

- [ ] Le composant est toujours utile.
- [ ] La version utilisée est connue et supportée.
- [ ] Le fournisseur et les conditions n’ont pas changé de manière importante.
- [ ] Les permissions restent nécessaires.
- [ ] Les flux de données restent conformes à la déclaration.
- [ ] Aucun incident ou vulnérabilité critique n’est ignoré.
- [ ] Les coûts et dépendances restent acceptables.
- [ ] Les sauvegardes, exports et procédures de retrait fonctionnent.
- [ ] Le niveau de confiance reste adapté.
- [ ] La fiche et le registre sont à jour.

---

## 22. Critères d’acceptation

La charte est correctement appliquée lorsque :

- aucun composant tiers actif n’est d’origine ou de fonction inconnue ;
- chaque composant significatif possède un responsable ;
- les permissions et flux de données sont documentés ;
- les composants sensibles ont fait l’objet d’une validation proportionnée ;
- les utilisateurs reçoivent une information claire lorsque leurs données ou actions sont concernées ;
- les composants peuvent être suspendus ou retirés selon une procédure connue ;
- le registre est révisé et tenu à jour.

---

## 23. Articulation avec les autres documents

- `07_EXTENSIONS_ET_PLUGINS_0.md` décrit l’organisation et le cycle de vie des extensions.
- `12_SECURITY_0.md` porte les règles générales de sécurité.
- `13_LICENSE_POLICY_0.md` encadre les licences et droits d’utilisation.
- `14_DEPENDANCES_0.md` recense et maîtrise les dépendances.
- `16_QUALITY_GATE_0.md` fixe les validations avant passage d’une étape.
- `19_ARCHITECTURE_DECISIONS_0.md` conserve les décisions structurantes.
- `20_CHARTE_IA_0.md` s’applique aux composants utilisant une IA.
- `21_ANTI_PATTERNS.md` recense les mauvaises pratiques à éviter.
- `22_DECISION_TREE.md` aide à savoir quand décider, escalader ou arrêter.
- `25_PARKING_0.md` accueille les composants envisagés mais non retenus à ce stade.
- `27_CHANGELOG_SPEC_0.md` consigne les changements réellement appliqués.
- `28_LOG_SPEC_0.md` encadre les journaux techniques et opérationnels.
- `31_CLI_SPEC_0.md` précise les avertissements et confirmations dans une interface en ligne de commande.

---

## 24. Principe final

> Un composant tiers n’est pas digne de confiance parce qu’il est pratique. Il devient utilisable lorsque son origine, ses accès, ses effets, ses limites et sa sortie sont suffisamment compris et maîtrisés.
