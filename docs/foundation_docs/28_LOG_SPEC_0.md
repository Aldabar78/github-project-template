# 28_LOG_SPEC

> Statut : modèle universel à adapter · Source d’autorité : **règles de journalisation et de traçabilité opérationnelle du projet**

## Objectif

Définir comment un projet consigne les événements utiles à son fonctionnement, à
son contrôle et à son amélioration, sans transformer chaque action en surveillance
permanente ni confondre les journaux techniques avec les documents de décision.

Un journal permet notamment de répondre à des questions simples :

- que s’est-il passé ?
- quand cela s’est-il passé ?
- quel composant, service, processus ou acteur était concerné ?
- quel résultat a été obtenu ?
- une erreur, une alerte ou une action corrective a-t-elle eu lieu ?
- quelles preuves doivent être conservées ?

Ce document s’applique à tout projet comportant des opérations répétées, des
traitements automatisés, des échanges entre systèmes, des incidents, des accès ou
des actions devant pouvoir être reconstituées.

Il peut être utilisé pour :

- un logiciel ou un service numérique ;
- un traitement de données ;
- un site internet ;
- un appareil ou une installation ;
- une activité commerciale ou associative ;
- un processus documentaire ;
- un événement ;
- une opération manuelle nécessitant une traçabilité ;
- un projet utilisant une intelligence artificielle ;
- une relation avec un fournisseur ou une administration.

Le niveau de journalisation doit rester proportionné à la nature, aux risques et
aux obligations du projet.

---

## 1. Principe général

Un journal est une **trace d’événements**.

Il n’est pas automatiquement :

- une décision ;
- une interprétation ;
- une preuve absolue ;
- une source d’autorité métier ;
- un historique complet du projet ;
- un outil de surveillance des personnes ;
- une sauvegarde ;
- un changelog ;
- un registre des risques ;
- un registre des traitements de données personnelles.

Le journal doit rapporter ce qui s’est produit de manière suffisamment précise,
sans ajouter des conclusions non vérifiées.

Formulation recommandée :

> Le journal décrit des événements observés. Les décisions, validations et
> interprétations restent consignées dans leurs documents d’autorité respectifs.

---

## 2. Quand un journal est-il nécessaire ?

Un journal est utile lorsqu’au moins une des situations suivantes existe :

- une action automatique peut échouer ;
- plusieurs étapes doivent pouvoir être reconstituées ;
- un résultat dépend d’une entrée externe ;
- une opération affecte des données, des droits ou des personnes ;
- une erreur doit pouvoir être diagnostiquée ;
- une obligation légale ou contractuelle impose une trace ;
- une action sensible doit être contrôlable ;
- plusieurs acteurs interviennent successivement ;
- une tâche planifiée doit pouvoir être vérifiée ;
- un service doit être surveillé pour sa disponibilité ;
- un incident doit pouvoir être analysé ;
- une décision automatisée doit pouvoir être expliquée ;
- une preuve d’envoi, de réception ou d’exécution est nécessaire.

Un journal peut être inutile lorsque :

- l’action est ponctuelle et sans conséquence ;
- aucune reconstitution n’est nécessaire ;
- la trace créerait plus de risques qu’elle n’en réduit ;
- les informations sont déjà consignées de façon fiable ailleurs ;
- le coût de conservation serait disproportionné ;
- le journal collecterait des données personnelles sans justification.

---

## 3. Différence entre les principaux historiques

| Document ou artefact | Question principale | Contenu attendu |
|---|---|---|
| Journal opérationnel | Que s’est-il passé pendant une opération ? | événements, états, erreurs, résultats |
| Changelog | Qu’est-ce qui a changé dans le projet ou le produit ? | évolutions livrées, corrections, ruptures |
| ADR / décisions | Pourquoi ce choix structurant a-t-il été pris ? | contexte, options, décision, conséquences |
| Roadmap | Où veut-on aller ? | étapes, résultats visés, dépendances |
| Registre des tâches | Que faut-il faire ? | actions, responsables, échéances |
| Registre des risques | Qu’est-ce qui pourrait mal se passer ? | risques, mesures, suivi |
| Registre des incidents | Quel incident a eu lieu et comment a-t-il été traité ? | impact, chronologie, correction |
| Audit | Les règles ont-elles été respectées ? | contrôles, preuves, écarts, conclusions |
| Sauvegarde | Peut-on restaurer les données ou le système ? | copie récupérable des éléments concernés |

Une même information peut être référencée dans plusieurs documents, mais elle ne
doit pas être dupliquée inutilement.

---

## 4. Types de journaux possibles

### 4.1 Journal d’exécution

Trace les étapes d’une opération ou d’un traitement.

Exemples :

- démarrage et fin d’un import ;
- génération d’un document ;
- synchronisation ;
- envoi d’un lot de messages ;
- sauvegarde ;
- restauration ;
- calcul ;
- export ;
- traitement planifié.

### 4.2 Journal d’erreurs

Consigne les erreurs détectées, leur contexte et leur traitement.

Il doit permettre de distinguer :

- une erreur bloquante ;
- une erreur partielle ;
- un avertissement ;
- un événement attendu mais inhabituel ;
- une anomalie à investiguer.

### 4.3 Journal d’accès

Trace les accès à un service, une donnée ou une ressource lorsque cela est justifié.

Ce type de journal est particulièrement sensible, car il peut contenir :

- des identifiants ;
- des adresses réseau ;
- des heures de connexion ;
- des ressources consultées ;
- des informations permettant de suivre une personne.

Sa collecte doit être limitée, justifiée et protégée.

### 4.4 Journal d’audit

Trace les actions importantes effectuées sur des éléments sensibles.

Exemples :

- modification d’un droit ;
- suppression d’une donnée ;
- changement d’un paramètre critique ;
- validation d’une publication ;
- accès à une information confidentielle ;
- déclenchement d’une action irréversible.

### 4.5 Journal métier

Trace les événements importants pour l’activité.

Exemples :

- commande reçue ;
- paiement confirmé ;
- dossier accepté ;
- livraison réalisée ;
- inscription enregistrée ;
- demande clôturée ;
- document signé.

Le journal métier ne remplace pas la donnée métier principale.

### 4.6 Journal de sécurité

Trace les événements pouvant indiquer une menace ou une anomalie de sécurité.

Exemples :

- tentatives répétées d’accès ;
- modification inattendue ;
- détection d’un fichier dangereux ;
- élévation de privilèges ;
- fuite potentielle ;
- blocage d’une action interdite.

### 4.7 Journal d’intégration

Trace les échanges entre deux systèmes, partenaires ou services.

Il peut consigner :

- l’émetteur ;
- le destinataire ;
- le type d’échange ;
- l’identifiant de corrélation ;
- le statut ;
- la date ;
- le nombre d’éléments ;
- l’erreur éventuelle.

### 4.8 Journal d’usage d’une IA

Lorsque l’usage présente un enjeu réel, le journal peut consigner :

- l’outil ou le modèle utilisé ;
- la finalité ;
- la catégorie de données transmise ;
- la personne responsable ;
- le résultat produit ;
- la validation humaine ;
- les corrections apportées ;
- l’incident éventuel.

Il ne faut pas conserver automatiquement toutes les conversations ou tous les
prompts lorsque cela n’est pas nécessaire.

### 4.9 Journal manuel

Un journal peut être tenu sous forme de tableau, registre, carnet ou formulaire.

Le format manuel reste valable si :

- il est compréhensible ;
- il est tenu régulièrement ;
- les responsabilités sont définies ;
- les corrections sont traçables ;
- la conservation est organisée.

---

## 5. Niveaux de journalisation

Le projet peut adopter plusieurs niveaux.

| Niveau | Usage | Exemple |
|---|---|---|
| Trace | détail très fin, temporaire | diagnostic local |
| Débogage | informations techniques détaillées | développement et tests |
| Information | fonctionnement normal notable | début et fin d’une opération |
| Avis | événement utile sans anomalie | configuration modifiée |
| Avertissement | problème non bloquant ou risque | délai dépassé, donnée manquante |
| Erreur | opération échouée ou résultat incomplet | import impossible |
| Critique | impact majeur ou continuité menacée | corruption, indisponibilité générale |
| Sécurité | événement nécessitant une analyse spécifique | tentative d’accès interdite |

Les noms exacts peuvent varier, mais leur sens doit être documenté.

### 5.1 Règle de proportion

Le niveau choisi doit refléter l’impact réel.

À éviter :

- qualifier toute erreur de « critique » ;
- masquer une erreur grave comme simple information ;
- produire des millions de traces inutiles ;
- désactiver tous les journaux en production ;
- conserver indéfiniment des détails de débogage.

---

## 6. Événement minimal

Chaque événement devrait contenir, lorsque pertinent :

| Champ | Description |
|---|---|
| date et heure | moment de l’événement |
| niveau | importance ou gravité |
| type d’événement | catégorie stable |
| source | composant, service, processus ou acteur |
| opération | action en cours |
| résultat | succès, échec, partiel, ignoré, annulé |
| identifiant de corrélation | lien entre plusieurs événements |
| contexte | informations strictement utiles |
| code | identifiant stable d’erreur ou d’état |
| message | description lisible |
| version | version du composant ou de la procédure |

Tous les champs ne sont pas obligatoires dans tous les projets.

---

## 7. Identifiants de corrélation

Un identifiant de corrélation permet de relier plusieurs événements appartenant à
la même opération.

Exemples :

- identifiant d’exécution ;
- identifiant de requête ;
- identifiant de dossier ;
- identifiant de transaction ;
- identifiant d’import ;
- identifiant d’incident.

Il doit être :

- suffisamment unique ;
- non ambigu ;
- non porteur de données personnelles inutiles ;
- utilisable dans les différents systèmes concernés.

Il ne doit pas être confondu avec l’identité d’une personne.

---

## 8. Format des journaux

Le format dépend des besoins.

### 8.1 Texte lisible

Convient aux petits projets et au diagnostic humain.

Exemple :

```text
2026-08-05T14:25:12+02:00 INFO export_start export_id=EXP-2026-0042
2026-08-05T14:25:13+02:00 WARNING item_skipped code=MISSING_FIELD item=17
2026-08-05T14:25:15+02:00 INFO export_end status=partial exported=49 skipped=1
```

### 8.2 JSON Lines

Convient aux journaux structurés et exploitables automatiquement.

Un objet JSON par ligne :

```json
{"ts":"2026-08-05T14:25:12+02:00","level":"info","event":"export_start","run_id":"EXP-2026-0042"}
{"ts":"2026-08-05T14:25:13+02:00","level":"warning","event":"item_skipped","run_id":"EXP-2026-0042","code":"MISSING_FIELD","item_id":"17"}
{"ts":"2026-08-05T14:25:15+02:00","level":"info","event":"export_end","run_id":"EXP-2026-0042","status":"partial","summary":{"exported":49,"skipped":1}}
```

Règles recommandées :

- un événement par ligne ;
- encodage UTF-8 ;
- clés stables ;
- valeurs clairement typées ;
- aucune virgule entre les lignes ;
- validation ligne par ligne possible ;
- champs sensibles filtrés avant écriture.

### 8.3 CSV ou tableau

Convient lorsque les colonnes sont fixes et peu nombreuses.

Limites :

- gestion difficile des structures imbriquées ;
- évolution du schéma moins souple ;
- risque d’ambiguïté sur les séparateurs et encodages.

### 8.4 Base de données

Convient aux volumes élevés, recherches fréquentes ou obligations d’audit.

Prévoir :

- schéma documenté ;
- droits d’accès ;
- index ;
- durée de conservation ;
- archivage ;
- suppression ;
- export ;
- contrôle d’intégrité.

### 8.5 Service centralisé

Convient à plusieurs applications ou infrastructures.

Prévoir :

- disponibilité du service ;
- comportement en cas de panne ;
- chiffrement ;
- séparation des environnements ;
- coût ;
- dépendance au fournisseur ;
- export et réversibilité.

---

## 9. Dates, heures et fuseaux horaires

Chaque projet doit définir une règle claire.

Recommandations :

- utiliser une date et une heure non ambiguës ;
- conserver le fuseau ou utiliser UTC ;
- afficher le fuseau dans les interfaces humaines ;
- éviter les dates locales sans indication ;
- synchroniser les horloges des systèmes concernés ;
- documenter les cas où l’heure exacte n’est pas fiable.

Format recommandé : ISO 8601.

Exemples :

```text
2026-08-05T14:25:12Z
2026-08-05T16:25:12+02:00
```

Les journaux provenant de plusieurs sources ne peuvent être comparés correctement
que si leurs horloges sont suffisamment cohérentes.

---

## 10. Codes d’événements et d’erreurs

Les événements importants devraient disposer d’un code stable.

Exemples génériques :

```text
OPERATION_STARTED
OPERATION_COMPLETED
OPERATION_PARTIAL
OPERATION_FAILED
INPUT_INVALID
ACCESS_DENIED
RESOURCE_UNAVAILABLE
DEPENDENCY_TIMEOUT
DATA_SKIPPED
DATA_MODIFIED
DATA_DELETED
VALIDATION_REQUIRED
SECURITY_ALERT
```

Un code doit :

- avoir un sens stable ;
- être documenté ;
- ne pas dépendre du texte affiché ;
- pouvoir être recherché ;
- être associé à une gravité cohérente ;
- indiquer, lorsque possible, l’action attendue.

Le message humain peut évoluer sans changer le code.

---

## 11. Données personnelles et confidentialité

Un journal peut devenir une source importante de données sensibles.

Avant de consigner une information, vérifier :

- est-elle réellement nécessaire ?
- existe-t-il une base légitime pour la conserver ?
- peut-elle être remplacée par un identifiant pseudonymisé ?
- doit-elle être masquée ?
- qui peut la consulter ?
- combien de temps doit-elle être conservée ?
- une personne peut-elle exercer ses droits ?
- le journal est-il transféré à un prestataire externe ?

### 11.1 Informations à ne jamais journaliser sans nécessité exceptionnelle

- mots de passe ;
- secrets ;
- clés privées ;
- jetons d’accès complets ;
- numéros de carte bancaire ;
- documents d’identité complets ;
- données médicales détaillées ;
- contenu intégral de communications privées ;
- données biométriques ;
- réponses à des questions secrètes ;
- fichiers confidentiels entiers ;
- prompts contenant des données sensibles non filtrées.

### 11.2 Masquage

Exemples :

```text
Adresse e-mail : g***@exemple.be
Téléphone : ******1234
Jeton : abcd…wxyz
Compte : ****6789
```

Le masquage doit être appliqué avant l’écriture dans le journal lorsque possible.

---

## 12. Journalisation des actions humaines

La journalisation des actions humaines doit rester transparente et proportionnée.

Le projet doit préciser :

- quelles actions sont consignées ;
- pourquoi elles le sont ;
- qui peut consulter les traces ;
- combien de temps elles sont conservées ;
- si elles peuvent servir à une évaluation individuelle ;
- comment contester une trace inexacte ;
- comment éviter une surveillance excessive.

Une organisation ne devrait pas utiliser un journal technique à des fins
disciplinaires non annoncées.

---

## 13. Exactitude et limites

Un journal peut être incomplet ou trompeur.

Exemples :

- l’événement n’a pas été écrit à cause d’une panne ;
- l’heure est incorrecte ;
- deux événements sont arrivés dans un ordre différent ;
- un message indique un succès alors qu’une étape ultérieure a échoué ;
- le même événement a été écrit plusieurs fois ;
- une action externe n’a pas confirmé son résultat ;
- un journal a été modifié ou supprimé.

Le projet doit éviter les formulations absolues lorsque la preuve est limitée.

Préférer :

> La demande a été transmise au service externe.

Plutôt que :

> La demande a été définitivement traitée.

si seule la transmission est prouvée.

---

## 14. Immutabilité et corrections

Un journal d’audit devrait être append-only lorsque cela est nécessaire.

Cela signifie :

- ne pas remplacer silencieusement une entrée ;
- ajouter une correction ou une annulation ;
- conserver la relation avec l’entrée initiale ;
- contrôler les droits de suppression ;
- protéger l’intégrité.

Toutefois, l’immutabilité ne doit pas empêcher :

- l’exercice d’un droit légal ;
- la suppression après expiration ;
- la correction d’une donnée manifestement erronée ;
- la purge d’un secret enregistré par erreur ;
- la réponse à un incident de sécurité.

Dans ces cas, la procédure doit être documentée.

---

## 15. Conservation

La durée de conservation doit être définie par catégorie.

| Catégorie | Durée prévue | Justification | Sort final |
|---|---|---|---|
| débogage | à compléter | diagnostic temporaire | suppression |
| opérations normales | à compléter | suivi et support | suppression ou agrégation |
| erreurs | à compléter | analyse et amélioration | archivage limité |
| sécurité | à compléter | détection et enquête | archivage protégé |
| audit | à compléter | obligation ou contrôle | conservation réglementée |
| métier | à compléter | preuve ou suivi d’activité | selon règles métier |

Principes :

- ne pas tout conserver indéfiniment ;
- conserver assez longtemps pour l’usage prévu ;
- automatiser la purge lorsque possible ;
- vérifier que les sauvegardes suivent la même politique ;
- documenter les obligations de conservation légale ;
- suspendre une purge seulement lorsqu’une justification existe.

---

## 16. Rotation, archivage et volume

Les journaux peuvent devenir volumineux.

Prévoir :

- une taille maximale ;
- une rotation par date ou volume ;
- une compression ;
- un archivage ;
- une purge ;
- une alerte en cas de saturation ;
- une séparation entre journaux actifs et archives ;
- une capacité suffisante en cas d’incident.

Un disque rempli par les journaux ne doit pas rendre le service principal
indisponible.

---

## 17. Disponibilité du journal

Le projet doit décider ce qui se passe lorsque le journal ne peut pas être écrit.

Options possibles :

- continuer l’opération et signaler l’absence de trace ;
- mettre les événements en mémoire temporaire ;
- utiliser un journal de secours ;
- ralentir ou limiter l’opération ;
- bloquer une action sensible ;
- arrêter complètement le traitement.

La règle dépend du niveau de risque.

Exemple :

- une page publique peut continuer malgré la perte d’un journal de performance ;
- une suppression sensible peut être refusée si aucune trace d’audit ne peut être
  conservée.

---

## 18. Environnements

Séparer autant que possible les journaux de :

- développement ;
- test ;
- démonstration ;
- préproduction ;
- production ;
- formation.

Les environnements non réels ne doivent pas utiliser inutilement des données
personnelles réelles.

Les traces de débogage détaillées doivent généralement être désactivées ou limitées
en production.

---

## 19. Déterminisme et reproductibilité

Certains journaux contiennent naturellement des éléments variables :

- dates ;
- identifiants d’exécution ;
- durées ;
- ordre d’événements concurrents ;
- informations d’environnement.

Pour les tests reproductibles, le projet peut :

- remplacer les dates par des valeurs fixes ;
- injecter un identifiant connu ;
- exclure certains champs des comparaisons ;
- normaliser les chemins ;
- trier les événements lorsque l’ordre n’a pas de sens ;
- utiliser un journal de test séparé.

Le journal opérationnel réel ne doit pas être falsifié pour satisfaire un test.

---

## 20. Performance

La journalisation ne doit pas dégrader excessivement le service.

Points à évaluer :

- volume d’événements ;
- taille moyenne d’une entrée ;
- coût d’écriture ;
- latence ;
- transfert réseau ;
- indexation ;
- coût du fournisseur ;
- recherche ;
- rétention ;
- chiffrement.

Mesures possibles :

- limiter les événements répétitifs ;
- agréger certaines métriques ;
- échantillonner les traces détaillées ;
- écrire de manière asynchrone ;
- conserver les erreurs plus longtemps que les traces normales ;
- désactiver les champs inutiles.

L’échantillonnage ne doit pas supprimer les traces indispensables à l’audit ou à la
sécurité.

---

## 21. Alertes

Un journal n’est utile en temps réel que si les événements importants peuvent être
repérés.

Une alerte doit préciser :

- le déclencheur ;
- le niveau ;
- le destinataire ;
- le canal ;
- le délai attendu ;
- la procédure ;
- la règle d’escalade ;
- la règle de clôture.

À éviter :

- trop d’alertes ;
- des alertes sans responsable ;
- des alertes impossibles à comprendre ;
- la répétition permanente du même incident ;
- l’absence d’alerte sur un événement réellement critique.

---

## 22. Consultation et recherche

Les personnes autorisées doivent pouvoir :

- filtrer par date ;
- rechercher un code ;
- suivre une opération ;
- retrouver un identifiant ;
- distinguer les niveaux ;
- exporter les éléments utiles ;
- comprendre les champs ;
- connaître le fuseau horaire ;
- repérer les données masquées ;
- relier un événement à un incident ou une décision.

L’accès aux journaux doit être journalisé lui-même lorsqu’ils contiennent des
informations sensibles.

---

## 23. Responsabilités

| Responsabilité | Personne ou rôle |
|---|---|
| définir les événements | à compléter |
| valider les données consignées | à compléter |
| gérer les droits d’accès | à compléter |
| surveiller les alertes | à compléter |
| analyser les erreurs | à compléter |
| gérer la conservation | à compléter |
| répondre aux demandes légales | à compléter |
| contrôler les fournisseurs | à compléter |
| vérifier la purge | à compléter |
| maintenir la documentation | à compléter |

Une responsabilité ne doit pas rester attribuée uniquement à « l’équipe » lorsque
une action concrète doit être effectuée.

---

## 24. Gouvernance du schéma

Lorsque le journal est structuré, son schéma doit être géré comme une interface.

Prévoir :

- les champs obligatoires ;
- les champs facultatifs ;
- les types ;
- les valeurs possibles ;
- les codes ;
- les règles de compatibilité ;
- les champs obsolètes ;
- les migrations ;
- la documentation ;
- la version du schéma.

Une modification cassante peut affecter :

- les tableaux de bord ;
- les alertes ;
- les scripts ;
- les audits ;
- les exports ;
- les intégrations ;
- les procédures de support.

---

## 25. Schéma générique proposé

Exemple adaptable :

```json
{
  "ts": "2026-08-05T16:25:12+02:00",
  "level": "info",
  "event": "operation_completed",
  "event_version": 1,
  "source": "nom_du_composant",
  "environment": "production",
  "operation_id": "OP-2026-0042",
  "actor_type": "system",
  "status": "success",
  "code": "OPERATION_COMPLETED",
  "message": "Opération terminée.",
  "summary": {
    "processed": 50,
    "successful": 49,
    "failed": 1
  },
  "context": {},
  "schema_version": "1.0"
}
```

Tous ces champs ne sont pas obligatoires.

### 25.1 Champs déconseillés

Éviter les champs génériques impossibles à interpréter :

```text
data
value
misc
other
info2
x
```

Préférer des noms explicites et documentés.

---

## 26. Statuts d’opération

Ensemble générique adaptable :

- `started` ;
- `in_progress` ;
- `success` ;
- `partial` ;
- `failed` ;
- `cancelled` ;
- `skipped` ;
- `blocked` ;
- `timed_out` ;
- `rolled_back` ;
- `unknown`.

Le statut `success` ne doit être utilisé que lorsque les critères de réussite sont
réellement atteints.

---

## 27. Événements obligatoires d’une opération importante

Pour une opération à plusieurs étapes, prévoir au minimum :

1. démarrage ;
2. validation des entrées ;
3. étapes significatives ;
4. avertissements et erreurs ;
5. résultat final ;
6. résumé ;
7. éventuelle annulation ou restauration.

Une opération démarrée sans événement final doit pouvoir être détectée comme
interrompue ou inconnue.

---

## 28. Gestion des erreurs

Une entrée d’erreur devrait préciser :

- le code ;
- le niveau ;
- l’étape ;
- le résultat de l’opération ;
- la cause connue ou supposée ;
- l’élément concerné ;
- la possibilité de réessayer ;
- l’action automatique effectuée ;
- l’action humaine attendue ;
- la référence à l’incident si nécessaire.

Ne pas exposer dans un message public :

- une trace interne complète ;
- des chemins sensibles ;
- des secrets ;
- une requête contenant des données personnelles ;
- des détails facilitant une attaque.

Le journal interne peut contenir davantage de contexte, dans les limites définies.

---

## 29. Retries et doublons

Les opérations réessayées peuvent produire des doublons.

Le journal doit permettre de distinguer :

- la tentative initiale ;
- les nouvelles tentatives ;
- le résultat final ;
- les actions déjà réalisées ;
- les actions annulées ;
- les effets impossibles à annuler.

Champs possibles :

```text
attempt_number
previous_attempt_id
retry_reason
idempotency_key
```

---

## 30. Relations avec les incidents

Un événement inhabituel ne devient pas automatiquement un incident.

Lorsqu’un incident est déclaré :

- attribuer un identifiant ;
- relier les événements concernés ;
- préserver les traces nécessaires ;
- éviter les modifications non documentées ;
- contrôler les accès ;
- appliquer la procédure d’incident ;
- enregistrer la résolution dans le document approprié.

Le journal fournit la chronologie brute. Le rapport d’incident fournit l’analyse.

---

## 31. Relations avec les décisions automatisées

Lorsqu’un système produit une recommandation ou une décision ayant un effet sur une
personne, le journal doit être adapté au risque.

Il peut être nécessaire de conserver :

- la règle ou la version du modèle ;
- les catégories de données utilisées ;
- le résultat ;
- le niveau de confiance ;
- l’intervention humaine ;
- la possibilité de contestation ;
- la décision finale ;
- les corrections.

Il ne faut pas consigner davantage de données que nécessaire à l’explication et au
contrôle.

---

## 32. Fournisseurs externes

Lorsqu’un fournisseur collecte ou héberge les journaux, vérifier :

- la localisation des données ;
- les sous-traitants ;
- la durée de conservation ;
- les droits d’accès du fournisseur ;
- le chiffrement ;
- l’export ;
- la suppression ;
- la réversibilité ;
- les coûts ;
- les limites de volume ;
- la disponibilité ;
- les obligations contractuelles ;
- la notification des incidents.

Les journaux indispensables ne doivent pas être enfermés dans un format impossible
à récupérer.

---

## 33. Tests

Les tests doivent couvrir, selon le projet :

- création d’un événement valide ;
- rejet ou traitement d’un événement invalide ;
- encodage ;
- dates et fuseaux ;
- masquage des secrets ;
- niveaux ;
- codes ;
- corrélation ;
- rotation ;
- purge ;
- droits d’accès ;
- panne du système de journalisation ;
- volume élevé ;
- reprise après interruption ;
- compatibilité du schéma ;
- export et restauration ;
- absence de données personnelles interdites.

Les tests ne doivent pas envoyer de vraies alertes à des destinataires réels sans
contrôle.

---

## 34. Critères d’acceptation

La journalisation peut être considérée comme acceptable lorsque :

- sa finalité est claire ;
- les événements importants sont définis ;
- les niveaux sont cohérents ;
- le format est documenté ;
- les données sensibles sont limitées et protégées ;
- les accès sont contrôlés ;
- la conservation est définie ;
- la purge est testée ;
- les erreurs sont exploitables ;
- les responsabilités sont attribuées ;
- les journaux peuvent être consultés ;
- la perte du journal est gérée ;
- les alertes importantes arrivent au bon destinataire ;
- les fournisseurs sont maîtrisés ;
- la journalisation ne compromet pas le fonctionnement principal.

---

## 35. Modèle — fiche de journal

```markdown
# FICHE_JOURNAL_[NOM]

## Identité

- Nom :
- Responsable :
- Finalité :
- Système ou processus concerné :
- Environnement :
- Caractère obligatoire ou facultatif :

## Événements consignés

| Événement | Niveau | Déclencheur | Résultat attendu |
|---|---|---|---|
| | | | |

## Format

- Support :
- Schéma :
- Encodage :
- Fuseau horaire :
- Identifiant de corrélation :

## Données

- Données personnelles :
- Données sensibles :
- Données masquées :
- Données interdites :

## Accès

- Producteurs :
- Lecteurs :
- Administrateurs :
- Accès externes :

## Conservation

- Durée active :
- Archivage :
- Purge :
- Sauvegardes :

## Alertes

- Déclencheurs :
- Destinataires :
- Délais :
- Escalade :

## Continuité

- Comportement en cas de panne :
- Journal de secours :
- Procédure de reprise :

## Validation

- Tests réalisés :
- Risques résiduels :
- Validé par :
- Date :
```

---

## 36. Modèle — catalogue des événements

| Code | Événement | Niveau par défaut | Description | Champs spécifiques | Action attendue |
|---|---|---:|---|---|---|
| | | | | | |

Règles :

- un code ne change pas silencieusement de sens ;
- les champs spécifiques sont documentés ;
- les événements obsolètes sont marqués ;
- une nouvelle version est créée en cas de rupture ;
- les textes affichés peuvent être traduits sans changer les codes.

---

## 37. Modèle — politique de conservation

| Journal | Finalité | Données | Durée active | Archive | Purge | Responsable |
|---|---|---|---|---|---|---|
| | | | | | | |

---

## 38. Modèle — contrôle d’un événement sensible

```markdown
## Événement sensible

- Date et heure :
- Code :
- Opération :
- Identifiant de corrélation :
- Source :
- Résultat :
- Données concernées :
- Personnes concernées :
- Accès autorisés :
- Incident associé :
- Action immédiate :
- Validation humaine :
- Sort final :
```

---

## 39. Check-list de conception

- [ ] La finalité du journal est définie.
- [ ] Le journal ne duplique pas inutilement un autre registre.
- [ ] Les événements importants sont identifiés.
- [ ] Les niveaux ont un sens clair.
- [ ] Les codes sont stables.
- [ ] Les dates et fuseaux sont non ambigus.
- [ ] Les données sensibles sont exclues ou masquées.
- [ ] Les droits d’accès sont définis.
- [ ] La durée de conservation est justifiée.
- [ ] La purge est prévue.
- [ ] Le comportement en cas de panne est défini.
- [ ] Les coûts et volumes sont évalués.
- [ ] Les fournisseurs sont contrôlés.
- [ ] Les responsabilités sont attribuées.
- [ ] Les tests sont planifiés.

---

## 40. Check-list avant mise en production

- [ ] Le schéma réel correspond à la documentation.
- [ ] Les secrets ne sont pas journalisés.
- [ ] Les données de test ne contaminent pas la production.
- [ ] Les niveaux de débogage sont adaptés.
- [ ] La rotation fonctionne.
- [ ] La purge fonctionne.
- [ ] Les alertes ont été testées.
- [ ] Les destinataires sont corrects.
- [ ] Les droits de lecture sont limités.
- [ ] Le système supporte le volume prévu.
- [ ] Une panne du journal ne produit pas d’effet incontrôlé.
- [ ] Les procédures d’incident référencent les journaux utiles.
- [ ] Les exports nécessaires sont possibles.
- [ ] Les exigences juridiques ont été vérifiées.

---

## 41. Check-list de revue périodique

- [ ] Les événements consignés sont toujours utiles.
- [ ] Aucun nouveau secret ou donnée sensible n’apparaît.
- [ ] Les volumes restent maîtrisés.
- [ ] Les durées de conservation restent justifiées.
- [ ] Les purges sont effectives.
- [ ] Les alertes ne produisent pas trop de bruit.
- [ ] Les codes obsolètes sont documentés.
- [ ] Les utilisateurs autorisés sont à jour.
- [ ] Les fournisseurs respectent les engagements.
- [ ] Les incidents récents ont révélé les traces nécessaires.
- [ ] Les journaux inutiles peuvent être réduits ou supprimés.

---

## 42. Anti-patterns

### 42.1 Tout journaliser

Consigner toutes les actions et toutes les données sans finalité claire.

Conséquences : coûts, risques juridiques, exposition de secrets, recherche difficile.

### 42.2 Ne rien journaliser

Rendre impossible le diagnostic, l’audit ou la compréhension d’un incident.

### 42.3 Journaliser les secrets

Écrire des mots de passe, jetons ou données confidentielles dans des traces largement
accessibles.

### 42.4 Utiliser les messages comme interface

Faire dépendre un programme d’un texte humain variable plutôt que d’un code stable.

### 42.5 Effacer silencieusement

Modifier une trace d’audit sans laisser de correction explicite.

### 42.6 Conserver indéfiniment

Accumuler des années de journaux sans justification ni procédure de purge.

### 42.7 Alerter sur tout

Créer tellement d’alertes que les événements importants ne sont plus remarqués.

### 42.8 Confondre transmission et réussite

Considérer une demande comme exécutée dès qu’elle a été envoyée à un service externe.

### 42.9 Surveiller les personnes par défaut

Transformer un besoin technique en suivi détaillé des comportements individuels.

### 42.10 Dépendre d’un fournisseur sans export

Ne pas pouvoir récupérer les traces nécessaires lors d’un changement de service.

---

## 43. Adaptation selon la taille du projet

### Petit projet

Minimum possible :

- un fichier de journal lisible ;
- quelques codes d’erreurs ;
- une durée de conservation ;
- une personne responsable ;
- une procédure simple en cas d’échec.

### Projet intermédiaire

Ajouter :

- journaux structurés ;
- corrélation ;
- rotation ;
- alertes ;
- contrôle d’accès ;
- catalogue d’événements ;
- tests de purge et de reprise.

### Projet critique ou réglementé

Ajouter selon les besoins :

- journal d’audit protégé ;
- intégrité vérifiable ;
- séparation des responsabilités ;
- conservation réglementée ;
- accès tracés ;
- redondance ;
- export probant ;
- procédures d’enquête ;
- contrôle indépendant.

---

## 44. Relations avec les autres documents Fondation

- `04_ARCHITECTURE_0.md` : composants qui produisent ou consomment les journaux.
- `05_MODELES_DE_DONNEES_0.md` : structure des événements et règles sur les données.
- `06_REGISTRE_0.md` : registres documentaires et sources d’autorité.
- `11_SYNCHRONISATION_0.md` : traces des échanges et opérations de synchronisation.
- `12_SECURITY_0.md` : événements de sécurité et protection des journaux.
- `15_TESTS_0.md` : tests de production, de format, de purge et de panne.
- `16_QUALITY_GATE_0.md` : conditions de validation avant livraison.
- `18_INTERFACES_0.md` : contrats entre producteurs, collecteurs et lecteurs.
- `19_ARCHITECTURE_DECISIONS_0.md` : décisions relatives au niveau et au support de journalisation.
- `20_CHARTE_IA_0.md` : traçabilité des usages d’intelligence artificielle.
- `21_ANTI_PATTERNS.md` : mauvaises pratiques générales.
- `22_DECISION_TREE.md` : choix d’escalade en cas d’événement sensible.
- `23_CHECKLISTS_0.md` : contrôles opérationnels.
- `27_CHANGELOG_SPEC_0.md` : changements livrés, distincts des événements d’exécution.
- documents sur les incidents, données, gouvernance et droits des personnes : règles complémentaires selon le projet.

---

## 45. Décisions à compléter pour chaque projet

- [ ] Quels journaux sont nécessaires ?
- [ ] Quels événements sont obligatoires ?
- [ ] Quels niveaux sont utilisés ?
- [ ] Quel format est retenu ?
- [ ] Quels codes sont officiels ?
- [ ] Quelles données sont interdites ?
- [ ] Quelles données doivent être masquées ?
- [ ] Qui peut écrire ?
- [ ] Qui peut lire ?
- [ ] Qui reçoit les alertes ?
- [ ] Combien de temps les journaux sont-ils conservés ?
- [ ] Comment sont-ils purgés ?
- [ ] Que se passe-t-il si le journal est indisponible ?
- [ ] Quels fournisseurs interviennent ?
- [ ] Quels tests prouvent le fonctionnement ?
- [ ] Quels journaux doivent être exportables ou probants ?

---

## Conclusion

Un bon journal ne cherche pas à tout retenir. Il conserve les événements réellement
utiles, avec assez de contexte pour comprendre et agir, tout en protégeant les
personnes, les secrets et le fonctionnement du projet.

La règle directrice est :

> Journaliser ce qui doit pouvoir être compris, vérifié ou corrigé — et rien de plus
> que ce qui est nécessaire.
