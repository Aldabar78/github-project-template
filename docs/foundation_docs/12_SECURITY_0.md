# 12_SECURITE

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** principes, exigences et règles de sécurité du projet

## Objectif

Définir les règles permettant de protéger :

* les utilisateurs ;
* les données ;
* les fichiers ;
* les comptes ;
* les appareils ;
* les services ;
* l’infrastructure ;
* la continuité du projet.

La sécurité doit empêcher ou limiter :

* les accès non autorisés ;
* les modifications non prévues ;
* les pertes de données ;
* les fuites d’informations ;
* les exécutions malveillantes ;
* les erreurs silencieuses ;
* les usages abusifs ;
* les dépendances dangereuses ;
* les interruptions évitables.

## Applicabilité

Ce document s’applique à tout projet qui manipule au moins l’un des éléments suivants :

* des données ;
* des fichiers ;
* des utilisateurs ;
* des comptes ;
* un site internet ;
* une application ;
* une base de données ;
* un réseau ;
* un service externe ;
* du matériel ;
* des documents confidentiels ;
* des données personnelles ;
* des exports ;
* des imports ;
* du code ;
* une intelligence artificielle.

Même un projet documentaire doit prévoir des règles minimales concernant :

* les accès ;
* les sauvegardes ;
* les publications ;
* les secrets ;
* les données sensibles ;
* les suppressions.

## Périmètre

Ce document définit :

* les principes généraux de sécurité ;
* les responsabilités ;
* les niveaux de risque ;
* les contrôles d’accès ;
* la validation des entrées ;
* la protection des données ;
* la gestion des secrets ;
* la sécurité des fichiers et des imports ;
* la sécurité des services externes ;
* la journalisation ;
* les sauvegardes ;
* la gestion des incidents ;
* les invariants de sécurité.

Il ne remplace pas :

* une analyse de risques détaillée ;
* une politique RGPD ;
* une procédure de continuité ;
* une politique d’authentification complète ;
* une documentation d’exploitation ;
* un audit de sécurité professionnel ;
* les obligations légales applicables.

## Principe général

> **Ne jamais faire confiance implicitement à une entrée, un utilisateur, un fichier, un service ou une dépendance.**

Toute donnée ou action provenant de l’extérieur d’un composant doit être :

* identifiée ;
* validée ;
* limitée ;
* autorisée ;
* traitée selon son niveau de risque ;
* rejetée proprement lorsqu’elle est invalide.

Une erreur de sécurité ne doit jamais être :

* ignorée ;
* masquée ;
* transformée en fausse réussite ;
* exposée avec des informations sensibles inutiles.

## Objectifs de sécurité

La sécurité du projet repose notamment sur les objectifs suivants.

### Confidentialité

Seules les personnes et les composants autorisés peuvent accéder aux informations.

### Intégrité

Les données et les fichiers ne peuvent pas être modifiés sans autorisation ou sans trace lorsque celle-ci est nécessaire.

### Disponibilité

Le projet reste utilisable ou peut être restauré dans un délai proportionné à son importance.

### Traçabilité

Les actions importantes peuvent être comprises et attribuées lorsque le contexte le nécessite.

### Authenticité

L’identité d’un utilisateur, d’un service ou d’une donnée importante peut être vérifiée.

### Réversibilité

Une erreur, une modification ou une attaque ne doit pas rendre toute restauration impossible.

## Analyse des risques

Le projet doit identifier ses principaux risques.

| Risque   | Élément concerné               | Probabilité               | Impact                 | Mesure prévue |
| -------- | ------------------------------ | ------------------------- | ---------------------- | ------------- |
| [Risque] | [Donnée, service, utilisateur] | Faible / moyenne / élevée | Faible / moyen / élevé | [Mesure]      |
| [Risque] | [Élément]                      | [Niveau]                  | [Niveau]               | [Mesure]      |

### Questions à traiter

* Quelles données doivent être protégées ?
* Qui pourrait vouloir y accéder ?
* Quelles erreurs humaines sont possibles ?
* Que se passe-t-il si un compte est compromis ?
* Que se passe-t-il si un service externe disparaît ?
* Que se passe-t-il si une sauvegarde échoue ?
* Quel est le pire scénario réaliste ?
* Quelles mesures sont proportionnées au risque ?

## Responsabilités

La sécurité doit avoir des responsabilités identifiables.

| Rôle                  | Responsabilité                                      |
| --------------------- | --------------------------------------------------- |
| Responsable du projet | valide les règles de sécurité                       |
| Développeur           | applique les contrôles techniques                   |
| Administrateur        | gère les accès, secrets, sauvegardes et incidents   |
| Utilisateur           | protège ses accès et signale les anomalies          |
| Prestataire externe   | respecte les obligations définies contractuellement |

Un rôle peut être assumé par la même personne dans un petit projet.

Cela ne supprime pas la nécessité de distinguer les responsabilités.

## Classification des informations

Les informations peuvent être classées selon leur sensibilité.

| Niveau       | Description                              | Exemple                     |
| ------------ | ---------------------------------------- | --------------------------- |
| Public       | peut être diffusé librement              | documentation publique      |
| Interne      | réservé aux personnes du projet          | procédures internes         |
| Confidentiel | accès limité et justifié                 | contrats, données clients   |
| Sensible     | conséquences importantes en cas de fuite | données personnelles, santé |
| Secret       | accès exceptionnel et fortement limité   | mots de passe, clés privées |

Chaque niveau doit définir :

* qui peut consulter ;
* où la donnée peut être stockée ;
* comment elle peut être transmise ;
* si elle doit être chiffrée ;
* combien de temps elle peut être conservée ;
* comment elle doit être supprimée.

## Contrôle des accès

Tout accès doit suivre le principe du moindre privilège.

Une personne ou un composant ne doit recevoir que les droits nécessaires à sa fonction.

### Types de droits

* lecture ;
* création ;
* modification ;
* suppression ;
* export ;
* administration ;
* publication ;
* accès aux données sensibles ;
* gestion des utilisateurs ;
* gestion des secrets.

### Règles

* Les droits doivent être liés à un rôle identifiable.
* Les comptes partagés doivent être évités.
* Les droits inutiles doivent être retirés.
* Le départ d’une personne doit entraîner la révocation de ses accès.
* Les comptes inactifs doivent être désactivés.
* Les actions sensibles peuvent nécessiter une validation supplémentaire.
* Les comptes d’administration ne doivent pas être utilisés pour les tâches ordinaires.

## Authentification

Lorsqu’une authentification est nécessaire, le projet doit préciser :

* les méthodes autorisées ;
* la politique de mot de passe ;
* l’authentification multifacteur ;
* la durée des sessions ;
* la récupération de compte ;
* le verrouillage ;
* la révocation ;
* les appareils de confiance éventuels.

### Règles minimales

* Ne jamais conserver un mot de passe en clair.
* Ne jamais envoyer un mot de passe dans un journal.
* Ne jamais réutiliser un mot de passe technique partagé.
* Utiliser une méthode de hachage adaptée lorsqu’un mot de passe doit être stocké.
* Prévoir une procédure de réinitialisation sécurisée.
* Protéger particulièrement les comptes administrateurs.

## Autorisation

L’authentification répond à la question :

> Qui est cette personne ou ce service ?

L’autorisation répond à la question :

> Que peut-il faire ?

Une personne authentifiée ne doit pas automatiquement avoir accès à toutes les données.

Chaque action sensible doit vérifier l’autorisation au moment de l’exécution.

## Validation des entrées

Toute entrée doit être considérée comme potentiellement incorrecte ou malveillante.

Cela concerne notamment :

* formulaires ;
* fichiers ;
* URL ;
* paramètres ;
* API ;
* JSON ;
* XML ;
* CSV ;
* images ;
* archives ;
* courriels ;
* contenus copiés ;
* données de services externes ;
* réponses d’IA ;
* périphériques.

### Vérifications possibles

* type ;
* longueur ;
* taille ;
* format ;
* encodage ;
* valeurs autorisées ;
* structure ;
* signature ;
* extension ;
* origine ;
* permissions ;
* cohérence métier ;
* présence de contenu actif ;
* destination.

Une validation côté interface ne remplace jamais une validation côté traitement ou serveur.

## Gestion des chemins et fichiers

Lorsqu’un projet manipule des chemins ou des fichiers :

* le chemin doit être normalisé ;
* la destination autorisée doit être vérifiée ;
* les chemins relatifs dangereux doivent être refusés ;
* les liens symboliques doivent être traités selon une règle explicite ;
* aucune écriture ne doit sortir du dossier prévu ;
* les noms de fichiers doivent être filtrés ou normalisés ;
* les collisions doivent être gérées ;
* les permissions doivent être limitées.

### Risques à prévenir

* traversée de chemin ;
* écrasement de fichier ;
* accès à un fichier système ;
* écriture hors du dossier autorisé ;
* extension trompeuse ;
* nom réservé ;
* chemin absolu non prévu ;
* lien vers une autre zone du système.

## Téléversement de fichiers

Un fichier téléversé doit être contrôlé avant d’être utilisé.

### Contrôles possibles

* taille ;
* extension ;
* type réel ;
* signature ;
* contenu actif ;
* antivirus ;
* nom ;
* destination ;
* quota ;
* duplication ;
* permissions ;
* propriétaire ;
* durée de conservation.

Un fichier téléversé ne doit pas être exécuté simplement parce que son extension semble correcte.

## Archives

Lorsqu’une archive est acceptée, chaque entrée doit être vérifiée avant extraction.

### Risques principaux

* sortie du dossier cible ;
* archive démesurée après décompression ;
* trop grand nombre de fichiers ;
* profondeur excessive ;
* noms malveillants ;
* écrasement ;
* liens symboliques ;
* contenu exécutable ;
* fichiers imbriqués.

### Garde-fous possibles

| Garde-fou                      | Valeur du projet |
| ------------------------------ | ---------------- |
| Taille maximale de l’archive   | [valeur]         |
| Taille totale décompressée     | [valeur]         |
| Nombre maximal de fichiers     | [valeur]         |
| Profondeur maximale            | [valeur]         |
| Ratio maximal de décompression | [valeur]         |
| Types autorisés                | [liste]          |

Une fonction d’extraction globale ne doit pas être utilisée sans validation des entrées lorsque les archives ne sont pas fiables.

## Contenu actif et exécution

Un contenu reçu ne doit pas être exécuté par défaut.

Cela concerne :

* scripts ;
* macros ;
* commandes ;
* exécutables ;
* formules actives ;
* fichiers bureautiques actifs ;
* code généré ;
* code reçu ;
* extensions ;
* modèles d’IA ;
* fichiers téléchargés.

Lorsque l’exécution est nécessaire, elle doit être :

* explicitement prévue ;
* isolée ;
* limitée ;
* journalisée ;
* interrompable ;
* soumise à des permissions ;
* contrôlée avant exécution.

## Désérialisation

Les formats capables de recréer directement des objets ou d’exécuter du code doivent être traités avec prudence.

À éviter sur une entrée non fiable :

* désérialisation binaire non sûre ;
* `pickle` ;
* YAML non sécurisé ;
* objets dynamiques ;
* chargement automatique de classes ;
* exécution de expressions.

Il faut privilégier :

* les formats simples ;
* les schémas explicites ;
* les listes de valeurs autorisées ;
* les parseurs sûrs ;
* les validations après lecture.

## Base de données

Les accès à la base de données doivent respecter :

* les requêtes paramétrées ;
* les droits minimaux ;
* la séparation des comptes ;
* la validation métier ;
* les transactions ;
* les sauvegardes ;
* les migrations contrôlées ;
* la journalisation adaptée.

### Risques à prévenir

* injection ;
* suppression massive ;
* modification sans filtre ;
* exposition d’identifiants ;
* compte trop privilégié ;
* sauvegarde non protégée ;
* migration irréversible ;
* données de test en production.

## Interfaces web et API

Les interfaces exposées doivent prévoir :

* authentification ;
* autorisation ;
* validation ;
* limitation de fréquence ;
* gestion des erreurs ;
* protection contre les requêtes abusives ;
* politique de partage entre origines ;
* versionnement ;
* journalisation ;
* révocation des accès.

### Risques fréquents

* injection ;
* falsification de requête ;
* script injecté ;
* accès direct à une ressource d’un autre utilisateur ;
* absence de limite ;
* exposition de détails techniques ;
* jeton dans l’URL ;
* configuration trop permissive.

## Secrets

Les secrets comprennent notamment :

* mots de passe ;
* clés d’API ;
* clés privées ;
* certificats ;
* jetons ;
* identifiants techniques ;
* secrets de session ;
* codes de récupération.

### Règles

* ne jamais les placer dans le dépôt ;
* ne jamais les écrire en clair dans la documentation ;
* ne jamais les inclure dans un export ordinaire ;
* ne jamais les afficher dans les journaux ;
* limiter leur accès ;
* permettre leur rotation ;
* utiliser un stockage adapté ;
* supprimer les secrets inutilisés ;
* révoquer immédiatement un secret compromis.

Un fichier `.env` n’est pas sûr simplement parce qu’il n’est pas public.

## Chiffrement

Le chiffrement peut être nécessaire :

* pendant le transport ;
* au repos ;
* dans les sauvegardes ;
* dans les exports ;
* sur les appareils ;
* pour les secrets.

### Règles

* utiliser des protocoles reconnus ;
* éviter les algorithmes conçus localement ;
* prévoir la gestion des clés ;
* prévoir la rotation ;
* éviter de conserver la clé avec la donnée chiffrée ;
* documenter les limites ;
* vérifier la restauration.

Le chiffrement ne remplace pas les contrôles d’accès.

## Réseau

Les communications réseau doivent être limitées et documentées.

Pour chaque flux important, préciser :

| Origine   | Destination   | Données   | Protocole   | Justification |
| --------- | ------------- | --------- | ----------- | ------------- |
| [Origine] | [Destination] | [Données] | [Protocole] | [Raison]      |

### Règles

* chiffrer les communications sensibles ;
* vérifier les certificats ;
* limiter les ports ouverts ;
* supprimer les services inutiles ;
* isoler les composants lorsque nécessaire ;
* documenter les destinations externes ;
* prévoir les interruptions ;
* limiter les accès d’administration.

## Dépendances

Toute dépendance peut introduire un risque.

Le projet doit suivre :

* le nom ;
* la version ;
* la source ;
* la licence ;
* le rôle ;
* les vulnérabilités connues ;
* l’état de maintenance ;
* les alternatives ;
* les mises à jour.

Une dépendance ne doit pas être ajoutée uniquement pour éviter quelques lignes de code si elle introduit un risque disproportionné.

Les règles détaillées sont définies dans `14_DEPENDANCES_0.md`.

## Extensions et plugins

Une extension doit déclarer :

* ses permissions ;
* ses accès aux données ;
* son utilisation du réseau ;
* ses dépendances ;
* ses destinations ;
* ses secrets ;
* ses effets de bord.

Une extension ne peut pas contourner les protections fondamentales du projet.

Les règles détaillées sont définies dans `07_EXTENSIONS_ET_PLUGINS_0.md`.

## Intelligence artificielle

Une IA peut introduire des risques spécifiques :

* fuite de données ;
* prompt malveillant ;
* instruction cachée ;
* résultat inventé ;
* code dangereux ;
* dépendance à un fournisseur ;
* conservation externe ;
* décision non contrôlée.

### Règles

* minimiser les données transmises ;
* exclure les secrets ;
* signaler les fournisseurs externes ;
* ne pas exécuter automatiquement le code produit ;
* vérifier les résultats ;
* conserver une validation humaine pour les décisions importantes ;
* isoler les outils accessibles à l’IA ;
* limiter ses permissions.

Les règles détaillées sont définies dans `20_CHARTE_IA_0.md`.

## Journaux

Les journaux doivent aider à comprendre les événements sans créer une nouvelle fuite.

Ils peuvent contenir :

* date ;
* type d’événement ;
* acteur ;
* action ;
* résultat ;
* identifiant technique ;
* gravité.

Ils ne doivent pas contenir inutilement :

* mots de passe ;
* jetons ;
* clés ;
* contenu privé ;
* données de santé ;
* numéros complets ;
* données sensibles non nécessaires ;
* fichiers complets.

### Conservation

La durée de conservation doit être définie.

Un journal conservé indéfiniment peut devenir un risque.

## Messages d’erreur

Un message d’erreur destiné à l’utilisateur doit être :

* compréhensible ;
* honnête ;
* utile ;
* sans secret ;
* sans chemin interne inutile ;
* sans détail facilitant une attaque.

Les détails techniques peuvent être placés dans un journal protégé.

Une erreur ne doit pas être transformée en message de réussite.

## Fichiers temporaires

Les fichiers temporaires doivent être :

* créés dans un emplacement prévu ;
* protégés ;
* supprimés après usage ;
* supprimés aussi en cas d’erreur ;
* exclus des sauvegardes ou exports si nécessaire ;
* limités en taille ;
* nettoyés après interruption lorsque possible.

Un fichier temporaire contenant une donnée sensible doit recevoir les mêmes protections que la donnée d’origine.

## Limites de ressources

Le projet doit prévoir des garde-fous adaptés.

| Ressource                      | Limite   |
| ------------------------------ | -------- |
| Taille maximale d’un fichier   | [valeur] |
| Nombre maximal d’éléments      | [valeur] |
| Durée maximale d’une opération | [valeur] |
| Nombre maximal de requêtes     | [valeur] |
| Mémoire maximale               | [valeur] |
| Espace disque maximal          | [valeur] |
| Profondeur maximale            | [valeur] |

Un dépassement doit :

* arrêter ou limiter l’opération ;
* produire une erreur claire ;
* éviter un crash général ;
* ne pas laisser un résultat présenté comme valide.

## Sauvegardes

Les sauvegardes doivent préciser :

* les données incluses ;
* la fréquence ;
* l’emplacement ;
* le chiffrement ;
* la rétention ;
* les responsables ;
* la restauration ;
* les tests ;
* les exclusions.

### Principe

> Une sauvegarde non testée n’est pas une garantie de restauration.

Au moins une copie importante doit être séparée du système principal lorsque le risque le justifie.

## Restauration

La procédure de restauration doit préciser :

* qui peut la lancer ;
* quelles données sont restaurées ;
* à partir de quel état ;
* quelles données récentes peuvent être perdues ;
* comment vérifier l’intégrité ;
* comment éviter d’écraser une version correcte ;
* comment documenter l’incident.

## Disponibilité et continuité

Le projet doit connaître les composants critiques.

| Composant   | Conséquence d’une panne | Mode dégradé | Délai acceptable |
| ----------- | ----------------------- | ------------ | ---------------- |
| [Composant] | [Conséquence]           | [Mode]       | [Délai]          |

La continuité doit être proportionnée à l’importance réelle du projet.

## Mises à jour

Les mises à jour de sécurité doivent être :

* surveillées ;
* évaluées ;
* testées ;
* appliquées selon leur criticité ;
* documentées lorsqu’elles modifient le fonctionnement ;
* réversibles lorsque possible.

Une version non maintenue doit être signalée.

## Environnements

Les environnements doivent être distingués lorsque nécessaire :

* développement ;
* test ;
* préproduction ;
* production ;
* démonstration.

### Règles

* ne pas utiliser les secrets de production en test ;
* ne pas utiliser de vraies données sensibles sans nécessité ;
* ne pas activer le mode debug en production ;
* ne pas exposer les outils internes ;
* limiter les accès ;
* documenter les différences.

## Sécurité par défaut

La configuration initiale doit privilégier l’option la plus sûre.

Exemples :

* accès refusé plutôt qu’ouvert ;
* service désactivé plutôt qu’exposé ;
* données privées plutôt que publiques ;
* permissions minimales ;
* réseau désactivé lorsqu’il n’est pas nécessaire ;
* export sensible exclu par défaut ;
* suppression avec confirmation.

L’utilisateur peut parfois assouplir une règle, mais le risque doit être visible.

## Échec sécurisé

En cas d’erreur, le projet doit revenir vers un état sûr.

Exemples :

* refuser l’accès si l’autorisation ne peut pas être vérifiée ;
* ne pas appliquer une modification partielle dangereuse ;
* ne pas publier un fichier incomplet ;
* ne pas continuer avec une configuration invalide ;
* ne pas considérer un service indisponible comme une suppression de données.

## Signalement des incidents

Un incident de sécurité peut concerner :

* un accès non autorisé ;
* une fuite ;
* une suppression ;
* un secret exposé ;
* une attaque ;
* une vulnérabilité ;
* un compte compromis ;
* une sauvegarde perdue ;
* une transmission incorrecte.

### Informations à conserver

* date de découverte ;
* description ;
* données concernées ;
* impact ;
* cause connue ;
* mesures immédiates ;
* corrections ;
* personnes informées ;
* obligations éventuelles ;
* suivi.

## Réponse à incident

Une réponse à incident peut suivre les étapes suivantes :

```text
Détecter
→ contenir
→ préserver les preuves utiles
→ corriger
→ restaurer
→ vérifier
→ documenter
→ prévenir la répétition
```

Il faut éviter de supprimer trop vite les traces utiles à la compréhension.

## Publication responsable

Lorsqu’une vulnérabilité est signalée :

* accuser réception ;
* évaluer ;
* limiter l’exposition ;
* corriger ;
* coordonner la publication ;
* remercier le signalement lorsque cela convient ;
* éviter les représailles contre un signalement de bonne foi.

Un fichier `SECURITY.md` peut décrire la procédure publique.

## Invariants

### SEC1 — Entrées non fiables par défaut

Toute entrée externe est validée avant utilisation.

### SEC2 — Accès minimaux

Chaque personne ou composant possède uniquement les droits nécessaires.

### SEC3 — Secrets protégés

Aucun secret ne doit apparaître dans le code, les journaux ou les exports ordinaires.

### SEC4 — Erreurs visibles

Une erreur importante ne doit pas être ignorée ni transformée en réussite.

### SEC5 — Écriture limitée

Aucun composant ne doit écrire hors des emplacements autorisés.

### SEC6 — Contenu non exécuté par défaut

Un contenu reçu ne doit pas être exécuté sans règle, contrôle et isolation adaptés.

### SEC7 — Données sensibles identifiées

Les données personnelles, sensibles ou confidentielles sont classées et protégées.

### SEC8 — Flux réseau connus

Les principales communications sortantes et entrantes sont documentées.

### SEC9 — Dépendances surveillées

Les dépendances importantes et leurs risques sont identifiables.

### SEC10 — Sauvegardes restaurables

Les données importantes disposent d’une stratégie de sauvegarde et de restauration adaptée.

### SEC11 — Journaux maîtrisés

Les journaux ne doivent pas devenir une source de fuite.

### SEC12 — Configuration sûre par défaut

Le projet ne doit pas être exposé inutilement dans sa configuration initiale.

### SEC13 — Résultats partiels signalés

Une opération interrompue ou partielle ne doit pas être présentée comme réussie.

### SEC14 — Incidents traçables

Les incidents importants sont documentés et suivis.

### SEC15 — Sécurité proportionnée

Les mesures doivent être adaptées au risque réel sans créer une complexité injustifiée.

## Exemple

Un site accepte l’envoi de documents PDF.

Le système :

* limite la taille ;
* vérifie l’extension et le type réel ;
* renomme le fichier ;
* le stocke hors du dossier public ;
* interdit son exécution ;
* limite l’accès à l’utilisateur concerné ;
* journalise l’opération sans enregistrer le contenu ;
* supprime le fichier selon la durée prévue.

En cas de fichier invalide :

* le fichier est refusé ;
* aucun traitement dangereux n’est exécuté ;
* l’utilisateur reçoit un message clair ;
* l’erreur technique est journalisée.

## Contre-exemple

Un site accepte n’importe quel fichier et :

* conserve son nom original ;
* le place dans un dossier web exécutable ;
* ne contrôle pas sa taille ;
* ne vérifie pas le type ;
* affiche le chemin complet en cas d’erreur ;
* stocke les mots de passe dans les journaux ;
* utilise un compte administrateur pour toutes les opérations.

Cette architecture expose le projet à des risques majeurs.

## Cas limites

### Petit projet personnel

Même un petit projet doit au minimum protéger :

* les secrets ;
* les sauvegardes ;
* les accès ;
* les données personnelles ;
* les publications.

### Projet entièrement local

Un projet local reste exposé à :

* un autre utilisateur du poste ;
* un logiciel malveillant ;
* une erreur ;
* un disque défaillant ;
* une sauvegarde absente ;
* une extension compromise.

### Projet public sans compte

L’absence de compte ne supprime pas les risques :

* abus de formulaire ;
* surcharge ;
* injection ;
* téléversement ;
* collecte de données ;
* exposition de configuration.

### Dépendance obligatoire

Lorsqu’une dépendance ne peut pas être remplacée, le risque doit être documenté et compensé autant que possible.

### Erreur impossible à détailler

Le système doit fournir un message général sûr et conserver les détails dans un emplacement protégé.

### Donnée sensible nécessaire

La nécessité doit être justifiée, l’accès limité et la durée de conservation définie.

## Critères d’acceptation

La sécurité du projet est suffisamment définie lorsque :

* les principaux risques sont identifiés ;
* les données sensibles sont classées ;
* les responsabilités sont connues ;
* les accès sont limités ;
* les entrées sont validées ;
* les secrets sont protégés ;
* les fichiers et archives sont encadrés ;
* les flux réseau importants sont connus ;
* les dépendances sont suivies ;
* les erreurs restent visibles ;
* les journaux n’exposent pas de données inutiles ;
* les sauvegardes et restaurations sont prévues ;
* les incidents peuvent être traités ;
* les limites de ressources sont définies lorsque nécessaires ;
* les invariants sont vérifiables.

## Questions de contrôle

1. Quelles sont les données les plus sensibles ?
2. Qui peut y accéder ?
3. Ces accès sont-ils tous nécessaires ?
4. Quels comptes disposent de droits élevés ?
5. Les entrées sont-elles validées côté traitement ?
6. Les fichiers peuvent-ils être exécutés ?
7. Les chemins sont-ils contrôlés ?
8. Les archives sont-elles vérifiées avant extraction ?
9. Les secrets sont-ils présents dans le dépôt ?
10. Les journaux contiennent-ils des informations sensibles ?
11. Quelles données quittent le système ?
12. Vers quelles destinations ?
13. Les communications sont-elles chiffrées ?
14. Les dépendances sont-elles maintenues ?
15. Les sauvegardes sont-elles chiffrées ?
16. Une restauration a-t-elle été testée ?
17. Que se passe-t-il si un service externe disparaît ?
18. Que se passe-t-il si un compte administrateur est compromis ?
19. Le système échoue-t-il vers un état sûr ?
20. Les incidents sont-ils documentés ?
21. Les mesures sont-elles proportionnées au risque ?
22. Un audit ou un avis spécialisé est-il nécessaire ?

## Références

* `01_CONSTITUTION_0.md`
* `04_ARCHITECTURE_0.md`
* `05_MODELES_DE_DONNEES_0.md`
* `07_EXTENSIONS_ET_PLUGINS_0.md`
* `09_EXPORTS_0.md`
* `11_SYNCHRONISATION_0.md`
* `13_LICENSE_POLICY_0.md`
* `14_DEPENDANCES_0.md`
* `15_TESTS_0.md`
* `18_INTERFACES_0.md`
* `20_CHARTE_IA_0.md`
* `21_ANTI_PATTERNS.md`
* `22_DECISION_TREE.md`
* `23_CHECKLISTS_0.md`
* `25_PARKING_0.md`
* `32_CHARTE_DONNEES_0.md`

<!-- Principes universels de sécurité, de protection des données, de contrôle des accès et de gestion des incidents. -->
