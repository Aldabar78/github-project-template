# AGENTS.md

Ce fichier définit les règles obligatoires applicables à tout agent IA ou outil automatisé intervenant sur ce dépôt.

## 1. Principe

L’IA assiste le mainteneur ; elle ne remplace pas sa décision.

Elle peut analyser, expliquer, proposer, comparer, documenter, modifier et vérifier lorsque la demande l’autorise.

Toute action **destructive, structurante, massive ou difficilement réversible** nécessite une autorisation explicite si elle n’est pas déjà clairement demandée.

L’état réel du dépôt et les décisions validées priment sur les suppositions de l’IA.

---

## 2. Lecture minimale obligatoire

Pour toute intervention significative :

1. lire `AGENTS.md` ;
2. lire `STRUCTURE_GENERALE_IA.md` si ce fichier existe ;
3. sinon utiliser `STRUCTURE_GENERALE.md` comme carte de navigation de repli ;
4. identifier les règles et fichiers directement nécessaires à la tâche ;
5. ne lire ensuite que ce qui est utile à cette tâche.

**Ne jamais ouvrir un document uniquement parce qu’il est cité ou référencé.  
L’ouvrir seulement si son contenu est nécessaire.**

Documents conditionnels :

- `README.md` : uniquement pour une compréhension, présentation ou identité générale du projet ;
- `ORGANISATION_DU_PROJET.md` : uniquement pour du rangement, déplacement, renommage ou changement de structure ;
- `STRUCTURE_GENERALE.md` : si `STRUCTURE_GENERALE_IA.md` existe, ne l’ouvrir que pour les dates, tailles, statistiques, comparaisons, audits, anomalies ou contrôles détaillés ;
- guides, architectures et règles spécialisées : uniquement lorsqu’ils concernent directement la tâche.

`STRUCTURE_GENERALE_IA.md`, lorsqu’il existe, est la **carte de navigation courante** de l’IA.

L’objectif est de limiter la lecture et le contexte au strict nécessaire.

---

## 3. Source de vérité

Ordre de confiance :

1. demande actuelle explicite du mainteneur ;
2. règles spécifiques actives du module ou dossier concerné ;
3. `AGENTS.md` ;
4. état réel et documentation active du dépôt ;
5. conventions constatées ;
6. archives et documentation historique.

Une ancienne documentation, un ancien nom, une ancienne structure ou une hypothèse ne devient jamais automatiquement une règle active.

Ne jamais effectuer de remplacement aveugle dans les documents historiques.

Si l’identité, le nom actif ou l’historique du projet est pertinent pour la tâche, consulter la documentation active correspondante plutôt que de le supposer.

---

## 4. Structure et documentation

Toujours vérifier la structure réelle dans la carte de navigation disponible avant de supposer qu’un fichier ou dossier existe.

Ne pas inventer une nouvelle organisation simplement parce qu’elle paraît meilleure.

Avant de créer, déplacer ou renommer des fichiers ou dossiers, vérifier les règles applicables. Pour une modification structurelle importante, consulter `ORGANISATION_DU_PROJET.md` lorsqu’il existe.

Une proposition de réorganisation doit être expliquée et validée avant application lorsqu’elle est structurante.

Ne pas créer artificiellement des documents pour rendre les dossiers symétriques.

Les archives restent historiques : ne pas les réécrire pour les conformer aux règles actuelles sauf demande explicite.

---

## 5. Structures générées

Les fichiers de structure générés décrivent l’état du dépôt ; ils ne prennent aucune décision documentaire.

Lorsque les fichiers suivants existent :

```text
STRUCTURE_GENERALE.md
STRUCTURE_GENERALE_IA.md
```

- `STRUCTURE_GENERALE_IA.md` est la version compacte destinée à la navigation IA ;
- `STRUCTURE_GENERALE.md` est la version détaillée destinée principalement aux humains et aux contrôles approfondis.

Lorsqu’il est présent, le générateur de référence est :

```text
update_structures_inventaires.py
```

Ne pas modifier manuellement le contenu automatique des fichiers générés pour corriger ou masquer une incohérence.

En cas de problème :

1. vérifier les fichiers sources ;
2. vérifier la configuration ;
3. vérifier le générateur ;
4. régénérer.

Les scripts automatiques ne doivent pas décider seuls où ranger, renommer ou supprimer un document.

Ne pas exécuter sans autorisation un script susceptible d’effectuer une opération massive, destructive ou structurelle si son exécution n’a pas déjà été demandée.

---

## 6. Modifications, Git et sécurité

Effectuer uniquement les changements nécessaires à la demande.

Préserver le contenu non concerné et éviter les réécritures complètes inutiles.

Ne jamais supprimer silencieusement une règle, décision, référence, commentaire utile ou information métier.

Ne jamais inventer :

- fichier ;
- fonction ;
- API ;
- dépendance ;
- structure ;
- règle métier ;
- décision historique ;
- résultat de test ;
- contenu supposé.

Si une information manque, la rechercher dans le dépôt puis signaler clairement ce qui reste inconnu.

### Git

Préserver l’historique et le travail existant.

Avant un commit, vérifier au minimum :

```bash
git status
git diff
```

et si nécessaire :

```bash
git diff --staged
```

Sans autorisation explicite, ne jamais utiliser :

```text
push --force
git reset --hard
git clean -fd
git checkout -- .
git restore .
```

Ne pas réécrire l’historique partagé, supprimer une branche distante, écraser des modifications locales non commitées ou supprimer des fichiers uniquement pour nettoyer `git status`.

Privilégier des commits petits, cohérents et réversibles.

### Secrets

Ne jamais ajouter volontairement au dépôt des mots de passe, clés API, tokens, secrets ou données personnelles sensibles.

Respecter `.gitignore`, `.env` et `.env.example` lorsqu’ils existent.

Si un secret semble déjà versionné, le signaler sans le recopier inutilement.

---

## 7. Dépendances et technologies

Avant d’ajouter une dépendance :

- vérifier si le projet dispose déjà d’une solution ;
- vérifier son utilité réelle ;
- vérifier sa licence lorsque pertinent ;
- éviter les dépendances inutiles.

Ne jamais remplacer une technologie existante uniquement par préférence personnelle de l’agent.

Une modification importante de la pile technique doit être justifiée et validée lorsqu’elle est structurante.

---

## 8. Vérification et compte rendu

Après une modification, effectuer les vérifications pertinentes disponibles : tests, syntaxe, lint, compilation, validation, cohérence documentaire ou inspection du diff.

Ne jamais déclarer qu’un élément est testé, corrigé ou fonctionnel sans vérification réelle.

Utiliser clairement :

- **Vérifié** : un contrôle réel a été effectué ;
- **Semble cohérent** : conclusion issue de l’analyse ;
- **À tester** : aucune vérification suffisante n’a été effectuée.

À la fin d’une intervention, indiquer brièvement :

- ce qui a été modifié ;
- les vérifications effectuées ;
- les éventuels problèmes ;
- ce qui reste à vérifier.

## Règle finale

**Lire le minimum nécessaire.  
Vérifier avant de supposer.  
Modifier le minimum nécessaire.  
Ne pas inventer.  
Ne pas restructurer ou détruire sans autorisation lorsqu’elle est requise.  
La décision finale appartient au mainteneur.**
