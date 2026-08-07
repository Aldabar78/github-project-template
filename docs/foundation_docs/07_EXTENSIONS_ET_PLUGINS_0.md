# 07_EXTENSIONS_ET_PLUGINS

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** règles d’intégration des extensions, plugins et composants optionnels

## Objectif

Définir les règles que doit respecter toute extension ajoutée au projet.

Une extension peut être :

* un plugin ;
* un module optionnel ;
* un connecteur ;
* une intégration avec un service externe ;
* un thème ;
* un adaptateur ;
* un fournisseur interchangeable ;
* une commande supplémentaire ;
* un composant matériel ;
* un outil d’import ou d’export ;
* une intelligence artificielle ;
* toute fonctionnalité ajoutée sans appartenir au cœur indispensable du projet.

Ce document doit permettre de vérifier qu’une extension :

* possède une responsabilité claire ;
* respecte l’architecture ;
* ne fragilise pas le cœur du projet ;
* déclare ses dépendances et ses permissions ;
* protège les données ;
* peut être retirée ou remplacée ;
* échoue de manière maîtrisée.

Le catalogue des extensions réellement disponibles doit être documenté dans votre propre `08_EXTENSIONS_DISPONIBLES.md` ou document équivalent. Ce fichier est optionnel et spécifique à chaque projet.

## Périmètre

Ce document définit :

* le rôle général des extensions ;
* leur contrat minimal ;
* les règles de compatibilité ;
* les responsabilités respectives du cœur et de l’extension ;
* les permissions ;
* les dépendances ;
* les flux de données ;
* la gestion des erreurs ;
* les règles d’installation, de mise à jour et de retrait ;
* les critères d’acceptation.

Il ne décrit pas :

* le fonctionnement détaillé de chaque extension ;
* les règles métier du projet ;
* les interfaces techniques complètes ;
* les versions prévues ;
* l’implémentation interne du cœur ;
* le catalogue réel des extensions installées.

## Principe général

Une extension ajoute une capacité au projet sans redéfinir silencieusement son fonctionnement principal.

Elle doit rester :

* identifiable ;
* limitée à sa responsabilité ;
* documentée ;
* contrôlable ;
* remplaçable autant que raisonnablement possible ;
* désactivable lorsqu’elle est déclarée optionnelle ;
* compatible avec la constitution et l’architecture.

Une extension ne devient pas automatiquement une partie du cœur parce qu’elle est utile ou fréquemment employée.

Son intégration au cœur nécessite une décision explicite.

## Cœur et extensions

### Cœur du projet

Le cœur regroupe les capacités indispensables au résultat principal.

Il doit conserver :

* ses règles essentielles ;
* ses modèles principaux ;
* ses responsabilités centrales ;
* ses garanties minimales ;
* son fonctionnement de base.

### Extension

Une extension fournit une capacité complémentaire.

Elle ne doit pas :

* réécrire les principes du projet ;
* contourner les interfaces prévues ;
* introduire une dépendance cachée ;
* accéder à des données sans autorisation ;
* modifier silencieusement le comportement du cœur ;
* devenir indispensable sans décision architecturale ;
* empêcher le projet de fonctionner lorsqu’elle est absente, si elle est déclarée optionnelle.

## Types d’extensions

### Plugin interne

Composant exécuté dans le même environnement que le projet.

Exemples :

* convertisseur ;
* module d’export ;
* thème ;
* règle supplémentaire ;
* prise en charge d’un format.

### Connecteur externe

Composant permettant de communiquer avec un autre système.

Exemples :

* API tierce ;
* service de paiement ;
* messagerie ;
* calendrier ;
* stockage distant ;
* fournisseur d’identité.

### Adaptateur

Composant qui traduit une interface ou un format vers un autre.

Exemples :

* adaptateur de base de données ;
* fournisseur d’envoi de courriels ;
* pilote matériel ;
* connecteur de stockage.

### Extension d’interface

Composant ajoutant ou modifiant une partie de l’expérience utilisateur.

Exemples :

* tableau de bord ;
* panneau d’administration ;
* thème ;
* module d’accessibilité ;
* visualisation.

### Automatisation ou intelligence artificielle

Composant qui analyse, propose, génère ou exécute certaines actions.

Il doit rester soumis aux règles de validation humaine, de transparence et de maîtrise des données définies dans `20_CHARTE_IA_0.md`.

### Extension matérielle

Composant physique ajouté au système.

Exemples :

* capteur ;
* imprimante ;
* lecteur ;
* appareil réseau ;
* périphérique spécialisé.

## Contrat minimal

Toute extension doit déclarer au minimum les informations suivantes.

### Identification

| Élément               | Description                                       |
| --------------------- | ------------------------------------------------- |
| Nom                   | Nom stable de l’extension                         |
| Identifiant           | Identifiant unique                                |
| Version               | Version installée ou requise                      |
| Auteur ou responsable | Personne, organisation ou projet responsable      |
| Statut                | Officielle, communautaire, expérimentale, interne |
| Licence               | Licence applicable                                |
| Documentation         | Emplacement de la documentation                   |

### Responsabilité

L’extension doit préciser :

* ce qu’elle fait ;
* ce qu’elle ne fait pas ;
* quelles entrées elle accepte ;
* quelles sorties elle produit ;
* quels composants elle utilise ;
* quels composants peuvent l’utiliser ;
* si elle modifie des données ;
* si son action nécessite une validation.

### Compatibilité

L’extension doit indiquer :

* les versions du projet compatibles ;
* les plateformes prises en charge ;
* les dépendances nécessaires ;
* les fonctionnalités exigées ;
* les incompatibilités connues ;
* les éventuelles migrations.

### Confidentialité et permissions

L’extension doit déclarer :

* les données consultées ;
* les données modifiées ;
* les données créées ;
* les données supprimées ;
* les données transmises ;
* les destinations des transmissions ;
* l’usage du réseau ;
* l’usage d’une intelligence artificielle ;
* les fichiers ou dossiers accessibles ;
* les permissions système ;
* les secrets nécessaires.

Une extension ne déclarant pas correctement ses accès et ses flux doit être considérée comme incompatible ou non vérifiée.

## Fiche d’extension

Chaque extension peut être documentée selon le modèle suivant.

### `[Nom de l’extension]`

* **Identifiant :** `[identifiant]`
* **Version :** `[version]`
* **Statut :** [officielle / communautaire / expérimentale / interne]
* **Responsable :** [acteur]
* **Licence :** [licence]
* **Rôle :** [responsabilité principale]
* **Obligatoire :** [oui / non]
* **Activée par défaut :** [oui / non]
* **Compatibilité :** [versions ou environnements]
* **Alternative :** [autre solution ou fonctionnement sans extension]

### Entrées

* [entrée]
* [entrée]

### Sorties

* [sortie]
* [sortie]

### Permissions

| Permission           | Nécessaire | Justification |
| -------------------- | ---------: | ------------- |
| Lecture de [donnée]  |  Oui / Non | [raison]      |
| Écriture de [donnée] |  Oui / Non | [raison]      |
| Accès réseau         |  Oui / Non | [raison]      |
| Accès à un secret    |  Oui / Non | [raison]      |
| Exécution externe    |  Oui / Non | [raison]      |

### Flux de données

| Donnée   | Origine   | Destination   | Finalité   | Obligatoire |
| -------- | --------- | ------------- | ---------- | ----------: |
| [Donnée] | [Origine] | [Destination] | [Finalité] |   Oui / Non |

### Dépendances

| Dépendance   | Version   | Licence   | Rôle      | Obligatoire |
| ------------ | --------- | --------- | --------- | ----------: |
| [Dépendance] | [Version] | [Licence] | [Utilité] |   Oui / Non |

### Erreurs possibles

| Erreur   | Conséquence | Comportement attendu |
| -------- | ----------- | -------------------- |
| [Erreur] | [Effet]     | [Traitement]         |

### Désinstallation

Décrire :

* ce qui est supprimé ;
* ce qui est conservé ;
* ce qui doit être exporté ;
* les données devenues inutilisables ;
* les étapes manuelles éventuelles.

## Interface avec le cœur

Une extension doit communiquer avec le projet par une interface identifiée.

Cette interface peut être :

* une API ;
* une fonction ;
* une commande ;
* un événement ;
* un format de fichier ;
* un protocole ;
* une interface matérielle ;
* une procédure humaine ;
* un point d’extension prévu dans l’architecture.

Les détails sont décrits dans `18_INTERFACES_0.md`.

### Règles

* L’extension ne doit pas dépendre de détails internes non garantis.
* Le cœur ne doit pas connaître inutilement l’implémentation de l’extension.
* Les entrées et sorties doivent être validées.
* Les erreurs doivent être converties dans un format compréhensible par le projet.
* Les évolutions incompatibles doivent être versionnées.
* Une interface expérimentale doit être signalée comme telle.

## Découverte et activation

Le projet doit définir comment une extension est :

* découverte ;
* installée ;
* reconnue ;
* vérifiée ;
* activée ;
* configurée ;
* désactivée ;
* mise à jour ;
* supprimée.

### Modes possibles

* déclaration dans un fichier de configuration ;
* installation dans un dossier prévu ;
* registre interne ;
* paquet logiciel ;
* magasin d’extensions ;
* activation manuelle ;
* détection automatique contrôlée.

Une extension détectée ne doit pas nécessairement être activée automatiquement.

## Configuration

La configuration d’une extension doit être :

* identifiable ;
* séparée de celle du cœur lorsque cela est utile ;
* documentée ;
* validée ;
* réversible ;
* dépourvue de secrets publiés en clair.

### Règles

* Une valeur par défaut doit être sûre.
* Une configuration invalide doit produire une erreur claire.
* Une extension ne doit pas modifier silencieusement la configuration globale.
* Les secrets doivent être stockés selon la politique de sécurité.
* Une configuration obsolète doit être migrée ou rejetée explicitement.

## Permissions

Une extension ne doit recevoir que les permissions nécessaires à son rôle.

### Exemples de permissions

* lecture de fichiers ;
* écriture de fichiers ;
* accès à la base de données ;
* accès à certaines tables ou collections ;
* connexion réseau ;
* accès à une API ;
* utilisation d’un microphone ou d’une caméra ;
* lecture de la localisation ;
* accès à des données personnelles ;
* exécution de commandes ;
* accès à un secret.

### Principe du moindre privilège

Une extension ne doit pas recevoir un accès global lorsqu’un accès limité suffit.

Exemple :

```text
Mauvais : accès complet à toute la base de données.
Correct : accès en lecture à la collection nécessaire.
```

## Réseau et services externes

Toute utilisation du réseau doit être déclarée.

L’extension doit préciser :

* les destinations ;
* les protocoles ;
* les données transmises ;
* la fréquence ;
* les raisons ;
* le comportement hors ligne ;
* les délais d’attente ;
* les nouvelles tentatives ;
* les possibilités de désactivation.

Une extension ne doit pas contacter un service externe sans que cela soit prévu et documenté.

## Confidentialité

Une extension doit être classée selon son traitement des données.

### Exemple de classification

* 🟢 **Locale** : aucun transfert externe ;
* 🟡 **Réseau déclaré** : transfert vers un service identifié ;
* 🟠 **Données sensibles ou fournisseur tiers** : contrôle renforcé requis ;
* 🔴 **Risque élevé ou comportement non vérifié** : activation interdite ou validation exceptionnelle nécessaire.

La couleur ou le symbole peut varier selon le projet.

La classification doit être fondée sur des critères documentés.

### Règles

* L’extension ne peut pas masquer sa classification.
* Un avertissement de confidentialité obligatoire ne peut pas être supprimé par l’extension.
* Une modification des flux de données doit entraîner une nouvelle évaluation.
* Une extension locale devenue distante doit être considérée comme modifiée de manière importante.
* Les utilisateurs doivent pouvoir connaître les principales destinations avant l’activation.

## Dépendances

Toutes les dépendances nécessaires doivent être déclarées.

La déclaration doit inclure autant que possible :

* le nom ;
* la version ;
* la licence ;
* la source ;
* le rôle ;
* le caractère obligatoire ou facultatif ;
* les risques connus.

Une dépendance non déclarée constitue une non-conformité.

Les règles détaillées sont définies dans `13_LICENSE_POLICY_0.md` et `14_DEPENDANCES_0.md`.

## Sécurité

Une extension doit être considérée comme une frontière de sécurité potentielle.

Elle doit notamment :

* valider ses entrées ;
* limiter ses sorties ;
* ne pas exécuter arbitrairement un contenu reçu ;
* protéger les secrets ;
* limiter les permissions ;
* gérer les fichiers temporaires ;
* éviter les chemins non autorisés ;
* respecter les limites de taille et de durée ;
* traiter les erreurs sans masquer leur origine ;
* ne pas désactiver les protections du cœur.

Les règles détaillées sont définies dans `12_SECURITY_0.md`.

## Exécution de contenu

Par défaut, une extension ne doit pas exécuter directement le contenu qu’elle reçoit.

Cela concerne notamment :

* scripts ;
* macros ;
* commandes ;
* fichiers exécutables ;
* code embarqué ;
* formules non maîtrisées ;
* documents actifs ;
* contenus téléchargés.

Lorsqu’une extension a précisément pour rôle d’exécuter du code, elle doit prévoir :

* une isolation ;
* des permissions limitées ;
* des limites de temps ;
* des limites de mémoire ;
* une validation ;
* une journalisation ;
* une possibilité d’interruption ;
* un avertissement explicite.

## Gestion des erreurs

L’échec d’une extension ne doit pas provoquer inutilement l’échec complet du projet.

### Une erreur doit préciser

* l’extension concernée ;
* l’opération ;
* la catégorie d’erreur ;
* la conséquence ;
* le caractère bloquant ou non ;
* les informations utiles à la résolution.

### Comportements possibles

* arrêter uniquement l’opération concernée ;
* désactiver temporairement l’extension ;
* utiliser un mode dégradé ;
* proposer une nouvelle tentative ;
* utiliser une alternative ;
* arrêter le projet si la fonction est réellement indispensable.

Une extension ne doit pas :

* avaler silencieusement une erreur ;
* produire un faux résultat de réussite ;
* supprimer des données pour masquer un échec ;
* exposer des secrets dans un message d’erreur.

## Limites de ressources

Le projet peut imposer des limites à une extension :

* durée d’exécution ;
* mémoire ;
* espace disque ;
* volume de données ;
* nombre de requêtes ;
* fréquence d’appel ;
* taille des fichiers ;
* profondeur d’analyse ;
* nombre de nouvelles tentatives.

Le dépassement d’une limite doit produire un résultat explicite.

## Déterminisme

Certaines extensions doivent produire le même résultat pour une même entrée et une même configuration.

Cette exigence doit être précisée extension par extension.

### Extension déterministe

Elle ne doit pas dépendre silencieusement :

* de l’heure ;
* d’un aléa ;
* de l’ordre du système ;
* d’un service variable ;
* d’un modèle d’IA non figé ;
* d’un état externe non déclaré.

### Extension non déterministe

Elle doit signaler :

* la source de variabilité ;
* les paramètres ;
* la version des services ou modèles ;
* les limites de reproductibilité.

Le projet ne doit pas promettre un résultat reproductible lorsqu’il ne l’est pas.

## Données produites

Une extension doit préciser si ses sorties sont :

* des données d’autorité ;
* des propositions ;
* des résultats calculés ;
* des caches ;
* des exports ;
* des journaux ;
* des brouillons ;
* des contenus générés.

Une sortie produite par une intelligence artificielle ne doit pas devenir automatiquement une décision ou une donnée d’autorité.

## Compatibilité et versionnement

Le contrat d’extension doit posséder une version lorsqu’il peut évoluer.

### Exemple

```text
extension_api_version: 1
```

### Règles

* Un changement compatible ne doit pas casser les extensions existantes.
* Un changement incompatible doit être identifié.
* Les versions prises en charge doivent être déclarées.
* Une période de transition peut être prévue.
* Les anciennes interfaces doivent être retirées selon une procédure documentée.
* Une extension incompatible doit être refusée ou isolée.

## Mise à jour

Une mise à jour d’extension doit être évaluée lorsqu’elle modifie :

* les permissions ;
* les données consultées ;
* les destinations réseau ;
* les dépendances ;
* la licence ;
* les formats ;
* les responsabilités ;
* les garanties de sécurité ;
* la compatibilité.

Une mise à jour ne doit pas obtenir silencieusement de nouveaux droits importants.

## Désactivation

Une extension optionnelle doit pouvoir être désactivée.

Le projet doit préciser :

* si un redémarrage est nécessaire ;
* ce qui cesse de fonctionner ;
* ce qui reste disponible ;
* ce qu’il advient des données produites ;
* comment réactiver l’extension.

La désactivation ne doit pas corrompre les données du cœur.

## Désinstallation

La désinstallation doit distinguer :

* le code de l’extension ;
* sa configuration ;
* ses secrets ;
* ses données ;
* ses journaux ;
* ses caches ;
* les données partagées avec le cœur.

Une suppression irréversible doit être précédée d’un avertissement ou d’une sauvegarde adaptée.

## Extensions officielles et tierces

### Extension officielle

Extension maintenue ou validée par le projet.

Cela ne dispense pas de respecter les mêmes règles de sécurité, de dépendances et de confidentialité.

### Extension tierce

Extension développée par un tiers.

Le projet doit préciser :

* le niveau de support ;
* les garanties fournies ;
* les contrôles effectués ;
* la responsabilité de l’installation ;
* les risques éventuels.

Une extension tierce ne doit pas être présentée comme officiellement approuvée sans validation.

## Catalogue

Le catalogue des extensions concrètes doit rester séparé du contrat général.

Il peut contenir :

| Extension   | Rôle   | Statut                              | Compatibilité | Confidentialité   |
| ----------- | ------ | ----------------------------------- | ------------- | ----------------- |
| [Extension] | [Rôle] | Officielle / tierce / expérimentale | [Version]     | 🟢 / 🟡 / 🟠 / 🔴 |

Créez votre propre `08_EXTENSIONS_DISPONIBLES.md` pour documenter le catalogue réel de votre projet.

## Invariants

### E1 — Responsabilité limitée

Chaque extension possède une responsabilité principale identifiable.

### E2 — Interface déclarée

Toute extension utilise un point d’intégration documenté.

### E3 — Permissions minimales

Une extension ne reçoit que les accès nécessaires à sa fonction.

### E4 — Dépendances déclarées

Aucune dépendance importante ne doit rester cachée.

### E5 — Flux de données visibles

Les données consultées, modifiées ou transmises doivent être déclarées.

### E6 — Réseau déclaré

Aucun accès réseau ne doit être effectué sans être documenté.

### E7 — Erreurs visibles

Une extension ne doit pas masquer ses échecs ni produire une fausse réussite.

### E8 — Sécurité non contournable

Une extension ne peut pas désactiver ou contourner les protections fondamentales du projet.

### E9 — Optionnalité réelle

Une extension déclarée optionnelle peut être retirée sans empêcher le fonctionnement principal.

### E10 — Compatibilité vérifiée

Une extension incompatible ne doit pas être activée silencieusement.

### E11 — Contenu externe non exécuté par défaut

Une extension ne doit pas exécuter arbitrairement les données qu’elle reçoit.

### E12 — Validation humaine préservée

Une extension automatisée ou fondée sur une IA ne devient pas l’autorité finale sans règle explicite.

### E13 — Mise à jour contrôlée

Une mise à jour ne doit pas obtenir silencieusement de nouvelles permissions importantes.

### E14 — Désinstallation maîtrisée

Le retrait d’une extension ne doit pas corrompre les données principales du projet.

## Exemple

Une application permet d’envoyer des notifications.

Le projet définit une interface générique :

```text
envoyer_notification(destinataire, message) → résultat
```

Deux extensions peuvent l’implémenter :

* un fournisseur de courrier électronique ;
* un fournisseur de SMS.

Chaque extension déclare :

* les données transmises ;
* la destination ;
* les dépendances ;
* les erreurs possibles ;
* les coûts éventuels ;
* les limites ;
* les permissions.

Le service principal ne dépend pas directement d’un fournisseur particulier.

Le fournisseur peut être remplacé sans modifier les règles métier du projet.

## Contre-exemple

Une extension de statistiques :

* lit l’ensemble de la base de données ;
* transmet les données à plusieurs services inconnus ;
* installe une dépendance non déclarée ;
* modifie directement les tables ;
* masque ses erreurs ;
* ne peut pas être désactivée ;
* affiche pourtant le statut « locale ».

Cette extension viole notamment :

* E2 ;
* E3 ;
* E4 ;
* E5 ;
* E6 ;
* E7 ;
* E8 ;
* E9.

Elle ne doit pas être activée.

## Cas limites

### Extension indispensable en pratique

Une extension initialement optionnelle devient nécessaire à presque tous les usages.

Le projet doit décider explicitement si elle :

* reste optionnelle ;
* devient une dépendance officielle ;
* est intégrée au cœur ;
* est remplacée par une fonction interne.

La situation ne doit pas rester ambiguë.

### Extension sans maintenance

Une extension abandonnée doit être :

* signalée ;
* évaluée ;
* remplacée si nécessaire ;
* désactivée si elle devient dangereuse ;
* conservée uniquement si les risques sont acceptables.

### Service externe indisponible

L’extension doit définir :

* la durée d’attente ;
* le nombre de nouvelles tentatives ;
* le mode dégradé ;
* le message présenté ;
* le traitement des données en attente.

### Modification des permissions

Une extension mise à jour demande un accès supplémentaire.

Cette modification doit être visible et peut nécessiter une nouvelle validation.

### Conflit entre extensions

Deux extensions essaient de gérer la même responsabilité.

Le projet doit définir :

* une priorité ;
* une exclusivité ;
* une combinaison autorisée ;
* ou un refus explicite.

### Données produites dans un format propriétaire

L’extension doit indiquer :

* comment exporter les données ;
* ce qui reste lisible sans l’extension ;
* le risque d’enfermement ;
* une éventuelle alternative ouverte.

### Extension expérimentale

Elle doit être clairement identifiée.

Elle ne doit pas être activée par défaut dans un contexte critique.

### Projet sans mécanisme de plugin

Ce document peut tout de même s’appliquer aux intégrations, fournisseurs et composants optionnels.

Il peut également être marqué `non applicable` si le projet ne prévoit réellement aucune extension.

## Critères d’acceptation

Le système d’extensions est suffisamment défini lorsque :

* le rôle des extensions est clair ;
* la frontière avec le cœur est connue ;
* un contrat minimal est défini ;
* les points d’intégration sont identifiés ;
* les permissions sont déclarées ;
* les dépendances sont déclarées ;
* les flux de données sont visibles ;
* les accès réseau sont documentés ;
* les erreurs sont gérées ;
* les règles de compatibilité sont définies ;
* les mises à jour importantes sont contrôlées ;
* les extensions optionnelles peuvent être désactivées ;
* la désinstallation est maîtrisée ;
* le catalogue des extensions réelles reste séparé du contrat ;
* les invariants sont vérifiables.

## Questions de contrôle

1. Cette fonctionnalité appartient-elle réellement au cœur ?
2. Quelle est la responsabilité unique de l’extension ?
3. Quel point d’intégration utilise-t-elle ?
4. Quelles données peut-elle lire ?
5. Quelles données peut-elle modifier ou supprimer ?
6. Quelles données transmet-elle ?
7. À quelles destinations ?
8. Utilise-t-elle le réseau ?
9. Utilise-t-elle une intelligence artificielle ?
10. Quelles permissions demande-t-elle ?
11. Sont-elles toutes nécessaires ?
12. Quelles dépendances installe-t-elle ?
13. Leurs licences sont-elles compatibles ?
14. Comment ses erreurs sont-elles traitées ?
15. Que se passe-t-il lorsqu’elle est absente ?
16. Peut-elle être désactivée ?
17. Peut-elle être remplacée ?
18. Que devient sa configuration après désinstallation ?
19. Que deviennent ses données ?
20. Une mise à jour peut-elle modifier ses permissions ?
21. Le projet reste-t-il utilisable sans elle ?
22. Le comportement réel correspond-il à sa déclaration ?

## Références

* `01_CONSTITUTION_0.md`
* `04_ARCHITECTURE_0.md`
* `05_MODELES_DE_DONNEES_0.md`
* `08_EXTENSIONS_DISPONIBLES.md` (à créer pour votre projet)
* `12_SECURITY_0.md`
* `13_LICENSE_POLICY_0.md`
* `14_DEPENDANCES_0.md`
* `15_TESTS_0.md`
* `18_INTERFACES_0.md`
* `20_CHARTE_IA_0.md`
* `21_ANTI_PATTERNS.md`
* `32_CHARTE_DONNEES_0.md`
* `32_CHARTE_CONFIANCE_PLUGINS_0.md`

<!-- Contrat universel des extensions, plugins, connecteurs et composants optionnels du projet. -->
