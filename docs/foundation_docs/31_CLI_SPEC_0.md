# 31_CLI_SPEC

> Statut : modèle universel à adapter  
> Source d’autorité : contrat public de l’interface en ligne de commande  
> Applicabilité : uniquement si le projet propose une CLI, des scripts opérateur ou des commandes automatisables

## 1. Objectif

Ce document définit le contrat public d’une **interface en ligne de commande**
(Command-Line Interface, CLI).

Il précise notamment :

- la forme générale des commandes ;
- les commandes, sous-commandes, arguments et options ;
- les entrées acceptées ;
- les sorties produites ;
- les codes de sortie ;
- les messages destinés aux personnes et aux machines ;
- les confirmations avant action sensible ;
- le comportement en mode simulation ;
- les garanties de compatibilité ;
- les règles de sécurité, d’accessibilité et d’automatisation.

Une CLI bien spécifiée permet à une personne, un script, un service ou une
chaîne d’intégration de piloter le projet de manière prévisible.

## 2. Principe directeur

> Une commande publique est un contrat : son nom, ses paramètres, ses sorties et
> ses effets ne doivent pas changer silencieusement.

La CLI doit rendre explicites :

1. **ce qu’elle va faire** ;
2. **sur quelles ressources** ;
3. **avec quelles conséquences** ;
4. **où trouver le résultat** ;
5. **comment savoir si l’opération a réussi** ;
6. **comment revenir en arrière lorsque cela est possible**.

## 3. Périmètre

Ce document couvre l’interface entre :

- une personne et un programme ;
- un script et un programme ;
- une chaîne d’intégration et un programme ;
- un système d’exploitation et un outil du projet.

Il ne remplace pas :

- l’architecture interne du projet (`04_ARCHITECTURE_0.md`) ;
- les contrats entre composants (`18_INTERFACES_0.md`) ;
- les règles de sécurité (`12_SECURITY_0.md`) ;
- les conventions de code (`17_CONVENTIONS_DE_CODAGE_0.md`) ;
- les exigences de reproductibilité (`30_DETERMINISME_0.md`) ;
- les règles de journalisation (`28_LOG_SPEC_0.md`).

## 4. Quand ce document est-il nécessaire ?

Ce fichier doit être adapté lorsqu’au moins une des situations suivantes existe :

- le projet fournit un exécutable utilisable dans un terminal ;
- des scripts doivent être appelés par d’autres scripts ;
- des opérations d’administration sont réalisées en ligne de commande ;
- une CI/CD exécute des commandes du projet ;
- des imports, exports, migrations, sauvegardes ou contrôles sont automatisés ;
- une interface graphique s’appuie elle-même sur des commandes internes stables.

Si le projet ne possède aucune CLI, le document peut être conservé avec le
statut **non applicable**, accompagné d’une justification courte.

## 5. Informations générales à compléter

| Élément | Valeur |
|---|---|
| Nom de la commande principale | `[nom-commande]` |
| Description courte | `[à compléter]` |
| Version minimale | `[à compléter]` |
| Systèmes pris en charge | `[Windows / macOS / Linux / autre]` |
| Méthode d’installation | `[à compléter]` |
| Responsable du contrat CLI | `[rôle ou personne]` |
| Documentation utilisateur | `[chemin ou URL]` |
| Canal de support | `[à compléter]` |
| Licence | `[à compléter]` |

## 6. Forme générale

Modèle recommandé :

```text
<commande> <sous-commande> [arguments] [options]
```

Exemple générique :

```text
projet analyser ./dossier --format json --output ./resultats
```

La syntaxe exacte doit rester cohérente entre toutes les commandes.

### 6.1 Ordre recommandé

1. commande principale ;
2. sous-commande ;
3. arguments positionnels obligatoires ;
4. options spécifiques ;
5. options globales.

### 6.2 Règles de nommage

Les noms doivent être :

- courts mais explicites ;
- écrits dans une langue définie pour le projet ;
- cohérents entre eux ;
- sans synonymes inutiles ;
- stables dans le temps.

Exemples cohérents :

```text
projet init
projet check
projet build
projet export
projet config show
projet config set
```

Exemples à éviter :

```text
projet create
projet fabrication
projet do-export-now
```

lorsque ces variantes mélangent les langues ou les styles sans raison.

## 7. Commandes et sous-commandes

Chaque commande publique doit être décrite dans un tableau.

| Commande | Finalité | Entrées | Sorties | Effet de bord | Risque |
|---|---|---|---|---|---|
| `[commande]` | `[but]` | `[arguments]` | `[résultat]` | `[oui/non]` | `[faible/moyen/élevé]` |

Pour chaque commande, documenter :

- son objectif ;
- les prérequis ;
- les arguments obligatoires ;
- les options ;
- les valeurs par défaut ;
- les fichiers ou ressources lus ;
- les fichiers ou ressources écrits ;
- les effets sur des systèmes externes ;
- les erreurs possibles ;
- les codes de sortie ;
- au moins un exemple nominal ;
- au moins un exemple d’erreur ;
- la possibilité ou non de recommencer sans danger.

## 8. Fiche type d’une commande

### 8.1 Nom

```text
<commande> <sous-commande>
```

### 8.2 Objectif

`[Décrire en une phrase ce que fait la commande.]`

### 8.3 Syntaxe

```text
<commande> <sous-commande> <argument> [options]
```

### 8.4 Arguments

| Argument | Obligatoire | Type | Description | Validation |
|---|---:|---|---|---|
| `[nom]` | oui/non | chemin/texte/nombre/date/etc. | `[description]` | `[règle]` |

### 8.5 Options

| Option | Forme courte | Valeur | Défaut | Description |
|---|---|---|---|---|
| `--output` | `-o` | chemin | `[défaut]` | Destination du résultat |

### 8.6 Effets

- Ressources lues : `[à compléter]`
- Ressources créées : `[à compléter]`
- Ressources modifiées : `[à compléter]`
- Ressources supprimées : `[à compléter]`
- Appels externes : `[à compléter]`

### 8.7 Résultat attendu

`[Décrire le résultat observable et vérifiable.]`

### 8.8 Codes de sortie

| Code | Signification |
|---:|---|
| `0` | réussite |
| `[n]` | `[signification]` |

### 8.9 Exemples

```text
[commande valide]
```

```text
[commande avec erreur volontaire]
```

## 9. Arguments positionnels

Un argument positionnel est réservé aux informations :

- essentielles ;
- évidentes ;
- peu nombreuses ;
- utilisées dans presque tous les appels.

Éviter plus de deux ou trois arguments positionnels. Au-delà, préférer des
options nommées.

Mauvais exemple :

```text
outil export source destination format compression langue profil
```

Exemple préférable :

```text
outil export source --output destination --format pdf --lang fr
```

## 10. Options

### 10.1 Options longues

Les options longues utilisent une forme explicite :

```text
--output
--format
--config
--verbose
```

### 10.2 Options courtes

Les options courtes sont facultatives. Elles doivent être réservées aux options
fréquentes et non ambiguës :

```text
-o
-v
-h
```

Une même lettre ne doit pas changer de sens d’une commande à l’autre sans motif
fort documenté.

### 10.3 Valeurs booléennes

Préférer :

```text
--verbose
--no-color
--force
```

Éviter les formes ambiguës comme :

```text
--verbose=true
--color=0
```

sauf lorsqu’elles sont nécessaires à l’automatisation ou à la compatibilité.

### 10.4 Valeurs par défaut

Toute valeur par défaut doit être :

- documentée dans l’aide ;
- sûre ;
- prévisible ;
- identique entre documentation et comportement réel.

Une valeur par défaut ne doit pas provoquer silencieusement une suppression,
une publication ou une opération irréversible.

## 11. Options globales recommandées

Selon les besoins du projet :

| Option | Finalité |
|---|---|
| `--help`, `-h` | afficher l’aide |
| `--version` | afficher la version |
| `--config <fichier>` | utiliser une configuration donnée |
| `--output <chemin>` | choisir la destination |
| `--format <format>` | choisir le format de sortie |
| `--quiet`, `-q` | limiter les messages non essentiels |
| `--verbose`, `-v` | augmenter le niveau de détail |
| `--debug` | fournir les informations techniques de diagnostic |
| `--no-color` | désactiver les couleurs |
| `--non-interactive` | interdire toute question interactive |
| `--dry-run` | simuler sans appliquer |
| `--force` | confirmer explicitement une action risquée |

Ces options ne sont pas obligatoires. Seules celles réellement prises en charge
doivent apparaître dans l’aide.

## 12. Aide intégrée

Chaque commande publique doit proposer une aide accessible sans documentation
externe.

```text
<commande> --help
<commande> <sous-commande> --help
```

L’aide doit inclure :

- un résumé ;
- la syntaxe ;
- les arguments ;
- les options et défauts ;
- les effets importants ;
- au moins un exemple ;
- un lien ou chemin vers la documentation complète.

Une erreur de syntaxe doit afficher un message court et indiquer comment obtenir
l’aide, sans déverser inutilement toute la documentation.

## 13. Sortie standard et sortie d’erreur

### 13.1 Sortie standard (`stdout`)

Elle contient le résultat normal de la commande ou les informations prévues pour
être exploitées.

### 13.2 Sortie d’erreur (`stderr`)

Elle contient :

- les erreurs ;
- les avertissements ;
- les diagnostics ;
- les messages de progression non destinés à être redirigés comme résultat.

Cette séparation permet :

```text
commande > resultat.json
```

sans mélanger le résultat avec les messages de diagnostic.

## 14. Sorties destinées aux personnes et aux machines

Une CLI peut fournir deux modes complémentaires.

### 14.1 Mode humain

- texte lisible ;
- titres et résumés ;
- unités compréhensibles ;
- messages d’erreur actionnables ;
- couleurs uniquement comme aide secondaire.

### 14.2 Mode machine

Formats possibles :

- JSON ;
- JSON Lines ;
- CSV ;
- XML ;
- valeurs tabulées ;
- format propre documenté.

Le format machine doit être :

- stable ;
- versionné si nécessaire ;
- exempt de messages décoratifs ;
- documenté ;
- testable.

Exemple :

```text
outil check --format json
```

## 15. Couleurs, symboles et accessibilité

Une information ne doit jamais dépendre uniquement :

- d’une couleur ;
- d’un pictogramme ;
- d’une animation ;
- d’une mise en forme du terminal.

Prévoir `--no-color` ou respecter les conventions de l’environnement lorsque des
couleurs sont utilisées.

Les messages doivent rester compréhensibles :

- dans un terminal monochrome ;
- avec un lecteur d’écran ;
- dans un fichier redirigé ;
- dans les journaux d’une CI.

## 16. Mode interactif et non interactif

La CLI doit préciser si elle peut poser des questions.

### 16.1 Mode interactif

Autorisé pour :

- choisir entre plusieurs options ;
- confirmer une action sensible ;
- compléter une configuration initiale.

### 16.2 Mode non interactif

Nécessaire pour :

- les scripts ;
- la CI/CD ;
- les tâches planifiées ;
- les environnements sans terminal humain.

Une commande lancée avec `--non-interactive` doit :

- ne poser aucune question ;
- échouer clairement si une information manque ;
- ne jamais choisir silencieusement une option dangereuse.

## 17. Confirmation des actions sensibles

Une confirmation explicite est requise avant :

- suppression ;
- écrasement ;
- publication ;
- envoi externe ;
- migration irréversible ;
- modification massive ;
- action sur un environnement de production ;
- manipulation de données personnelles ou sensibles.

Exemple de confirmation humaine :

```text
Cette opération supprimera 142 éléments dans l’environnement production.
Saisissez « SUPPRIMER » pour continuer :
```

Pour l’automatisation, une option dédiée peut exister :

```text
--confirm-delete
```

ou, à défaut :

```text
--force
```

La portée exacte de `--force` doit être documentée. Elle ne doit jamais désactiver
toutes les protections sans distinction.

## 18. Mode simulation (`--dry-run`)

Lorsqu’une commande peut créer, modifier, supprimer, publier ou envoyer des
données, un mode simulation est fortement recommandé.

Le mode simulation doit :

- analyser les entrées ;
- vérifier les préconditions ;
- afficher les actions prévues ;
- signaler les erreurs détectables ;
- ne produire aucun effet externe durable ;
- ne pas modifier les ressources ciblées.

Il doit préciser clairement ce qui n’a pas pu être simulé.

Exemple :

```text
outil migrate --dry-run
```

Une simulation ne doit pas être présentée comme une garantie absolue lorsque
l’environnement peut changer entre la simulation et l’exécution réelle.

## 19. Idempotence et répétition

Pour chaque commande, indiquer si elle est :

- **idempotente** : la répéter produit le même état final ;
- **répétable avec doublons** ;
- **non répétable** ;
- **irréversible**.

| Commande | Répétable | Idempotente | Risque de doublon | Retour arrière |
|---|---:|---:|---:|---|
| `[commande]` | oui/non | oui/non | oui/non | `[procédure]` |

Une commande non idempotente doit fournir une protection contre les doubles
exécutions accidentelles lorsque cela est pertinent.

## 20. Codes de sortie

### 20.1 Règle générale

- `0` signifie que la commande a atteint le résultat attendu ;
- toute autre valeur signale un état distinct documenté.

### 20.2 Modèle générique

| Code | Catégorie | Signification |
|---:|---|---|
| `0` | succès | opération terminée comme prévu |
| `1` | erreur générale | échec non classé plus précisément |
| `2` | usage | syntaxe, option ou argument invalide |
| `3` | configuration | configuration absente ou incorrecte |
| `4` | entrée | ressource d’entrée absente ou invalide |
| `5` | autorisation | accès ou permission insuffisante |
| `6` | conflit | état incompatible ou ressource déjà existante |
| `7` | dépendance | service ou composant externe indisponible |
| `8` | validation | résultat produit mais critères bloquants non satisfaits |
| `9` | interruption | opération annulée ou interrompue proprement |

Ce tableau est un modèle, pas une obligation. Le projet peut définir d’autres
codes, mais un code ne doit pas changer de sens selon la commande.

### 20.3 Succès avec avertissements

Le projet doit décider si un résultat avec avertissements :

- retourne `0` ;
- retourne un code dédié ;
- est configurable.

Cette règle doit être identique dans la documentation, les tests et la CI.

## 21. Messages d’erreur

Un bon message d’erreur indique :

1. ce qui a échoué ;
2. la ressource concernée ;
3. la cause connue ou probable ;
4. ce que la personne peut faire ;
5. un identifiant d’erreur lorsque le support en a besoin.

Exemple préférable :

```text
Erreur E-CONFIG-003 : le fichier « projet.yml » est introuvable.
Chemin recherché : /chemin/projet.yml
Utilisez --config <fichier> ou lancez « outil init ».
```

À éviter :

```text
Erreur.
```

ou une trace technique complète affichée par défaut.

## 22. Avertissements

Un avertissement signale une situation :

- inhabituelle ;
- potentiellement risquée ;
- dépréciée ;
- partiellement traitée ;
- non bloquante selon les règles actuelles.

Un avertissement ne doit pas masquer un échec réel.

Les avertissements répétitifs doivent être regroupés ou résumés lorsque leur
volume nuit à la compréhension.

## 23. Progression et opérations longues

Pour une commande longue, fournir au moins un des éléments suivants :

- étape en cours ;
- compteur ;
- pourcentage ;
- estimation prudente ;
- journal consultable ;
- mode silencieux pour l’automatisation.

La progression doit être envoyée sur le bon canal et ne pas corrompre une sortie
machine.

La commande doit gérer proprement une interruption clavier lorsque cela est
possible.

## 24. Configuration

L’ordre de priorité doit être documenté, par exemple :

1. arguments de la commande ;
2. variables d’environnement ;
3. fichier de configuration local ;
4. fichier utilisateur ;
5. configuration système ;
6. valeurs par défaut.

Le projet doit préciser :

- les emplacements recherchés ;
- le format ;
- la validation ;
- les clés obligatoires ;
- les secrets interdits dans les fichiers publics ;
- la commande permettant d’afficher la configuration effective sans révéler les
  secrets.

## 25. Variables d’environnement

Chaque variable publique doit être documentée :

| Variable | Finalité | Obligatoire | Valeur par défaut | Sensible |
|---|---|---:|---|---:|
| `[NOM_VARIABLE]` | `[description]` | oui/non | `[défaut]` | oui/non |

Les noms doivent être préfixés lorsque cela évite les collisions.

Les secrets ne doivent pas apparaître dans :

- les messages ;
- l’historique du terminal ;
- les logs ;
- les rapports d’erreur ;
- les sorties de diagnostic.

## 26. Chemins et fichiers

La CLI doit documenter :

- les chemins relatifs et absolus ;
- le répertoire de travail ;
- la création automatique des dossiers ;
- l’écrasement de fichiers ;
- le comportement face aux liens symboliques ;
- les caractères spéciaux et encodages ;
- les différences entre systèmes d’exploitation ;
- les limites de taille ;
- les permissions créées.

Une commande ne doit pas écrire dans un emplacement inattendu sans l’indiquer.

## 27. Entrées standard et pipelines

Lorsque cela apporte une valeur réelle, la CLI peut accepter l’entrée standard :

```text
cat fichier.txt | outil analyser -
```

Le symbole ou mécanisme utilisé doit être documenté.

La CLI doit préciser si elle prend en charge :

- les flux binaires ;
- l’UTF-8 ;
- plusieurs documents ;
- des entrées très volumineuses ;
- les flux non seekables.

## 28. Sécurité

La CLI doit appliquer les principes de sécurité du projet.

Points minimaux :

- validation stricte des entrées ;
- prévention des injections de commandes ;
- limitation des chemins traversant hors périmètre ;
- masquage des secrets ;
- permissions minimales ;
- confirmation des actions sensibles ;
- journalisation appropriée ;
- absence de téléchargement ou d’exécution implicite non signalée ;
- contrôle des archives et fichiers externes ;
- protection contre les volumes excessifs.

Une option comme `--insecure` doit être évitée. Si elle existe, sa portée, son
risque et son usage exceptionnel doivent être très clairement documentés.

## 29. Données personnelles et sensibles

Une commande manipulant des données personnelles doit préciser :

- les catégories utilisées ;
- la finalité ;
- les sorties produites ;
- les lieux de stockage ;
- la durée de conservation ;
- les journaux générés ;
- les accès requis ;
- les mécanismes de suppression ou d’anonymisation.

Les données sensibles ne doivent pas être affichées par défaut dans le terminal.

## 30. Réseau et services externes

Une commande qui accède au réseau doit l’indiquer.

Documenter :

- les services contactés ;
- les données envoyées ;
- les délais d’attente ;
- les nouvelles tentatives ;
- le fonctionnement hors ligne ;
- les certificats et proxys ;
- les limitations de débit ;
- les conséquences d’un service indisponible.

Un mode hors ligne peut être prévu :

```text
--offline
```

## 31. Journalisation

La CLI doit suivre `28_LOG_SPEC_0.md`.

Préciser :

- où se trouvent les logs ;
- ce qui est journalisé ;
- le niveau par défaut ;
- les options `--verbose` et `--debug` ;
- la rotation et la conservation ;
- le masquage des secrets ;
- l’identifiant de corrélation d’une exécution si nécessaire.

La sortie console et les logs persistants ne sont pas obligatoirement identiques.

## 32. Déterminisme et reproductibilité

Lorsqu’une commande promet un résultat reproductible, elle doit respecter
`30_DETERMINISME_0.md`.

Documenter notamment :

- les sources de variation ;
- l’ordre des éléments ;
- les dates intégrées ;
- les versions des dépendances ;
- les valeurs aléatoires ;
- les appels externes ;
- les paramètres nécessaires pour reproduire le résultat.

## 33. Compatibilité et versionnement

Le contrat CLI comprend :

- les noms de commandes ;
- les options ;
- les valeurs par défaut ;
- les codes de sortie ;
- les formats machine ;
- les effets observables.

Toute rupture doit :

- être annoncée ;
- être inscrite au changelog ;
- proposer une migration ;
- respecter une période de dépréciation lorsque possible ;
- indiquer la première version concernée.

## 34. Dépréciation

Une commande ou option dépréciée doit :

- continuer à fonctionner pendant une période définie si possible ;
- afficher un avertissement clair ;
- proposer le remplacement ;
- indiquer la date ou version prévue de suppression ;
- être documentée dans `27_CHANGELOG_SPEC_0.md`.

Exemple :

```text
L’option --old-format est dépréciée depuis la version 3.2.
Utilisez --format legacy. Suppression prévue en version 4.0.
```

## 35. Plateformes et environnement

Documenter :

- les systèmes d’exploitation pris en charge ;
- les architectures matérielles ;
- les shells testés ;
- les encodages ;
- les séparateurs de chemins ;
- les prérequis ;
- les différences connues.

Une commande doit éviter de dépendre d’un comportement spécifique à un shell sans
le signaler.

## 36. Installation et mise à jour

La documentation doit indiquer :

- comment installer ;
- comment vérifier la version ;
- comment mettre à jour ;
- comment revenir à une version précédente ;
- comment désinstaller ;
- quels fichiers restent après désinstallation.

Une mise à jour automatique ne doit pas être imposée silencieusement.

## 37. Exemples d’usage

Prévoir des exemples couvrant :

- le premier usage ;
- le cas nominal ;
- une configuration personnalisée ;
- une sortie machine ;
- une simulation ;
- une erreur fréquente ;
- une action sensible ;
- une utilisation dans un script ou une CI.

Les exemples doivent être testés ou vérifiés régulièrement.

## 38. Tests du contrat CLI

Les tests doivent couvrir au minimum :

- `--help` ;
- `--version` ;
- une commande nominale ;
- les arguments manquants ;
- une option inconnue ;
- une entrée absente ;
- une permission refusée ;
- les codes de sortie ;
- `stdout` et `stderr` ;
- le format machine ;
- le mode non interactif ;
- le mode simulation ;
- l’interruption ;
- les chemins avec espaces et caractères non ASCII ;
- la compatibilité sur les plateformes promises ;
- l’absence de secrets dans les sorties.

Les tests d’acceptation doivent vérifier le comportement public, pas seulement les
fonctions internes.

## 39. Documentation générée

Lorsque l’aide ou la documentation est générée automatiquement :

- la source d’autorité doit être identifiée ;
- la génération doit être reproductible ;
- les divergences entre code et documentation doivent être détectées ;
- les fichiers générés doivent être marqués comme tels ;
- la procédure de mise à jour doit être documentée.

## 40. Intégration continue

Une CI utilisant la CLI doit :

- épingler ou enregistrer la version ;
- utiliser le mode non interactif ;
- interpréter les codes de sortie ;
- conserver les artefacts utiles ;
- masquer les secrets ;
- limiter les droits ;
- distinguer avertissements et échecs ;
- rendre les logs accessibles sans exposer de données sensibles.

## 41. Commandes d’administration

Les commandes d’administration doivent être séparées ou clairement identifiées.

Elles peuvent nécessiter :

- une authentification ;
- un rôle spécifique ;
- une confirmation renforcée ;
- un journal d’audit ;
- une limitation à certains environnements ;
- une simulation préalable ;
- une procédure de retour arrière.

## 42. Environnements

Si le projet distingue développement, test, préproduction et production, la cible
doit être explicite.

Exemple :

```text
outil deploy --environment production
```

La production ne doit pas être la cible implicite d’une commande risquée.

Le terminal doit afficher la cible avant confirmation.

## 43. Sauvegardes, migrations et suppressions

Pour ces opérations, documenter obligatoirement :

- les préconditions ;
- la sauvegarde requise ;
- l’espace nécessaire ;
- les verrous ;
- la durée approximative ou les facteurs de durée ;
- les conséquences d’une interruption ;
- la reprise ;
- le retour arrière ;
- la vérification finale.

## 44. Commandes assistées par IA

Une commande utilisant une IA doit respecter `20_CHARTE_IA_0.md`.

Elle doit préciser :

- le fournisseur et le modèle lorsque pertinent ;
- les données transmises ;
- les coûts éventuels ;
- les limites ;
- le caractère probabiliste ;
- les validations humaines requises ;
- les actions qu’elle peut effectuer ;
- les mécanismes d’arrêt et de refus.

Un résultat IA ne doit pas être présenté comme certain uniquement parce qu’il est
produit par une commande automatisée.

## 45. Localisation et langue

Le projet doit décider :

- la langue des commandes ;
- la langue de l’aide ;
- la langue des messages ;
- la langue des formats machine ;
- le traitement des dates, nombres et unités.

Les formats machine doivent rester stables indépendamment de la langue de
l’interface, sauf spécification contraire.

## 46. Politique de télémétrie

Si la CLI collecte des données d’usage ou de diagnostic, documenter :

- les données collectées ;
- la finalité ;
- le destinataire ;
- la durée de conservation ;
- le consentement ou la base applicable ;
- la méthode de désactivation ;
- le comportement hors ligne.

La télémétrie ne doit pas être dissimulée.

Option possible :

```text
--no-telemetry
```

## 47. Cas limites à prévoir

- commande sans argument ;
- option répétée ;
- options contradictoires ;
- chemins vides ou inexistants ;
- fichiers vides ;
- volume très important ;
- espace disque insuffisant ;
- interruption réseau ;
- verrou concurrent ;
- exécution simultanée ;
- horloge incorrecte ;
- encodage invalide ;
- terminal non interactif ;
- largeur de terminal réduite ;
- absence de couleur ;
- droits partiels ;
- configuration ancienne ;
- format de sortie inconnu ;
- interruption pendant une écriture ;
- réponse partielle d’un service externe.

## 48. Critères d’acceptation d’une commande

Une commande est prête lorsque :

- son objectif est clair ;
- sa syntaxe est stable ;
- ses entrées sont validées ;
- ses effets sont documentés ;
- ses valeurs par défaut sont sûres ;
- ses sorties humaine et machine sont cohérentes ;
- ses codes de sortie sont testés ;
- ses erreurs sont actionnables ;
- les secrets sont protégés ;
- le mode non interactif fonctionne si promis ;
- le mode simulation fonctionne si pertinent ;
- les actions sensibles sont confirmées ;
- les cas limites essentiels sont testés ;
- l’aide correspond au comportement réel ;
- les ruptures de compatibilité sont gérées.

## 49. Registre synthétique des commandes

| ID | Commande | Responsable | Risque | Interactive | Dry-run | Format machine | Statut |
|---|---|---|---|---:|---:|---:|---|
| CLI-001 | `[commande]` | `[rôle]` | faible/moyen/élevé | oui/non | oui/non | oui/non | prévu/actif/déprécié/retiré |

## 50. Registre des codes de sortie

| Code | Nom stable | Description | Commandes concernées | Action attendue |
|---:|---|---|---|---|
| `0` | `SUCCESS` | réussite | toutes | aucune |
| `[n]` | `[NOM]` | `[description]` | `[commandes]` | `[action]` |

## 51. Registre des formats de sortie

| Format | Version | Commandes | Schéma | Compatibilité | Statut |
|---|---|---|---|---|---|
| `[json]` | `[v1]` | `[commandes]` | `[chemin]` | `[règle]` | actif |

## 52. Modèle minimal prêt à remplir

```markdown
# Spécification CLI — [Nom du projet]

## Commande principale

`[nom]`

## Installation

[Procédure]

## Forme générale

```text
[nom] <commande> [arguments] [options]
```

## Commandes

| Commande | Objectif | Effets | Code succès |
|---|---|---|---:|
| `[commande]` | `[but]` | `[effets]` | `0` |

## Options globales

| Option | Description |
|---|---|
| `--help` | affiche l’aide |
| `--version` | affiche la version |

## Codes de sortie

| Code | Sens |
|---:|---|
| `0` | réussite |
| `1` | erreur générale |

## Sécurité

[Protections et confirmations]

## Compatibilité

[Règles de versionnement et de dépréciation]
```

## 53. Check-list avant publication d’une CLI

### Contrat

- [ ] Les commandes publiques sont inventoriées.
- [ ] Les arguments et options sont documentés.
- [ ] Les valeurs par défaut sont sûres.
- [ ] Les effets de bord sont visibles.
- [ ] Les codes de sortie sont stables.

### Utilisation

- [ ] `--help` fonctionne partout où il est promis.
- [ ] `--version` renvoie une information exploitable.
- [ ] Les exemples ont été vérifiés.
- [ ] Le mode non interactif fonctionne.
- [ ] Les sorties machine ne contiennent pas de décoration parasite.

### Sécurité

- [ ] Les secrets sont masqués.
- [ ] Les entrées sont validées.
- [ ] Les actions irréversibles demandent confirmation.
- [ ] Les chemins sont contrôlés.
- [ ] Les permissions sont minimales.

### Qualité

- [ ] `stdout` et `stderr` sont correctement séparés.
- [ ] Les messages d’erreur sont actionnables.
- [ ] Les cas limites essentiels sont testés.
- [ ] Les plateformes annoncées sont réellement testées.
- [ ] La documentation correspond à la version livrée.

### Évolution

- [ ] Les changements sont inscrits au changelog.
- [ ] Les dépréciations annoncent un remplacement.
- [ ] Les formats machine sont versionnés si nécessaire.
- [ ] Une procédure de migration existe pour les ruptures.

## 54. Références internes

- `04_ARCHITECTURE_0.md` — structure et responsabilités internes ;
- `09_EXPORTS_0.md` — contrats d’export ;
- `12_SECURITY_0.md` — exigences de sécurité ;
- `15_TESTS_0.md` — stratégie de test ;
- `16_QUALITY_GATE_0.md` — validation avant livraison ;
- `17_CONVENTIONS_DE_CODAGE_0.md` — conventions d’implémentation ;
- `18_INTERFACES_0.md` — contrats entre composants et systèmes ;
- `20_CHARTE_IA_0.md` — usages d’intelligence artificielle ;
- `27_CHANGELOG_SPEC_0.md` — communication des changements ;
- `28_LOG_SPEC_0.md` — journalisation ;
- `30_DETERMINISME_0.md` — reproductibilité.

## 55. Règle finale

La CLI doit rester un moyen explicite et prévisible d’utiliser le projet.

Elle ne doit jamais transformer une commande apparemment anodine en action
irréversible, masquer ses effets, modifier silencieusement son contrat ou obliger
les personnes et les scripts à deviner ce qui s’est réellement passé.
