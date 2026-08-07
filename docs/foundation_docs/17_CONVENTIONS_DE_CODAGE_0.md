# 17_CONVENTIONS_DE_CODAGE

> Statut : modèle universel à adapter · Source d’autorité : **conventions de réalisation technique du projet**

## Objectif

Définir des règles communes pour produire un code, des scripts, des configurations et des automatisations lisibles, cohérents, vérifiables et maintenables.

Ce document s’applique à tout projet comportant une réalisation technique, quel que soit :

- le langage utilisé ;
- le type d’application ou de service ;
- la taille de l’équipe ;
- le mode d’hébergement ;
- le niveau de maturité du projet ;
- le caractère public, privé, bénévole, commercial ou institutionnel du projet.

Lorsqu’un projet ne comporte aucun code, ce document peut être marqué **non applicable**, avec une justification courte. Les conventions documentaires, graphiques, éditoriales ou opérationnelles doivent alors être définies dans les documents correspondants.

---

## 1. Principe général

Le code doit être écrit d’abord pour être compris, relu, testé, corrigé et transmis.

Une solution techniquement correcte mais incompréhensible, fragile ou impossible à reprendre n’est pas considérée comme pleinement satisfaisante.

Les priorités sont, dans cet ordre sauf décision contraire documentée :

1. correction ;
2. sécurité ;
3. clarté ;
4. simplicité ;
5. maintenabilité ;
6. testabilité ;
7. performance mesurée ;
8. élégance technique.

Une optimisation, une abstraction ou une dépendance ne doit pas être ajoutée uniquement parce qu’elle est possible. Elle doit répondre à un besoin identifié.

---

## 2. Portée

Les présentes conventions couvrent notamment :

- le code source ;
- les scripts ;
- les fichiers de configuration ;
- les migrations ;
- les requêtes ;
- les modèles de données ;
- les interfaces programmatiques ;
- les tests ;
- les outils de construction et de déploiement ;
- les exemples exécutables ;
- les extraits de code présents dans la documentation.

Elles ne remplacent pas les standards officiels des langages et outils utilisés. Elles les complètent par des choix propres au projet.

---

## 3. Fiche d’adaptation du projet

Les choix suivants doivent être complétés avant ou au début de la réalisation.

| Élément | Choix du projet |
|---|---|
| Langage ou langages principaux | À compléter |
| Versions prises en charge | À compléter |
| Standards officiels suivis | À compléter |
| Langue des identifiants | À compléter |
| Langue des commentaires | À compléter |
| Langue des messages utilisateur | À compléter |
| Outil de formatage | À compléter |
| Outil d’analyse statique | À compléter |
| Outil ou cadre de tests | À compléter |
| Gestionnaire de dépendances | À compléter |
| Politique de compatibilité | À compléter |
| Environnements cibles | À compléter |
| Règles supplémentaires | À compléter |

Tout choix laissé vide doit être décidé avant qu’il puisse provoquer des conventions concurrentes.

---

## 4. Nommage

### 4.1 Règle générale

Un nom doit exprimer clairement le rôle de l’élément nommé.

Préférer :

- un nom précis à une abréviation obscure ;
- un nom métier stable à un détail d’implémentation ;
- un verbe pour une action ;
- un nom pour une donnée ou une entité ;
- une formulation positive lorsque cela réduit l’ambiguïté.

Éviter les noms génériques comme :

- `data` ;
- `info` ;
- `temp` ;
- `misc` ;
- `utils` ;
- `manager` ;
- `helper` ;
- `test2` ;
- `final_final`.

Ces noms ne sont acceptables que lorsque leur portée est réellement évidente et limitée.

### 4.2 Convention de casse

La convention de casse dépend du langage. Elle doit suivre en priorité :

1. le standard officiel du langage ;
2. les usages reconnus de son écosystème ;
3. les choix documentés du projet.

Exemples possibles :

| Élément | Convention possible |
|---|---|
| Classes et types | `PascalCase` |
| Fonctions et variables | `snake_case` ou `camelCase` |
| Constantes | `UPPER_SNAKE_CASE` |
| Modules et fichiers | convention native du langage |
| Composants visuels | convention du cadre utilisé |
| Tables et colonnes | convention définie pour la base |

Un même type d’élément ne doit pas changer de convention sans raison documentée.

### 4.3 Abréviations

Les abréviations sont admises lorsqu’elles sont :

- largement comprises dans le domaine ;
- définies dans le glossaire ;
- utilisées de manière constante ;
- réellement plus lisibles que leur forme longue.

Une abréviation locale ou ambiguë doit être évitée.

---

## 5. Langues utilisées

Le projet définit séparément :

- la langue des identifiants ;
- la langue des commentaires ;
- la langue de la documentation technique ;
- la langue des messages destinés aux utilisateurs ;
- la langue des journaux et codes d’erreur.

Les identifiants techniques peuvent être dans une langue différente des contenus destinés aux utilisateurs.

Les codes d’erreur ou identifiants machine doivent rester stables, même si leur libellé visible est traduit.

Exemple :

```text
Code stable : PAYMENT_DECLINED
Message français : Le paiement a été refusé.
Message anglais : Payment was declined.
```

---

## 6. Organisation du code

### 6.1 Une responsabilité identifiable

Chaque fichier, module, classe, composant ou service doit avoir une responsabilité principale compréhensible.

Un élément qui mélange plusieurs responsabilités doit être séparé lorsque cette séparation améliore réellement :

- la compréhension ;
- les tests ;
- la réutilisation ;
- la sécurité ;
- la maintenance.

La séparation ne doit pas devenir une fragmentation artificielle en dizaines de fichiers sans valeur claire.

### 6.2 Frontières explicites

Les frontières doivent être visibles entre, selon le projet :

- logique métier ;
- interface utilisateur ;
- accès aux données ;
- services externes ;
- configuration ;
- sécurité ;
- journalisation ;
- import et export ;
- tests.

Les dépendances entre ces parties doivent suivre l’architecture décidée dans `04_ARCHITECTURE_0.md` et les décisions consignées dans `19_ARCHITECTURE_DECISIONS_0.md`.

### 6.3 Fichiers fourre-tout

Les fichiers génériques tels que `utils`, `common`, `helpers` ou `misc` doivent rester exceptionnels.

Lorsqu’ils deviennent volumineux ou regroupent des fonctions sans lien direct, leur contenu doit être réparti par responsabilité.

---

## 7. Fonctions, méthodes et composants

Une fonction ou méthode doit :

- avoir une intention identifiable ;
- recevoir uniquement les informations nécessaires ;
- produire un résultat ou un effet compréhensible ;
- limiter les effets de bord cachés ;
- traiter explicitement les erreurs prévisibles ;
- être testable lorsque son importance le justifie.

La taille seule n’est pas un critère absolu. Une fonction longue mais linéaire peut être plus claire qu’un découpage excessif. Toutefois, une fonction qui exige plusieurs niveaux d’explication ou mélange plusieurs étapes indépendantes doit être revue.

Les paramètres booléens ambigus sont à éviter.

À éviter :

```text
export_project(true, false, true)
```

À préférer :

```text
export_project(
    include_private_data=true,
    compress_output=false,
    overwrite_existing=true
)
```

Ou une structure d’options clairement nommée.

---

## 8. Simplicité et abstractions

Une abstraction doit résoudre un problème réel et présent.

Avant d’ajouter une couche, vérifier :

- qu’elle réduit effectivement la duplication ou le couplage ;
- qu’elle possède une responsabilité stable ;
- qu’elle reste compréhensible ;
- qu’elle ne masque pas des comportements importants ;
- qu’elle ne rend pas les erreurs plus difficiles à diagnostiquer.

La duplication limitée et temporaire peut être préférable à une abstraction prématurée.

Une abstraction créée doit avoir au moins un usage justifié. Les architectures préparées pour des besoins hypothétiques doivent être placées dans `25_PARKING_0.md` tant que le besoin n’est pas validé.

---

## 9. Commentaires

Les commentaires expliquent principalement :

- pourquoi une décision inhabituelle a été prise ;
- quelle contrainte externe est respectée ;
- quel risque est évité ;
- pourquoi une solution apparemment plus simple n’est pas utilisée ;
- quelle hypothèse doit rester vraie.

Ils ne doivent pas répéter mot pour mot ce que le code montre déjà.

À éviter :

```text
incrémenter le compteur de 1
```

Utile :

```text
Le compteur commence à 1 car la valeur 0 est réservée aux imports historiques.
```

Un commentaire devenu faux est plus dangereux qu’une absence de commentaire. Il doit être corrigé en même temps que le code concerné.

---

## 10. Documentation technique intégrée

Les éléments publics, réutilisables ou difficiles à comprendre doivent être documentés selon les capacités du langage :

- docstrings ;
- commentaires structurés ;
- annotations de types ;
- schémas ;
- exemples d’utilisation ;
- documentation d’API ;
- README local.

La documentation doit préciser, lorsque pertinent :

- le rôle ;
- les entrées ;
- les sorties ;
- les erreurs ;
- les effets de bord ;
- les préconditions ;
- les limites ;
- un exemple minimal.

La documentation ne doit pas recopier inutilement l’implémentation.

---

## 11. Types, contrats et validation

Lorsque le langage ou l’outil le permet, utiliser des types, schémas ou contrats explicites pour les éléments importants.

Les données reçues depuis une frontière externe doivent être validées avant utilisation :

- saisie utilisateur ;
- fichier importé ;
- requête réseau ;
- base externe ;
- variable d’environnement ;
- extension ou plugin ;
- message d’une file ;
- réponse d’une intelligence artificielle.

Une donnée interne ne doit pas être considérée comme fiable uniquement parce qu’elle provient du projet lui-même.

Les règles détaillées de sécurité sont définies dans `12_SECURITY_0.md`.

---

## 12. Gestion des erreurs

Une erreur doit être :

- détectée au niveau approprié ;
- décrite de manière exploitable ;
- journalisée sans exposer de secret ;
- transmise ou transformée sans perdre sa cause utile ;
- présentée à l’utilisateur dans un langage compréhensible.

Éviter :

- les erreurs silencieuses ;
- les blocs qui interceptent toutes les erreurs sans distinction ;
- les messages vagues comme « Une erreur est survenue » sans identifiant ni contexte ;
- l’exposition d’une trace technique complète à un utilisateur public ;
- l’utilisation d’une valeur par défaut qui masque une corruption ou une incohérence.

Les codes d’erreur publics doivent être stables et documentés.

---

## 13. Valeurs et configuration

Ne pas coder en dur une valeur qui :

- change selon l’environnement ;
- dépend d’un déploiement ;
- constitue un secret ;
- relève d’une règle métier susceptible d’évoluer ;
- doit être adaptée par un utilisateur ou un exploitant.

Ces valeurs doivent être placées, selon le cas, dans :

- une configuration ;
- une variable d’environnement ;
- une table de paramètres ;
- une constante clairement nommée ;
- un fichier de données versionné.

Toute valeur par défaut importante doit être explicite et documentée.

Les secrets ne doivent jamais être enregistrés dans le dépôt, les exemples, les journaux ou les fichiers distribués.

---

## 14. Chemins, noms de fichiers et portabilité

Les chemins doivent être construits avec les outils adaptés au langage et au système cible.

Éviter :

- les chemins absolus propres à une machine ;
- les séparateurs écrits manuellement lorsque plusieurs systèmes sont pris en charge ;
- les hypothèses implicites sur la casse ;
- les noms réservés ou invalides sur certaines plateformes ;
- les dépendances à un répertoire courant non documenté.

Les encodages, fins de ligne et normalisations de texte doivent être définis lorsqu’ils influencent les résultats.

Par défaut, UTF-8 est recommandé pour les fichiers texte, sauf contrainte contraire documentée.

---

## 15. Données, dates, nombres et unités

Les formats sensibles doivent être explicites.

### Dates et heures

Préciser :

- le fuseau horaire ;
- le format de stockage ;
- le format d’affichage ;
- le traitement de l’heure d’été ;
- la distinction entre date métier et horodatage technique.

Pour les échanges machine, un format normalisé comme ISO 8601 est recommandé.

### Nombres et devises

Préciser :

- l’unité ;
- la précision ;
- les règles d’arrondi ;
- le séparateur utilisé à l’affichage ;
- le traitement des valeurs absentes.

Les montants financiers ne doivent pas être représentés avec un type provoquant des erreurs d’arrondi non maîtrisées.

### Unités

Une valeur physique doit toujours être associée à son unité dans le nom, le type, le schéma ou la documentation.

---

## 16. Base de données et persistance

Les conventions de persistance doivent préciser :

- le nommage des tables, collections, colonnes et index ;
- l’usage des identifiants ;
- la gestion des relations ;
- la politique de suppression ;
- les valeurs nulles ;
- les migrations ;
- l’historisation ;
- les transactions ;
- les sauvegardes.

Une migration doit être :

- versionnée ;
- relisible ;
- testée ;
- compatible avec la stratégie de déploiement ;
- accompagnée d’une procédure de retour ou d’une justification lorsqu’un retour est impossible.

Une suppression globale ou irréversible doit comporter une protection explicite et, lorsque possible, une confirmation ou un mode de simulation.

---

## 17. Interfaces et API

Toute interface technique doit posséder un contrat clair.

Ce contrat précise au minimum :

- les entrées ;
- les sorties ;
- les erreurs ;
- les droits nécessaires ;
- les limites ;
- la compatibilité ;
- la stratégie de versionnement.

Les changements incompatibles doivent être identifiés comme tels. Ils ne doivent pas être introduits silencieusement.

Les détails complémentaires sont définis dans `18_INTERFACES_0.md`.

---

## 18. Journalisation

Le code doit produire les informations nécessaires au diagnostic sans créer de fuite de données.

Un journal utile indique, lorsque pertinent :

- ce qui a été tenté ;
- le résultat ;
- l’élément concerné ;
- un identifiant de corrélation ;
- le niveau de gravité ;
- l’heure ;
- la cause exploitable.

Ne jamais journaliser sans nécessité :

- mots de passe ;
- jetons ;
- clés privées ;
- données bancaires complètes ;
- données personnelles sensibles ;
- contenus privés entiers.

Les règles détaillées sont définies dans `28_LOG_SPEC_0.md`.

---

## 19. Dépendances

Avant d’ajouter une dépendance, vérifier :

- son utilité réelle ;
- sa licence ;
- sa maintenance ;
- sa sécurité ;
- son poids ;
- sa compatibilité ;
- les alternatives natives ;
- les conséquences d’un abandon futur.

Une dépendance ne doit pas être ajoutée pour remplacer quelques lignes simples et stables sans bénéfice démontré.

Les décisions et exceptions sont consignées conformément à `14_DEPENDANCES_0.md`.

---

## 20. Tests

Tout comportement important, risqué ou sujet à régression doit être vérifiable.

Les tests doivent :

- avoir un nom décrivant le comportement attendu ;
- être indépendants autant que possible ;
- produire un résultat reproductible ;
- éviter de dépendre d’un ordre implicite ;
- distinguer clairement préparation, action et vérification ;
- couvrir les erreurs significatives ;
- être mis à jour avec le comportement, non simplement rendus verts.

Un bug corrigé doit conduire, lorsque raisonnablement possible, à un test empêchant sa réapparition.

Les règles complètes sont définies dans `15_TESTS_0.md`.

---

## 21. Code mort, éléments temporaires et TODO

Le dépôt ne doit pas conserver durablement :

- du code commenté ;
- des branches mortes ;
- des fonctions inutilisées ;
- des anciens fichiers suffixés `_old`, `_backup`, `_final2` ;
- des tests désactivés sans explication ;
- des options abandonnées mais encore visibles.

Un `TODO`, `FIXME` ou équivalent doit être :

- précis ;
- attribuable ou relié à une tâche ;
- accompagné d’une raison ;
- retiré lorsqu’il n’est plus pertinent.

Exemple :

```text
TODO(PROJ-142) : supprimer ce mode de compatibilité après la migration des données historiques.
```

Un souhait non planifié doit être placé dans `25_PARKING_0.md`, pas dissimulé dans le code.

---

## 22. Code copié, généré ou assisté

Tout code repris ou adapté depuis une source externe doit respecter sa licence et son attribution éventuelle.

Il faut conserver, lorsque nécessaire :

- la source ;
- l’auteur ;
- la licence ;
- les modifications apportées ;
- la date de récupération.

Le code généré par un outil ou une intelligence artificielle doit être relu, testé et assumé par une personne responsable avant intégration.

La génération ne dispense jamais :

- de vérifier les licences ;
- de vérifier la sécurité ;
- de comprendre le comportement ;
- de contrôler les dépendances ;
- d’exécuter les tests ;
- de vérifier l’absence de données confidentielles.

La charte applicable est définie dans `20_CHARTE_IA_0.md`.

---

## 23. Formatage et analyse automatique

Lorsque l’écosystème le permet, le projet doit utiliser des outils automatiques pour :

- formater le code ;
- détecter les erreurs fréquentes ;
- vérifier les types ;
- contrôler les dépendances ;
- détecter les vulnérabilités ;
- vérifier les tests ;
- contrôler les fichiers générés.

Les outils choisis doivent être configurés dans le dépôt et exécutables de manière reproductible.

Une règle automatique doit éviter les faux positifs excessifs. Une exception doit être locale, motivée et documentée.

Le formatage automatique doit être appliqué uniformément afin d’éviter les discussions purement stylistiques.

---

## 24. Compatibilité et versions

Le projet doit indiquer les versions prises en charge pour :

- les langages ;
- les systèmes ;
- les navigateurs ;
- les bases de données ;
- les bibliothèques principales ;
- les protocoles ;
- les formats de fichiers.

Une compatibilité annoncée doit être testée ou explicitement qualifiée.

Une version devenue non prise en charge doit être retirée selon une décision annoncée et documentée.

---

## 25. Performance

Une optimisation doit répondre à une mesure ou à une contrainte réelle.

Avant d’optimiser :

1. définir le problème ;
2. mesurer la situation ;
3. identifier le goulot ;
4. fixer une cible ;
5. modifier ;
6. mesurer à nouveau ;
7. vérifier la lisibilité et les effets secondaires.

Une solution plus complexe uniquement supposée plus rapide doit être évitée.

Les contraintes de performance réellement critiques doivent être documentées comme exigences vérifiables.

---

## 26. Accessibilité et interface

Le code d’interface doit intégrer les besoins d’accessibilité dès la conception.

Selon le projet, vérifier notamment :

- navigation au clavier ;
- contraste ;
- libellés explicites ;
- structure sémantique ;
- alternatives textuelles ;
- messages d’erreur compréhensibles ;
- tailles et zones tactiles ;
- comportement sur différents écrans ;
- absence de dépendance exclusive à la couleur.

Une interface techniquement fonctionnelle mais inutilisable pour une partie prévisible du public doit être considérée comme incomplète.

---

## 27. Sécurité minimale dans le code

Au minimum :

- valider les entrées ;
- encoder les sorties selon leur contexte ;
- utiliser des requêtes paramétrées ;
- limiter les privilèges ;
- protéger les secrets ;
- contrôler les fichiers importés ;
- vérifier les autorisations côté serveur ;
- éviter les informations sensibles dans les messages publics ;
- conserver les dépendances à jour selon la politique du projet ;
- prévoir le comportement en cas d’échec.

Les exigences détaillées et adaptées au risque figurent dans `12_SECURITY_0.md`.

---

## 28. Relecture et intégration

Avant intégration, une modification significative doit être contrôlée sur les points suivants :

- conformité au besoin ;
- respect de l’architecture ;
- lisibilité ;
- tests ;
- sécurité ;
- gestion des erreurs ;
- compatibilité ;
- documentation ;
- dépendances ;
- migrations éventuelles ;
- absence de secret ou donnée privée ;
- possibilité de retour arrière.

La relecture doit porter sur le comportement et les risques, pas seulement sur la mise en forme.

Une modification importante ne doit pas être validée uniquement par la personne ou l’outil qui l’a produite, lorsque le contexte permet une seconde vérification.

---

## 29. Exceptions

Une convention peut être écartée lorsqu’elle :

- entre en conflit avec une contrainte officielle ;
- dégrade la sécurité ;
- rend le code moins lisible ;
- provoque une rupture disproportionnée ;
- ne s’applique pas à la technologie concernée.

Toute exception significative doit indiquer :

- la règle concernée ;
- la raison ;
- la portée ;
- la durée éventuelle ;
- la personne ou le rôle ayant validé ;
- la tâche de régularisation si l’exception est temporaire.

Les exceptions architecturales durables doivent être consignées dans `19_ARCHITECTURE_DECISIONS_0.md`.

---

## 30. Critères d’acceptation

Le présent document est correctement appliqué lorsque :

- les conventions propres aux technologies utilisées sont renseignées ;
- les noms sont compréhensibles et cohérents ;
- l’organisation respecte les responsabilités définies ;
- les erreurs importantes sont traitées explicitement ;
- les entrées externes sont validées ;
- aucun secret n’est présent dans le dépôt ;
- les outils automatiques choisis peuvent être exécutés ;
- les tests pertinents sont présents et réussissent ;
- les dépendances ajoutées sont justifiées ;
- le code copié ou généré a été contrôlé ;
- les exceptions significatives sont documentées ;
- une autre personne compétente peut reprendre le travail sans dépendre d’explications orales indispensables.

---

## 31. Liste de contrôle rapide

### Avant de commencer

- [ ] Le langage et sa version sont définis.
- [ ] Les standards officiels applicables sont identifiés.
- [ ] Les outils de formatage, d’analyse et de test sont choisis.
- [ ] Les conventions de nommage sont fixées.
- [ ] L’architecture et les interfaces concernées sont comprises.

### Avant de proposer une modification

- [ ] Le code répond au besoin réel.
- [ ] Les noms décrivent clairement les responsabilités.
- [ ] Les cas d’erreur importants sont traités.
- [ ] Les entrées externes sont validées.
- [ ] Aucun secret ni donnée privée n’est ajouté.
- [ ] Les tests utiles sont ajoutés ou adaptés.
- [ ] Le formatage et les contrôles automatiques réussissent.
- [ ] La documentation concernée est mise à jour.
- [ ] Les nouvelles dépendances sont justifiées.
- [ ] Les migrations et retours arrière sont prévus si nécessaire.

### Avant livraison

- [ ] Les versions prises en charge sont vérifiées.
- [ ] Les journaux ne divulguent pas d’informations sensibles.
- [ ] Les fonctionnalités critiques ont été relues.
- [ ] Les changements incompatibles sont annoncés.
- [ ] Les éléments temporaires sont supprimés ou tracés.
- [ ] La porte qualité définie dans `16_QUALITY_GATE_0.md` est franchie.

---

## 32. Références internes

- `04_ARCHITECTURE_0.md` — organisation générale et frontières du projet ;
- `12_SECURITY_0.md` — exigences de sécurité ;
- `13_LICENSE_POLICY_0.md` — licences et réutilisation de code ;
- `14_DEPENDANCES_0.md` — politique de dépendances ;
- `15_TESTS_0.md` — stratégie et exigences de tests ;
- `16_QUALITY_GATE_0.md` — validation avant passage d’étape ;
- `18_INTERFACES_0.md` — contrats entre composants et acteurs ;
- `19_ARCHITECTURE_DECISIONS_0.md` — décisions structurantes ;
- `20_CHARTE_IA_0.md` — usage responsable de l’intelligence artificielle ;
- `21_ANTI_PATTERNS.md` — pratiques à éviter ;
- `25_PARKING_0.md` — idées non encore décidées ;
- `28_LOG_SPEC_0.md` — règles de journalisation.

---

## 33. Historique d’adaptation

| Date | Version | Modification | Auteur ou rôle | Validation |
|---|---|---|---|---|
| À compléter | V0 | Création à partir du modèle Fondation | À compléter | À compléter |

---

> Une convention utile ne cherche pas à imposer un style personnel. Elle réduit les ambiguïtés, protège la qualité et facilite la transmission du projet.
