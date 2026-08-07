# 18_INTERFACES

> Statut : modèle universel à adapter · Source d’autorité : **contrats, échanges et frontières du projet**

## Objectif

Décrire clairement les **interfaces du projet**, c’est-à-dire tous les points où deux éléments doivent communiquer, collaborer ou échanger quelque chose.

Une interface peut relier :

- deux personnes ou deux équipes ;
- deux étapes d’un processus ;
- deux documents ;
- deux modules logiciels ;
- un service et ses utilisateurs ;
- un appareil et un autre appareil ;
- une organisation et un partenaire externe ;
- une base de données et une application ;
- un projet et son environnement juridique, financier ou institutionnel.

Ce document sert à éviter les zones floues, les dépendances cachées, les doubles responsabilités et les échanges impossibles à vérifier.

Il complète notamment :

- `03_RESULTAT_ATTENDU_0.md` pour ce qui doit être produit ;
- `04_ARCHITECTURE_0.md` pour l’organisation générale du projet ;
- `05_MODELES_DE_DONNEES_0.md` pour la structure des informations ;
- `07_EXTENSIONS_ET_PLUGINS_0.md` pour les composants ajoutés ou remplaçables ;
- `11_SYNCHRONISATION_0.md` pour les échanges et mises à jour entre sources ;
- `12_SECURITY_0.md` pour la protection des accès et des données ;
- `15_TESTS_0.md` pour la vérification des contrats ;
- `17_CONVENTIONS_DE_CODAGE_0.md` lorsque l’interface comporte du code ;
- `19_ARCHITECTURE_DECISIONS_0.md` pour les choix structurants.

---

## 1. Définition simple

Une interface est une **frontière organisée** entre deux parties.

Elle précise au minimum :

1. qui ou quoi communique ;
2. ce qui entre ;
3. ce qui sort ;
4. sous quelle forme ;
5. à quel moment ;
6. selon quelles règles ;
7. qui est responsable ;
8. ce qui se passe en cas d’erreur.

Une interface n’est donc pas uniquement un écran ou une API.

Un formulaire papier, une réunion de validation, un fichier CSV, un guichet, une procédure d’approbation, un connecteur logiciel ou une prise électrique sont également des interfaces.

---

## 2. Principe directeur

> **Chaque frontière importante doit avoir un contrat compréhensible, vérifiable et proportionné au risque.**

Ce contrat peut être très simple pour un petit projet.

Il peut prendre la forme :

- d’une phrase ;
- d’un tableau ;
- d’un formulaire ;
- d’une procédure ;
- d’un schéma ;
- d’un cahier des charges ;
- d’un contrat d’API ;
- d’un protocole technique ;
- d’une convention entre organisations.

Le niveau de détail doit être adapté à la complexité et aux conséquences d’un échec.

---


## Échanges à travers une interface — Représentation visuelle

```mermaid
flowchart LR
    A["Acteur<br/>(utilisateur)"]
    B["Interface<br/>(contrat)"]
    C["Système<br/>(logique)"]
    
    A -->|Demande| B
    B -->|Requête validée| C
    C -->|Réponse| B
    B -->|Résultat| A
    
    style B fill:#fff9c4
```


## 3. Principes généraux

### 3.1 Responsabilités explicites

Chaque interface doit avoir au moins un responsable clairement identifié.

Le responsable garantit notamment :

- la définition du contrat ;
- sa mise à jour ;
- son accessibilité ;
- son respect ;
- le traitement des incidents ;
- la communication des changements.

Lorsqu’une interface relie deux parties, chacune doit savoir ce qu’elle doit fournir et ce qu’elle peut attendre.

### 3.2 Couplage maîtrisé

Chaque partie doit dépendre le moins possible des détails internes de l’autre.

Une modification interne ne devrait pas obliger toutes les autres parties à changer, tant que le contrat d’interface reste respecté.

### 3.3 Contrat avant implémentation

Pour une interface importante, le contrat devrait être défini avant ou pendant la conception, et non découvert uniquement lorsque les problèmes apparaissent.

### 3.4 Entrées non fiables par défaut

Toute donnée ou demande reçue doit être considérée comme potentiellement :

- incomplète ;
- incorrecte ;
- obsolète ;
- mal formatée ;
- dupliquée ;
- non autorisée ;
- malveillante ;
- incompatible avec la version actuelle.

L’interface doit donc préciser ses validations.

### 3.5 Erreurs visibles et compréhensibles

Une erreur ne doit pas être silencieuse lorsqu’elle empêche le résultat attendu.

Le message d’erreur doit être adapté à son destinataire :

- compréhensible pour l’utilisateur ;
- précis pour l’équipe opérationnelle ;
- exploitable pour l’équipe technique ;
- traçable lorsque le risque l’exige.

### 3.6 Évolution contrôlée

Toute modification incompatible d’une interface doit être :

- identifiée ;
- documentée ;
- annoncée ;
- testée ;
- accompagnée d’une transition ;
- validée selon la gouvernance du projet.

### 3.7 Proportionnalité

Une petite interface sans conséquence grave ne nécessite pas la même formalisation qu’une interface touchant :

- des paiements ;
- des données personnelles ;
- la sécurité ;
- la santé ;
- des décisions juridiques ;
- une infrastructure critique ;
- un grand nombre d’utilisateurs.

---

## 4. Typologie des interfaces

Le projet coche et complète uniquement les catégories qui le concernent.

### 4.1 Interfaces humaines

Elles organisent les échanges entre personnes, rôles ou équipes.

Exemples :

- demande d’une personne vers un service ;
- validation par un responsable ;
- passage d’un dossier entre deux équipes ;
- transmission d’une consigne ;
- remontée d’un incident ;
- réunion de décision ;
- accueil d’un bénéficiaire ou d’un client.

À préciser :

- rôle émetteur ;
- rôle destinataire ;
- canal ;
- délai attendu ;
- informations obligatoires ;
- preuve de réception ;
- procédure d’escalade ;
- solution en cas d’absence.

### 4.2 Interfaces organisationnelles

Elles relient des services, départements, associations, entreprises, administrations ou partenaires.

Exemples :

- commande auprès d’un fournisseur ;
- transfert d’un dossier à une administration ;
- collaboration entre deux associations ;
- validation juridique ;
- facturation ;
- transmission à un sous-traitant.

À préciser :

- périmètre de chaque organisation ;
- responsabilités contractuelles ;
- délais ;
- formats attendus ;
- confidentialité ;
- gestion des litiges ;
- sortie ou remplacement du partenaire.

### 4.3 Interfaces documentaires

Elles relient des documents ou des étapes documentaires.

Exemples :

- formulaire vers registre ;
- décision vers feuille de route ;
- cahier des charges vers tests ;
- inventaire vers structure ;
- compte rendu vers liste d’actions ;
- fichier source vers publication finale.

À préciser :

- document source ;
- document destinataire ;
- informations reprises ;
- règle de mise à jour ;
- source d’autorité ;
- version ;
- responsable ;
- archivage.

### 4.4 Interfaces de processus

Elles organisent le passage d’une étape à une autre.

Exemples :

- idée vers étude ;
- demande vers analyse ;
- analyse vers décision ;
- décision vers réalisation ;
- réalisation vers test ;
- test vers livraison ;
- incident vers correction.

À préciser :

- condition d’entrée ;
- résultat attendu ;
- condition de sortie ;
- critères de validation ;
- responsable de l’étape suivante ;
- traitement des retours en arrière.

### 4.5 Interfaces utilisateurs

Elles permettent à une personne d’interagir avec un produit, un service, un document ou un dispositif.

Exemples :

- écran ;
- formulaire ;
- tableau de bord ;
- guichet ;
- panneau ;
- bouton ;
- notice ;
- commande vocale ;
- borne ;
- application mobile.

À préciser :

- public visé ;
- objectif principal ;
- actions possibles ;
- informations affichées ;
- confirmations ;
- erreurs ;
- accessibilité ;
- comportement sur différents appareils ;
- aide et assistance.

### 4.6 Interfaces logicielles

Elles relient des composants, applications, services ou bibliothèques.

Exemples :

- fonctions publiques ;
- API ;
- événements ;
- files de messages ;
- connecteurs ;
- commandes ;
- imports et exports ;
- webhooks ;
- protocoles réseau.

À préciser :

- nom et version ;
- entrées ;
- sorties ;
- formats ;
- erreurs ;
- authentification ;
- limites ;
- délais ;
- répétition des demandes ;
- compatibilité ;
- disponibilité attendue.

### 4.7 Interfaces de données

Elles organisent la lecture, l’écriture, le transfert ou la transformation des données.

Exemples :

- base de données vers application ;
- tableur vers import ;
- formulaire vers registre ;
- appareil de mesure vers tableau de bord ;
- ancienne base vers nouvelle base.

À préciser :

- source d’autorité ;
- schéma ;
- format ;
- encodage ;
- identifiants ;
- unités ;
- dates et fuseaux horaires ;
- valeurs obligatoires ;
- valeurs absentes ;
- validation ;
- déduplication ;
- conservation ;
- suppression ;
- traçabilité.

### 4.8 Interfaces matérielles

Elles relient des objets, machines, équipements ou infrastructures.

Exemples :

- alimentation électrique ;
- câble ;
- connecteur ;
- capteur ;
- fixation ;
- dimensions d’assemblage ;
- réseau ;
- système de sécurité ;
- conditions environnementales.

À préciser :

- dimensions ;
- tolérances ;
- puissance ;
- tension ;
- protocole ;
- orientation ;
- matériaux ;
- contraintes mécaniques ;
- température ;
- humidité ;
- entretien ;
- sécurité ;
- certification éventuelle.

### 4.9 Interfaces externes

Elles relient le projet à des éléments hors de son contrôle direct.

Exemples :

- fournisseur ;
- API tierce ;
- banque ;
- plateforme de paiement ;
- service postal ;
- administration ;
- réseau social ;
- hébergeur ;
- prestataire ;
- service d’identité.

À préciser :

- dépendance créée ;
- niveau de service attendu ;
- coût ;
- conditions d’utilisation ;
- données transmises ;
- réversibilité ;
- solution de remplacement ;
- procédure en cas d’indisponibilité.

### 4.10 Interfaces juridiques et réglementaires

Elles organisent la relation entre le projet et ses obligations.

Exemples :

- consentement ;
- contrat ;
- licence ;
- droit d’accès ;
- demande de suppression ;
- procédure de réclamation ;
- contrôle réglementaire ;
- déclaration obligatoire.

À préciser :

- base applicable ;
- personne responsable ;
- informations à fournir ;
- preuve à conserver ;
- délai de réponse ;
- canal officiel ;
- procédure de recours.

---

## 5. Fiche universelle d’une interface

Chaque interface importante peut être décrite avec le modèle suivant.

```text
Identifiant :
Nom de l’interface :
Statut : proposée / active / à modifier / dépréciée / retirée
Version :
Date de dernière validation :

Partie A :
Partie B :
Responsable principal :
Responsables secondaires :

Objectif :
Périmètre :
Hors périmètre :

Déclencheur :
Entrées :
Sorties :
Format ou support :
Fréquence :
Délai attendu :
Volume attendu :

Préconditions :
Validations :
Règles de traitement :
Garanties fournies :
Limites connues :

Erreurs possibles :
Comportement en cas d’erreur :
Nouvelle tentative :
Escalade :
Solution de secours :

Accès et autorisations :
Données sensibles :
Traçabilité :
Conservation :

Compatibilité :
Dépendances :
Versions prises en charge :
Procédure de changement :
Procédure de retrait :

Tests associés :
Preuves attendues :
Documents liés :
Décisions liées :
```

Le projet peut supprimer les champs inutiles, mais ne doit pas masquer une contrainte importante.

---

## 6. Contrat minimal

Pour une interface simple, le minimum acceptable est :

| Élément | Description |
|---|---|
| Parties | Qui échange avec qui ? |
| Objectif | Pourquoi cette interface existe-t-elle ? |
| Entrée | Que doit fournir la partie émettrice ? |
| Sortie | Que reçoit la partie destinataire ? |
| Format | Sous quelle forme ? |
| Délai | Quand ou dans quel délai ? |
| Validation | Comment sait-on que l’échange est correct ? |
| Erreur | Que fait-on en cas d’échec ? |
| Responsable | Qui maintient le contrat ? |

---

## 7. Entrées

Une entrée doit être décrite sans ambiguïté.

Pour chaque entrée importante, préciser :

- son nom ;
- son origine ;
- son type ou support ;
- son format ;
- si elle est obligatoire ;
- sa valeur par défaut éventuelle ;
- les valeurs autorisées ;
- les limites de taille ou de quantité ;
- l’unité ;
- la précision ;
- l’encodage ;
- les règles de validation ;
- le comportement si elle manque ;
- le comportement si elle est invalide.

### Exemple générique

| Entrée | Obligatoire | Format | Validation | Si absente ou invalide |
|---|---:|---|---|---|
| Identifiant | Oui | Texte ou nombre stable | Doit exister et être unique | Refus avec message explicite |
| Date | Selon le cas | Format défini par le projet | Date réelle et cohérente | Demande de correction |
| Pièce jointe | Non | Formats autorisés | Taille, type et sécurité | Ignorée ou refusée selon le risque |
| Commentaire | Non | Texte | Longueur maximale | Réduction interdite sans avertissement |

---

## 8. Sorties

Une sortie doit permettre au destinataire de savoir :

- ce qui a été produit ;
- si l’opération a réussi ;
- si le résultat est complet ;
- quelles réserves existent ;
- quelle version a été utilisée ;
- quand le résultat a été produit ;
- qui ou quoi l’a produit ;
- comment poursuivre.

Une sortie importante ne doit pas laisser croire à une réussite lorsque le traitement est partiel ou incertain.

---

## 9. États et statuts

Lorsqu’une interface gère un processus, ses états doivent être définis.

Exemple générique :

```text
BROUILLON
  ↓
SOUMIS
  ↓
EN_ANALYSE
  ↓
ACCEPTE ──────────→ TERMINE
  ↓
A_CORRIGER ───────→ SOUMIS
  ↓
REFUSE
```

Pour chaque état, préciser :

- qui peut y entrer ;
- qui peut le modifier ;
- les actions permises ;
- les actions interdites ;
- les informations obligatoires ;
- les notifications éventuelles ;
- les sorties possibles.

Les noms d’état doivent être compréhensibles et ne pas couvrir plusieurs réalités différentes.

---

## 10. Synchronisation et ordre des échanges

Lorsqu’une interface comporte plusieurs échanges, préciser leur ordre.

Exemple :

1. la partie A envoie une demande ;
2. la partie B confirme la réception ;
3. la partie B valide les données ;
4. la partie B traite la demande ;
5. la partie B produit un résultat ;
6. la partie A confirme ou conteste le résultat.

À documenter lorsque pertinent :

- traitement immédiat ou différé ;
- ordre obligatoire ;
- délais maximaux ;
- gestion de plusieurs demandes simultanées ;
- répétition d’une même demande ;
- annulation ;
- reprise après interruption ;
- cohérence entre plusieurs sources.

Voir également `11_SYNCHRONISATION_0.md`.

---

## 11. Répétition, doublons et idempotence

Une même demande peut être envoyée plusieurs fois à cause :

- d’une erreur humaine ;
- d’un double clic ;
- d’une perte de connexion ;
- d’une nouvelle tentative automatique ;
- d’un traitement interrompu ;
- d’une synchronisation répétée.

L’interface doit préciser si la répétition :

- ne produit aucun effet supplémentaire ;
- met à jour le même élément ;
- crée volontairement un nouvel élément ;
- est refusée ;
- nécessite une confirmation.

Pour les opérations sensibles, un identifiant unique de demande ou une clé de déduplication peut être nécessaire.

---

## 12. Erreurs et incidents

### 12.1 Catégories d’erreurs

Les erreurs peuvent être classées ainsi :

| Catégorie | Exemple | Traitement attendu |
|---|---|---|
| Entrée invalide | Champ manquant, format incorrect | Refuser ou demander correction |
| Accès interdit | Rôle non autorisé | Refuser sans exposer d’information sensible |
| Ressource absente | Dossier ou élément introuvable | Message explicite et action possible |
| Conflit | Version modifiée ailleurs | Ne pas écraser silencieusement |
| Indisponibilité | Service externe inaccessible | Réessai contrôlé ou solution de secours |
| Limite atteinte | Taille, quota ou délai dépassé | Informer et proposer une alternative |
| Erreur interne | Traitement impossible | Tracer, protéger les données et escalader |
| Résultat partiel | Une partie seulement a réussi | Identifier précisément ce qui manque |

### 12.2 Contenu d’un bon message d’erreur

Un message utile indique :

- ce qui n’a pas fonctionné ;
- ce qui a ou n’a pas été modifié ;
- ce que la personne peut faire ;
- à qui s’adresser si nécessaire ;
- une référence d’incident lorsque pertinent.

Il ne doit pas révéler inutilement :

- des secrets ;
- des mots de passe ;
- des clés ;
- des chemins internes sensibles ;
- des données concernant d’autres personnes ;
- des détails exploitables pour une attaque.

---

## 13. Gestion des délais

Toute interface dépendant du temps doit préciser :

- délai normal ;
- délai maximal ;
- heure ou période de disponibilité ;
- jours ouvrables ou calendaires ;
- fuseau horaire ;
- comportement après expiration ;
- procédure urgente ;
- notification de retard.

Les termes vagues comme « rapidement », « bientôt » ou « dès que possible » doivent être remplacés par une règle vérifiable lorsque le délai est important.

---

## 14. Capacités et limites

Une interface ne doit pas promettre plus qu’elle ne peut fournir.

Préciser selon le cas :

- nombre maximal d’utilisateurs ;
- nombre maximal de demandes ;
- taille maximale ;
- débit ;
- fréquence ;
- durée de traitement ;
- disponibilité ;
- précision ;
- tolérance ;
- langues prises en charge ;
- appareils ou navigateurs compatibles ;
- zones géographiques couvertes.

Les limites doivent être distinguées entre :

- limites volontaires ;
- limites techniques ;
- limites contractuelles ;
- limites légales ;
- limites temporaires.

---

## 15. Sécurité et confidentialité

Pour chaque interface sensible, préciser :

- qui peut l’utiliser ;
- comment l’identité est vérifiée ;
- quelles autorisations sont nécessaires ;
- quelles données transitent ;
- si elles sont chiffrées ;
- où elles sont conservées ;
- combien de temps ;
- qui peut consulter les traces ;
- comment révoquer un accès ;
- comment signaler un incident.

Une interface ne doit pas donner accès à plus d’informations ou de fonctions que nécessaire.

Voir `12_SECURITY_0.md`, `37_CONTENUS_SENSIBLES_0.md` et `38_DROITS_DES_PERSONNES_0.md`.

---

## 16. Accessibilité et inclusion

Toute interface destinée à des personnes doit tenir compte, selon son contexte :

- de la compréhension du langage ;
- des handicaps visuels, auditifs, moteurs ou cognitifs ;
- de la navigation au clavier ;
- du contraste ;
- de la taille des textes ;
- des lecteurs d’écran ;
- des sous-titres ou transcriptions ;
- de l’usage sur mobile ;
- des connexions lentes ;
- des compétences numériques variables ;
- de l’existence d’un canal alternatif.

Une interface ne doit pas exclure inutilement une personne parce qu’elle ne maîtrise pas un outil ou ne dispose pas d’un équipement particulier.

---

## 17. Langue, terminologie et formats locaux

Préciser :

- langue principale ;
- langues disponibles ;
- terminologie officielle ;
- format des dates ;
- fuseau horaire ;
- séparateur décimal ;
- devise ;
- unités ;
- conventions d’adresse ;
- règles de traduction.

Une traduction ne doit pas modifier le sens du contrat.

Les identifiants techniques stables peuvent rester indépendants de la langue affichée.

---

## 18. Interfaces programmatiques

Cette section s’applique aux projets comportant du logiciel.

### 18.1 Contrat d’une fonction ou d’un service

Un contrat technique devrait préciser :

```text
nom(paramètres) -> résultat
```

mais aussi :

- objectif ;
- types acceptés ;
- valeurs autorisées ;
- préconditions ;
- effets de bord ;
- résultat ;
- erreurs ;
- performances attendues ;
- sécurité ;
- version.

### 18.2 Exemple générique

```text
creer_element(donnees, contexte) -> resultat_creation
```

Contrat possible :

- refuse les données invalides ;
- vérifie les autorisations ;
- ne crée pas de doublon involontaire ;
- renvoie un identifiant stable en cas de réussite ;
- renvoie une erreur structurée en cas d’échec ;
- ne masque pas une réussite partielle ;
- journalise les événements nécessaires sans enregistrer de secret.

### 18.3 API

Pour chaque point d’accès, préciser :

- méthode ou action ;
- chemin ou nom ;
- authentification ;
- paramètres ;
- corps de la demande ;
- réponse ;
- codes ou catégories d’erreur ;
- limites ;
- version ;
- exemples ;
- politique de retrait.

### 18.4 Événements et messages

Pour une architecture événementielle, préciser :

- nom de l’événement ;
- producteur ;
- consommateurs ;
- moment d’émission ;
- contenu ;
- identifiant ;
- ordre garanti ou non ;
- possibilité de doublon ;
- délai ;
- rétention ;
- traitement des échecs.

### 18.5 Commandes en ligne de commande

Pour chaque commande, préciser :

- syntaxe ;
- paramètres ;
- options ;
- entrées ;
- sorties standard ;
- erreurs ;
- codes de sortie ;
- effets produits ;
- exemples ;
- comportement en mode simulation si disponible.

---

## 19. Compatibilité et versions

### 19.1 Versionner les interfaces importantes

Une interface stable doit avoir une version lorsque plusieurs variantes peuvent coexister ou lorsque son évolution peut casser des usages existants.

Exemples :

- version de formulaire ;
- version de schéma ;
- version d’API ;
- version de protocole ;
- version d’un fichier d’échange ;
- version d’une procédure.

### 19.2 Changements compatibles

Un changement est généralement compatible lorsqu’il :

- ajoute une information facultative ;
- clarifie une règle sans changer son effet ;
- améliore un message ;
- corrige un défaut sans invalider les usages conformes ;
- ajoute une nouvelle capacité sans modifier l’existante.

### 19.3 Changements incompatibles

Un changement peut être incompatible lorsqu’il :

- supprime un champ ou une action ;
- change le sens d’une valeur ;
- rend obligatoire une donnée précédemment facultative ;
- modifie un format ;
- change les droits ;
- modifie l’ordre attendu ;
- change une unité ;
- retire une garantie ;
- renomme un identifiant public.

### 19.4 Transition

Une transition peut comprendre :

- coexistence temporaire de deux versions ;
- convertisseur ;
- migration ;
- avertissement ;
- documentation comparative ;
- date de fin ;
- assistance ;
- procédure de retour arrière.

---

## 20. Dépréciation et retrait

Une interface ne doit pas être supprimée brutalement lorsqu’elle est utilisée par d’autres parties, sauf urgence clairement justifiée.

La dépréciation doit préciser :

- ce qui est concerné ;
- pourquoi ;
- depuis quelle date ;
- la solution de remplacement ;
- les impacts ;
- la date prévue de retrait ;
- la personne à contacter ;
- les exceptions éventuelles.

Après retrait :

- les accès inutiles sont désactivés ;
- les secrets sont révoqués ;
- les données sont traitées selon les règles de conservation ;
- la documentation est mise à jour ;
- les dépendances sont supprimées ;
- la décision est tracée.

Voir également `39_PLAN_DE_CESSATION_0.md`.

---

## 21. Interfaces externes et dépendances

Pour chaque interface externe importante, documenter :

| Élément | Contenu attendu |
|---|---|
| Fournisseur ou partenaire | Nom et rôle |
| Service utilisé | Fonction rendue au projet |
| Données échangées | Nature, sens et fréquence |
| Accès | Comptes, clés, rôles |
| Engagement | Disponibilité, délai, support |
| Coût | Fixe, variable, gratuit sous conditions |
| Risque | Panne, changement, fermeture, dépendance |
| Secours | Alternative ou fonctionnement dégradé |
| Sortie | Export, migration, suppression, réversibilité |

Une dépendance externe critique sans solution de sortie doit être identifiée comme risque explicite.

---

## 22. Source d’autorité

Lorsqu’une même information existe à plusieurs endroits, l’interface doit préciser la source d’autorité.

Exemple :

| Information | Source d’autorité | Copies autorisées | Règle de mise à jour |
|---|---|---|---|
| Identité d’un membre | Registre principal | Annuaire, liste de diffusion | Synchronisation depuis le registre |
| Prix actuel | Catalogue officiel | Site, caisse, document commercial | Mise à jour depuis le catalogue |
| Décision | Registre des décisions | Feuille de route, compte rendu | Référence vers la décision |
| Statut d’un dossier | Outil de suivi | Tableau de bord | Lecture seule depuis l’outil |

Une copie ne doit pas devenir silencieusement une source concurrente.

---

## 23. Matrice des interfaces

Une vue globale permet d’identifier les frontières oubliées.

| ID | Interface | Partie A | Partie B | Type | Responsable | Criticité | Statut |
|---|---|---|---|---|---|---|---|
| INT-001 | À compléter | À compléter | À compléter | Humaine / donnée / technique… | À compléter | Faible / moyenne / forte / critique | À définir |
| INT-002 | À compléter | À compléter | À compléter | À compléter | À compléter | À compléter | À définir |

La criticité peut tenir compte :

- du nombre de personnes concernées ;
- du caractère irréversible ;
- du coût d’un échec ;
- de la confidentialité ;
- de la sécurité ;
- de la dépendance opérationnelle ;
- des obligations légales.

---

## 24. Graphe des dépendances

Lorsque plusieurs interfaces sont liées, un schéma peut montrer :

```text
[Source]
   ↓
[Validation]
   ↓
[Traitement]
   ↓
[Registre principal]
   ↓
[Publication / service / export]
```

Le graphe doit permettre de repérer :

- les boucles ;
- les dépendances cachées ;
- les points uniques de panne ;
- les doubles sources d’autorité ;
- les flux non protégés ;
- les étapes sans responsable ;
- les sorties sans destinataire.

Un graphe acyclique n’est pas obligatoire dans tous les projets, mais toute boucle doit être comprise et maîtrisée.

---

## 25. Règles de frontière

Le projet complète cette section avec ses propres règles.

Exemples génériques :

- une partie ne modifie pas directement les données internes d’une autre partie ;
- tout échange passe par une interface documentée ;
- les données externes sont validées avant utilisation ;
- les erreurs ne sont pas transformées silencieusement en succès ;
- les changements incompatibles nécessitent une décision ;
- les accès sont limités au strict nécessaire ;
- les copies ne remplacent pas la source d’autorité ;
- une opération irréversible demande une confirmation ou une validation ;
- les données sensibles ne sont pas envoyées dans un canal non prévu ;
- les interfaces critiques disposent d’un mode de secours.

### Règles propres au projet

| ID | Règle | Justification | Vérification |
|---|---|---|---|
| RF-01 | À compléter | À compléter | À compléter |
| RF-02 | À compléter | À compléter | À compléter |

---

## 26. Invariants

Un invariant est une règle qui doit rester vraie malgré les changements internes.

Exemples :

- aucune donnée obligatoire n’est perdue entre l’entrée et la sortie ;
- une demande refusée ne produit pas l’effet réservé à une demande acceptée ;
- une personne non autorisée n’accède pas aux informations protégées ;
- une même opération répétée ne crée pas de doublon involontaire ;
- une sortie annonce clairement si elle est partielle ;
- la source originale reste identifiable ;
- un changement incompatible n’est pas appliqué sans procédure de transition ;
- une erreur ne détruit pas silencieusement un état valide existant.

### Invariants propres au projet

| ID | Invariant | Risque couvert | Preuve ou test |
|---|---|---|---|
| INV-01 | À compléter | À compléter | À compléter |
| INV-02 | À compléter | À compléter | À compléter |

---

## 27. Tests des interfaces

Une interface doit être testée selon sa nature.

### 27.1 Cas minimaux

Pour chaque interface importante, prévoir :

- cas normal ;
- entrée vide ;
- entrée incomplète ;
- entrée invalide ;
- valeur minimale ;
- valeur maximale ;
- doublon ;
- accès non autorisé ;
- dépendance indisponible ;
- délai dépassé ;
- interruption ;
- reprise ;
- ancienne version ;
- nouvelle version ;
- volume inhabituel ;
- résultat partiel.

### 27.2 Tests humains

Pour une interface humaine ou utilisateur :

- une personne comprend-elle ce qu’elle doit faire ?
- sait-elle quelles informations fournir ?
- reconnaît-elle une réussite ?
- comprend-elle une erreur ?
- peut-elle corriger ?
- existe-t-il une alternative accessible ?
- le vocabulaire est-il adapté ?

### 27.3 Tests contractuels

Les tests contractuels vérifient qu’une partie respecte le contrat sans dépendre des détails internes de l’autre.

Ils sont particulièrement utiles pour :

- API ;
- imports ;
- exports ;
- schémas de données ;
- plugins ;
- fournisseurs externes ;
- procédures entre équipes.

Voir `15_TESTS_0.md` et `16_QUALITY_GATE_0.md`.

---

## 28. Preuves et traçabilité

Selon la criticité, conserver :

- version du contrat ;
- décision d’approbation ;
- résultats de tests ;
- exemples d’échanges ;
- journaux d’erreur ;
- historique des changements ;
- incidents connus ;
- dates de mise en service et de retrait ;
- responsables ;
- dérogations.

La traçabilité doit rester proportionnée et ne pas devenir une collecte excessive de données.

---

## 29. Gouvernance des interfaces

### 29.1 Propriétaire

Chaque interface importante possède un propriétaire fonctionnel ou technique.

Le propriétaire :

- arbitre les évolutions ;
- consulte les parties concernées ;
- veille à la documentation ;
- approuve ou fait approuver les changements ;
- organise la transition ;
- suit les incidents.

### 29.2 Modification

Une modification significative doit répondre à ces questions :

1. Quel problème résout-elle ?
2. Qui est concerné ?
3. Est-elle compatible ?
4. Quelles données ou responsabilités changent ?
5. Quels tests sont nécessaires ?
6. Une migration est-elle requise ?
7. Peut-on revenir en arrière ?
8. Quelle documentation doit être mise à jour ?

### 29.3 Décision

Un changement structurant peut nécessiter une décision formelle dans `19_ARCHITECTURE_DECISIONS_0.md` ou dans le registre de décisions du projet.

Voir également `35_GOUVERNANCE_0.md`.

---

## 30. Anti-modèles à éviter

### 30.1 Interface implicite

Deux parties échangent selon des habitudes non documentées.

**Risque :** rupture lors d’un changement de personne ou d’outil.

### 30.2 Accès direct aux données internes

Une partie modifie directement les données privées d’une autre.

**Risque :** incohérence, dépendance forte, sécurité insuffisante.

### 30.3 Succès silencieusement partiel

L’interface annonce « OK » alors qu’une partie du traitement a échoué.

**Risque :** décisions basées sur un résultat incomplet.

### 30.4 Formats ambigus

Dates, unités ou identifiants ne sont pas définis.

**Risque :** interprétations divergentes.

### 30.5 Erreur sans solution

Le message indique uniquement « Une erreur est survenue ».

**Risque :** impossibilité de corriger ou d’aider.

### 30.6 Rupture sans transition

Une interface est modifiée ou supprimée sans prévenir ses utilisateurs.

**Risque :** interruption de service ou perte de données.

### 30.7 Double source d’autorité

Deux systèmes peuvent modifier la même information sans règle de priorité.

**Risque :** conflits permanents et données non fiables.

### 30.8 Dépendance externe sans sortie

Le projet ne peut ni exporter ses données ni remplacer le fournisseur.

**Risque :** enfermement, coût ou arrêt du projet.

### 30.9 Interface universelle géante

Une seule interface permet tout à tout le monde.

**Risque :** complexité, droits excessifs, erreurs difficiles à isoler.

### 30.10 Validation uniquement visuelle

Le projet suppose qu’un écran correct garantit un échange correct.

**Risque :** erreurs de données ou de traitement invisibles.

---

## 31. Critères d’acceptation

Une interface importante peut être considérée comme prête lorsque :

- son objectif est clair ;
- les parties sont identifiées ;
- les responsabilités sont attribuées ;
- les entrées et sorties sont définies ;
- les formats sont non ambigus ;
- les validations sont connues ;
- les erreurs principales sont traitées ;
- les droits sont adaptés ;
- les données sensibles sont protégées ;
- les délais et limites sont connus ;
- les dépendances sont identifiées ;
- la compatibilité est précisée ;
- les cas critiques sont testés ;
- la documentation est accessible ;
- une transition existe pour les changements incompatibles ;
- les preuves nécessaires sont conservées ;
- la porte qualité correspondante est franchie.

Une interface ne doit pas être déclarée prête uniquement parce qu’elle fonctionne dans un cas idéal.

---

## 32. Checklist de création

- [ ] Les deux parties de l’interface sont identifiées.
- [ ] L’objectif est formulé en une phrase.
- [ ] Le responsable est nommé.
- [ ] Les entrées obligatoires sont définies.
- [ ] Les sorties sont définies.
- [ ] Les formats, unités et dates sont non ambigus.
- [ ] Les validations sont prévues.
- [ ] Les erreurs principales sont traitées.
- [ ] Les accès sont limités au nécessaire.
- [ ] Les données sensibles sont identifiées.
- [ ] Les délais et volumes sont précisés.
- [ ] Les dépendances externes sont connues.
- [ ] Les tests sont prévus.
- [ ] La documentation liée est référencée.
- [ ] La procédure d’évolution est définie.

---

## 33. Checklist avant modification

- [ ] Le besoin de modification est documenté.
- [ ] Les utilisateurs et dépendances sont identifiés.
- [ ] La compatibilité a été évaluée.
- [ ] Les impacts sur les données ont été évalués.
- [ ] Les impacts sur la sécurité ont été évalués.
- [ ] Les coûts et délais sont connus.
- [ ] Les tests ont été adaptés.
- [ ] La migration est préparée.
- [ ] Le retour arrière est possible ou le risque est accepté.
- [ ] Les personnes concernées seront informées.
- [ ] La documentation sera mise à jour.
- [ ] La décision requise a été obtenue.

---

## 34. Checklist avant retrait

- [ ] Les usages réels ont été recherchés.
- [ ] Une solution de remplacement existe ou l’arrêt est assumé.
- [ ] Une date de fin a été communiquée.
- [ ] Les données ont été exportées ou traitées.
- [ ] Les accès et secrets seront révoqués.
- [ ] Les dépendances seront retirées.
- [ ] Les documents seront mis à jour.
- [ ] Les obligations de conservation sont respectées.
- [ ] Les utilisateurs savent à qui s’adresser.
- [ ] La décision de retrait est tracée.

---

## 35. Tableau de suivi

| ID | Interface | Responsable | Version | Dernier contrôle | Prochain contrôle | État | Action |
|---|---|---|---|---|---|---|---|
| INT-001 | À compléter | À compléter | À compléter | À compléter | À compléter | À définir | À compléter |

États possibles :

- proposée ;
- en conception ;
- en test ;
- active ;
- active avec réserve ;
- à modifier ;
- dépréciée ;
- retirée.

---

## 36. Adaptation selon la taille du projet

### Petit projet

Un tableau unique peut suffire, avec :

- les parties ;
- les entrées ;
- les sorties ;
- les responsabilités ;
- les erreurs principales.

### Projet intermédiaire

Prévoir :

- matrice des interfaces ;
- fiches pour les interfaces importantes ;
- tests ;
- versionnement ;
- suivi des dépendances.

### Projet complexe ou sensible

Prévoir en plus :

- propriétaire par interface ;
- contrats formels ;
- schémas ;
- surveillance ;
- engagements de service ;
- analyse de sécurité ;
- procédures de migration ;
- tests contractuels automatiques ou contrôles équivalents ;
- plan de continuité ;
- audits périodiques.

---

## 37. Exemple condensé non technique

### Interface : demande de remboursement

| Élément | Définition |
|---|---|
| Partie A | Demandeur |
| Partie B | Service financier |
| Entrées | Identité, référence, motif, preuve d’achat |
| Sortie | Acceptation, demande de complément ou refus motivé |
| Délai | À définir |
| Validation | Référence existante, montant cohérent, droit du demandeur |
| Erreur | Information manquante → demande de complément |
| Sécurité | Accès réservé aux personnes autorisées |
| Trace | Date, décision, responsable, montant |
| Recours | Canal et délai à définir |

---

## 38. Exemple condensé technique

### Interface : import d’un fichier

| Élément | Définition |
|---|---|
| Entrée | Fichier conforme au format documenté |
| Validation | Extension, structure, encodage, taille, contenu |
| Sortie | Nombre d’éléments acceptés, refusés et motifs |
| Doublons | Règle explicite selon identifiant stable |
| Erreur | Aucun écrasement silencieux |
| Sécurité | Fichier traité comme non fiable |
| Trace | Identifiant d’import, date, version, résultat |
| Reprise | Possibilité de corriger puis relancer |

Ces exemples servent uniquement de structure et doivent être adaptés.

---

## 39. Questions de contrôle

Avant de valider ce document, répondre aux questions suivantes :

1. Quelles sont les frontières les plus importantes du projet ?
2. Quelles interfaces existent sans être documentées ?
3. Quelles informations passent entre plusieurs sources ?
4. Où existe-t-il un risque de double responsabilité ?
5. Où existe-t-il une dépendance à une seule personne ou à un seul fournisseur ?
6. Quelles interfaces peuvent provoquer une perte financière, juridique ou humaine ?
7. Quelles interfaces manipulent des données sensibles ?
8. Quelles interfaces n’ont pas de solution de secours ?
9. Quelles interfaces seraient cassées par un changement de format ou de version ?
10. Les utilisateurs comprennent-ils les résultats et les erreurs ?
11. Les personnes concernées peuvent-elles contester ou corriger une information ?
12. La fin de chaque interface est-elle prévue ?

---

## 40. Références internes

À adapter selon les documents réellement présents dans le projet :

- `03_RESULTAT_ATTENDU_0.md`
- `04_ARCHITECTURE_0.md`
- `05_MODELES_DE_DONNEES_0.md`
- `07_EXTENSIONS_ET_PLUGINS_0.md`
- `11_SYNCHRONISATION_0.md`
- `12_SECURITY_0.md`
- `15_TESTS_0.md`
- `16_QUALITY_GATE_0.md`
- `17_CONVENTIONS_DE_CODAGE_0.md`
- `19_ARCHITECTURE_DECISIONS_0.md`
- `35_GOUVERNANCE_0.md`
- `37_CONTENUS_SENSIBLES_0.md`
- `38_DROITS_DES_PERSONNES_0.md`
- `39_PLAN_DE_CESSATION_0.md`

---

## 41. Règle finale

> Une interface réussie ne se contente pas de permettre un échange : elle rend cet échange compréhensible, sûr, vérifiable, modifiable et réversible lorsque cela est possible.

Toute interface critique non documentée doit être considérée comme une dette ou un risque du projet.
