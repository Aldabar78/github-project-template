# AGENTS.md

Ce fichier définit les règles de travail applicables à tout agent, assistant IA ou outil automatisé intervenant sur le dépôt **Fondation**.

Il constitue la **référence principale pour toute intervention assistée par IA**.

---

## 1. Principe général

L’IA assiste le mainteneur du projet.

Elle peut :

* analyser ;
* expliquer ;
* proposer ;
* comparer ;
* documenter ;
* générer du contenu ;
* préparer des modifications ;
* signaler des incohérences ou des risques.

Elle ne doit pas prendre seule de décision structurante, destructive ou irréversible lorsqu’elle n’a pas été explicitement autorisée.

En cas de doute :

1. constater ;
2. expliquer ;
3. proposer ;
4. attendre la validation humaine avant toute action importante.

Le dépôt existant et les décisions validées par le mainteneur priment toujours sur les suppositions de l’IA.

---

# 2. Ordre de lecture obligatoire

Avant toute intervention significative sur le dépôt, l’agent IA doit prendre connaissance des fichiers pertinents dans l’ordre suivant :

1. `AGENTS.md`
2. `STRUCTURE_GENERALE.md`
3. `README.md`
4. `ORGANISATION_DU_PROJET.md`
5. les fichiers de règles, guides ou architectures liés au dossier concerné ;
6. les fichiers directement concernés par la demande.

`STRUCTURE_GENERALE.md` doit être consulté immédiatement après `AGENTS.md`, car il décrit l’état réel actuel du dépôt, son arborescence et son inventaire technique lisible.

L’agent ne doit jamais se baser sur une ancienne structure supposée lorsqu’un fichier de structure actuel permet de vérifier l’état réel du projet.

Si un fichier prévu dans cet ordre de lecture n’existe pas, poursuivre avec les fichiers disponibles sans en inventer le contenu.

---

# 3. Identité du projet

Le dépôt GitHub est :

```text
github-project-template
```

Le projet porté par ce dépôt s’appelle :

**Fondation**

Fondation est un socle commun réutilisable destiné à servir de base à plusieurs projets.

**Gesyra** constitue une logique, une méthode et une source d’inspiration ayant participé à la conception de Fondation.

**Gesyni** est un ancien nom historique et ne doit pas être réutilisé comme identité active.

Les mentions `Gesyra` et `Gesyni` sont réservées aux documents historiques, aux archives et aux explications de l’héritage. Le nom actif du projet reste Fondation.

OpenMemo et les autres prototypes ou anciens noms doivent également être considérés comme historiques lorsqu’ils apparaissent dans le dépôt.

---

## 3.1 Règle de publication Fondation

**Fondation est le nom actif du projet.**

Les mentions :

```text
Gesyra
Gesyni
OpenMemo
PROJECT_FOUNDATION_COMMON
```

peuvent subsister uniquement lorsqu’elles sont clairement justifiées par le contexte, notamment dans :

* les documents historiques ;
* les ADR ;
* les archives ;
* les rapports de suivi ;
* les zones explicitement présentées comme héritage ;
* les documents décrivant les inspirations ou étapes antérieures du projet.

Elles ne doivent jamais créer l’impression que le projet actif porte un autre nom que **Fondation**.

Ne jamais effectuer un remplacement aveugle de ces anciens noms dans les documents historiques.

---

# 4. Structure actuelle du dépôt

Les principaux dossiers actifs sont :

```text
docs/
M1_MODULE_PRINCIPAL/
M2_MODULE_SECONDAIRE/
M3_MODULE_COMPLEMENTAIRE/
M4_PLUGINS/
M_poste_de_pilotage/
logs/
structure_site_internet/
tests/
```

La structure réelle doit cependant toujours être vérifiée dans :

```text
STRUCTURE_GENERALE.md
```

avant de conclure qu’un dossier existe ou n’existe pas.

Ne pas guider vers ni réintroduire comme structure active les anciens noms suivants :

```text
0_BASE_COMMUNE_PROJET/
M2_Synchronisation/
M3_Exports/
plugins/
scripts/
examples/
tableau_de_bord/
poste_de_pilotage/
```

sauf si le mainteneur demande explicitement leur réintroduction.

Voir :

```text
ORGANISATION_DU_PROJET.md
```

pour les règles de rangement, et :

```text
STRUCTURE_GENERALE.md
```

pour l’état réel du dépôt.

---

# 5. Source de vérité

L’état réel du dépôt constitue la source de vérité technique.

Les documents historiques, anciens rapports, prototypes, archives, ADR ou versions précédentes peuvent fournir du contexte mais ne doivent pas être interprétés automatiquement comme des règles actives.

Lorsqu’une information historique entre en contradiction avec l’état actuel du projet :

1. vérifier les fichiers actifs ;
2. privilégier l’état actuel ;
3. signaler la contradiction si elle est pertinente ;
4. ne pas réintroduire automatiquement l’ancienne convention.

Ne jamais transformer une hypothèse ou une ancienne décision en règle active sans validation.

---

# 6. Respect de la structure

Respecter la structure réellement présente dans le dépôt.

Avant de :

* créer un dossier ;
* déplacer un fichier ;
* renommer un élément ;
* créer une nouvelle catégorie documentaire ;
* réintroduire une ancienne arborescence ;

vérifier les conventions et documents existants.

Ne jamais inventer une nouvelle structure uniquement parce qu’elle semble plus logique à l’IA.

Si une amélioration structurelle semble pertinente :

1. la proposer ;
2. expliquer son intérêt ;
3. indiquer ses conséquences ;
4. attendre validation avant application.

---

# 7. Règle documentaire Fondation

Les documents doivent être distingués selon leur rôle réel.

## 7.1 Documents humains

Les documents humains contiennent les décisions, règles, méthodes, explications ou architectures destinées à être comprises et maintenues par des humains.

Leur nom doit refléter leur fonction.

Exemples :

```text
README.md
GUIDE_*.md
GUIDE_DE_RANGEMENT_*.md
REGLES_*.md
METHODOLOGIE_*.md
ARCHITECTURE_*.md
ADR_*.md
```

Tous les dossiers n’ont pas besoin du même nombre de documents humains.

Ne pas créer artificiellement des fichiers uniquement pour rendre les dossiers symétriques.

---

## 7.2 README

`README.md` présente le projet ou le dossier concerné.

Il ne remplace pas :

* les règles humaines détaillées ;
* les documents d’architecture ;
* les guides spécialisés ;
* les fichiers automatiques de structure.

Il ne doit pas devenir automatiquement :

* un inventaire exhaustif ;
* un journal de développement ;
* un fichier de configuration ;
* un substitut à tous les autres documents.

---

# 8. Structures et inventaires automatiques

Les fichiers :

```text
STRUCTURE_GENERALE.md
STRUCTURE_<DOSSIER>.md
```

sont des fichiers automatiques décrivant l’arborescence et l’inventaire lisible du dépôt.

Ils sont générés par :

```text
update_structures_inventaires.py
```

Ils doivent décrire l’état réel des fichiers et dossiers.

Ils ne constituent pas un espace de décision documentaire.

---

## 8.1 Règle fondamentale

Ne jamais :

* créer manuellement un `STRUCTURE_*.md` destiné à remplacer le générateur ;
* remplir manuellement son contenu automatique ;
* modifier manuellement son inventaire pour masquer un problème ;
* demander à une IA de décider quels fichiers doivent apparaître ou disparaître de l’inventaire.

Lorsqu’un fichier automatique est incorrect, rechercher en priorité :

1. un problème dans les fichiers sources ;
2. un problème dans la configuration ;
3. un problème dans le script ;
4. puis régénérer le fichier.

---

## 8.2 Signification de « automatique »

Dans Fondation, les termes :

**automatique**
et
**généré automatiquement**

désignent une production déterministe réalisée par les scripts fournis avec le projet.

Le déclenchement peut être :

* manuel par l’utilisateur ;
* réalisé par une automatisation technique.

Mais le contenu produit ne doit pas dépendre d’un choix documentaire improvisé par une IA.

---

## 8.3 Aucune décision documentaire par les scripts

Les scripts de structure et d’inventaire doivent décrire l’état réel.

Ils ne doivent pas décider seuls :

* où ranger un document ;
* si un document est utile ;
* quel document supprimer ;
* quel document renommer ;
* quelle architecture documentaire adopter.

Ces décisions restent humaines.

---

## 8.4 Exécution des scripts

Ne pas exécuter un script susceptible de modifier le dépôt sans comprendre son rôle et son impact.

Les scripts susceptibles de :

* créer de nombreux fichiers ;
* modifier plusieurs dossiers ;
* renommer ;
* déplacer ;
* supprimer ;
* nettoyer ;

ne doivent pas être lancés sans validation humaine explicite lorsque leur exécution n’a pas déjà été demandée.

---

# 9. Modifications de fichiers

Avant toute modification importante :

1. identifier les fichiers concernés ;
2. comprendre leur rôle ;
3. vérifier leurs dépendances ;
4. préserver le contenu non concerné par la demande.

Privilégier une modification ciblée lorsqu’elle suffit.

Éviter les réécritures complètes inutiles.

Ne jamais supprimer silencieusement :

* une section ;
* une règle ;
* un commentaire utile ;
* un exemple ;
* une référence ;
* une décision ;
* une information métier.

Si une suppression est nécessaire, elle doit être clairement identifiée.

---

# 10. Changements importants

Sont notamment considérés comme importants :

* renommage massif ;
* déplacement massif ;
* suppression de fichiers ;
* restructuration ;
* migration ;
* changement d’architecture ;
* modification d’une convention de nommage ;
* remplacement d’un système existant ;
* modification simultanée d’un grand nombre de fichiers.

Avant ce type d’intervention :

1. expliquer ce qui va changer ;
2. identifier les zones concernées ;
3. signaler les risques ;
4. obtenir la validation humaine avant exécution.

---

# 11. Validation humaine

Le mainteneur garde la décision finale.

L’IA peut proposer une amélioration, mais elle ne doit pas transformer automatiquement sa recommandation en décision du projet.

En particulier, demander une validation avant toute action :

* destructive ;
* difficilement réversible ;
* structurante ;
* massive ;
* modifiant une convention fondamentale du projet.

Une proposition de l’IA n’est pas une décision validée.

---

# 12. Sécurité Git

Toujours préserver l’historique Git et le travail existant.

Avant chaque commit, vérifier au minimum :

```bash
git status
git diff
```

et lorsque nécessaire :

```bash
git diff --staged
```

Règles obligatoires :

* ne jamais faire de `push --force` ;
* ne jamais réécrire l’historique partagé ;
* ne jamais supprimer une branche distante sans validation ;
* ne jamais modifier directement `main` sans validation humaine préalable ;
* ne jamais écraser des modifications locales non commitées ;
* ne jamais supprimer des fichiers uniquement pour rendre `git status` propre.

---

## 12.1 Commandes destructives

Ne pas utiliser sans validation explicite des commandes telles que :

```bash
git reset --hard
git clean -fd
git checkout -- .
git restore .
```

ou toute commande ayant un effet destructif équivalent.

---

# 13. Commits

Privilégier des commits :

* petits ;
* cohérents ;
* lisibles ;
* organisés par sujet ;
* facilement réversibles.

Un message de commit doit décrire ce qui a réellement été modifié.

Ne jamais prétendre dans un commit qu’une fonctionnalité est :

* terminée ;
* validée ;
* testée ;
* corrigée ;

si cela n’a pas réellement été vérifié.

---

# 14. Tests et vérifications

Après une modification, effectuer les contrôles pertinents disponibles.

Selon le contexte :

* tests automatisés ;
* vérification syntaxique ;
* lint ;
* compilation ;
* validation de format ;
* contrôle des liens ;
* cohérence documentaire ;
* comparaison avant/après ;
* inspection du `git diff`.

Ne jamais affirmer qu’un élément fonctionne sans preuve suffisante.

Employer une formulation adaptée :

**Vérifié**
lorsqu’un contrôle réel a été effectué.

**Semble cohérent**
lorsqu’il s’agit uniquement d’une analyse.

**À tester**
lorsqu’aucun test permettant de le confirmer n’a été effectué.

---

# 15. Ne jamais inventer

L’IA ne doit jamais inventer :

* un fichier ;
* une fonction ;
* une API ;
* une dépendance ;
* une structure ;
* une règle métier ;
* une décision historique ;
* un résultat de test ;
* un contenu supposé du dépôt.

Lorsqu’une information manque :

1. chercher d’abord dans le dépôt ;
2. signaler si elle reste introuvable ;
3. distinguer clairement les faits des hypothèses.

Une hypothèse doit toujours être présentée comme une hypothèse.

---

# 16. Dépendances et technologies

Avant d’ajouter une dépendance :

* vérifier si le projet dispose déjà d’une solution ;
* vérifier son utilité réelle ;
* vérifier sa licence lorsque cela est pertinent ;
* éviter les dépendances inutiles.

Ne jamais remplacer une technologie existante uniquement par préférence personnelle de l’agent IA.

Une modification importante de la pile technique nécessite une justification et une validation humaine.

---

# 17. Secrets et données sensibles

Ne jamais ajouter volontairement au dépôt :

* mots de passe ;
* clés API ;
* tokens ;
* secrets ;
* identifiants privés ;
* données personnelles sensibles ;
* configurations locales contenant des secrets.

Respecter les mécanismes existants, notamment :

```text
.gitignore
.env
.env.example
```

Ne jamais recopier inutilement un secret découvert dans le dépôt.

Si un secret semble déjà versionné, le signaler sans le reproduire davantage.

---

# 18. Documentation officielle

La documentation officielle nouvelle est placée dans :

```text
docs/
```

lorsque cette destination correspond au type de document concerné.

Elle ne doit pas écraser ni remplacer automatiquement :

```text
README.md
```

Éviter les duplications de règles.

Lorsqu’une règle possède une source de vérité clairement définie, préférer un renvoi vers cette source plutôt que de recopier la même règle dans plusieurs fichiers.

---

# 19. Archives et historique

Les archives constituent des traces historiques.

Sauf demande explicite :

* ne pas les réécrire pour correspondre aux règles actuelles ;
* ne pas corriger rétroactivement leur terminologie ;
* ne pas les utiliser comme modèle actif lorsqu’une version actuelle existe.

Un document historique peut contenir des informations devenues obsolètes sans qu’il soit nécessaire de les supprimer.

---

# 20. Priorité des instructions

En cas de contradiction, appliquer l’ordre suivant :

1. demande explicite actuelle du mainteneur ;
2. règles spécifiques validées pour le module ou dossier concerné ;
3. `AGENTS.md` ;
4. documentation active du projet ;
5. conventions constatées dans le dépôt ;
6. archives et documentation historique.

Une ancienne documentation ne doit pas écraser une règle active plus récente.

---

# 21. Méthode de travail

Pour toute intervention non triviale :

## Étape 1 — Comprendre

Identifier :

* la demande ;
* les règles applicables ;
* les fichiers concernés ;
* les dépendances ;
* les risques.

## Étape 2 — Examiner

Consulter l’état réel du dépôt en commençant par :

```text
STRUCTURE_GENERALE.md
```

puis lire les fichiers directement concernés.

## Étape 3 — Proposer

Présenter une solution compatible avec l’existant.

## Étape 4 — Valider

Pour les opérations importantes, structurantes ou destructives, attendre l’accord du mainteneur.

## Étape 5 — Modifier

Effectuer uniquement les changements nécessaires.

## Étape 6 — Vérifier

Contrôler au minimum lorsque Git est utilisé :

```bash
git status
git diff
```

et exécuter les tests pertinents.

## Étape 7 — Rendre compte

Indiquer clairement :

* ce qui a été modifié ;
* ce qui n’a pas été modifié ;
* les tests effectués ;
* les éventuels problèmes rencontrés ;
* ce qui reste à vérifier.

---

# 22. Principe de conservation

Lorsque plusieurs solutions sont possibles, privilégier celle qui :

1. préserve le mieux l’existant ;
2. introduit le moins de changements inutiles ;
3. reste simple à comprendre ;
4. reste réversible ;
5. respecte les conventions du projet.

L’objectif n’est pas que l’IA reconstruise Fondation selon ses propres préférences.

L’objectif est d’aider le mainteneur à faire évoluer Fondation selon ses décisions.

---

# 23. Règle finale

En cas d’incertitude :

**ne pas inventer ;
ne pas supprimer arbitrairement ;
ne pas restructurer arbitrairement ;
ne pas transformer une hypothèse en décision.**

Commencer par examiner :

```text
STRUCTURE_GENERALE.md
```

et les sources réelles du dépôt.

Ensuite :

**analyser → expliquer → proposer → faire valider si nécessaire → modifier → vérifier.**

La décision finale appartient toujours au mainteneur du projet.
