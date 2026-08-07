# README — Documentation fondatrice universelle

> Statut : modèle universel à adapter et valider dans chaque projet

## Objectif

Le répertoire `docs/foundation_docs/` rassemble les documents qui permettent de définir, construire, piloter, contrôler, transmettre et clôturer un projet de manière explicite.

Il peut servir à un projet :

- logiciel ou technique ;
- documentaire ou éditorial ;
- commercial ou entrepreneurial ;
- associatif ou collectif ;
- culturel, pédagogique ou scientifique ;
- événementiel ;
- matériel ou immobilier ;
- institutionnel ;
- personnel ou professionnel.

Les fichiers constituent une **boîte à outils documentaire**. Ils ne doivent pas tous être remplis mécaniquement. Chaque projet conserve, adapte, fusionne ou écarte les documents selon sa taille, ses risques, ses obligations et son fonctionnement réel.

## Principe général

> Un document n'est utile que s'il aide à comprendre, décider, agir, vérifier, transmettre ou protéger.

La documentation ne doit pas devenir une fin en soi. Elle doit rester proportionnée au projet et suffisamment claire pour être comprise par les personnes concernées, aujourd'hui comme plus tard.

## Ce que contient le répertoire

Le corpus couvre notamment :

- la vision, les principes et le résultat attendu ;
- l'architecture et les modèles de données ;
- les registres, interfaces, extensions et échanges ;
- la sécurité, les licences, les dépendances et les tests ;
- la qualité, les décisions et les check-lists ;
- la roadmap, le parking, le glossaire et la chronologie ;
- la gouvernance, les droits des personnes et les contenus sensibles ;
- l'intelligence artificielle ;
- la cessation, l'archivage et la transmission du projet.

## Par où commencer

Pour une première lecture :

1. `README_START_HERE.md` — démarrage rapide selon le besoin ;
2. `99_PHILOSOPHIE_DE_LA_CONNAISSANCE.md` — fondements et intention ;
3. `01_CONSTITUTION_0.md` — principes et limites fondamentales ;
4. `03_RESULTAT_ATTENDU_0.md` — résultat recherché ;
5. `04_ARCHITECTURE_0.md` — organisation générale ;
6. `00_INDEX.md` — ordre de lecture complet et carte d'autorité.

`00_INDEX.md` doit être mis à jour en dernier lorsque le corpus est stabilisé.

## Trois niveaux de documentation

### Niveau 1 — indispensable

Pour un petit projet, commencer au minimum par :

- `01_CONSTITUTION_0.md` ;
- `03_RESULTAT_ATTENDU_0.md` ;
- `04_ARCHITECTURE_0.md` ;
- `24_ROADMAP_0.md` ;
- `25_PARKING_0.md` ;
- `35_GOUVERNANCE_0.md` si plusieurs personnes participent.

### Niveau 2 — recommandé

Ajouter selon les besoins :

- risques, sécurité et données ;
- décisions structurantes ;
- dépendances et fournisseurs ;
- tests et portes qualité ;
- interfaces et modèles de données ;
- changelog, timeline et registres.

### Niveau 3 — spécialisé

Certains fichiers ne sont utiles que dans des contextes particuliers :

- `17_CONVENTIONS_DE_CODAGE_0.md` pour un projet comportant du code ;
- `31_CLI_SPEC_0.md` pour une interface en ligne de commande ;
- `32_CHARTE_CONFIANCE_PLUGINS_0.md` pour des composants tiers ;
- `33_RGPD_ET_MENTIONS_LEGALES_0.md` pour les données personnelles ou la publication d'un service ;
- `36_MODERATION_0.md` pour les espaces de contribution ou de participation ;
- `37_CONTENUS_SENSIBLES_0.md` lorsque des informations à risque sont manipulées.

Un fichier non applicable peut être conservé comme modèle, marqué `non applicable` avec justification, ou retiré du projet dérivé.

## Statuts possibles

Chaque projet définit son propre système de statut. Un système simple peut utiliser :

- `V0 — pré-rempli` : contenu préparé mais non validé ;
- `V1 — à valider` : contenu suffisamment complet pour examen ;
- `V2 — confirmé` : contenu validé et applicable ;
- `à modifier` : changement identifié ;
- `à vérifier` : information incertaine ou preuve manquante ;
- `final` : livrable clôturé pour le périmètre annoncé ;
- `archivé` : document conservé mais non actif.

Le statut doit décrire l'état réel du document, pas donner une impression artificielle d'avancement.

## Sources d'autorité

Une règle importante ne doit avoir qu'une seule source d'autorité.

Lorsqu'un autre document évoque la même règle, il doit :

- renvoyer vers le document d'autorité ;
- résumer sans modifier le sens ;
- signaler explicitement toute divergence.

Les décisions remplacées doivent rester traçables dans `19_ARCHITECTURE_DECISIONS_0.md`, le changelog ou les archives appropriées.

## Documents universels et adaptation locale

Les fichiers fournis sont des modèles. Ils doivent être adaptés :

- au pays et au cadre juridique ;
- au secteur d'activité ;
- aux personnes concernées ;
- aux outils réellement utilisés ;
- aux risques et ressources disponibles ;
- aux engagements réellement pris.

Les modèles juridiques, RGPD, contractuels ou de conformité sont fournis à titre indicatif. Ils doivent être contrôlés, adaptés et validés avant publication ou utilisation réelle.

## Travail avec une intelligence artificielle

Une IA peut aider à :

- pré-remplir les modèles ;
- repérer les incohérences et doublons ;
- proposer des formulations ;
- comparer des versions ;
- générer des inventaires ;
- préparer des check-lists.

Elle ne remplace pas :

- la décision humaine ;
- la vérification des faits ;
- la validation juridique, métier, financière ou technique ;
- le consentement des personnes ;
- la responsabilité du porteur du projet.

Voir `20_CHARTE_IA_0.md` et `INSTRUCTIONS_POUR_CLAUDE.md`.

## Fichiers de repérage

Quatre documents structurent le répertoire :

- `README.md` — explique le rôle et l'utilisation du corpus ;
- `README_START_HERE.md` — propose un démarrage rapide ;
- `METHODOLOGIE_FOUNDATION_DOCS.md` — explique l'organisation logique ;
- `STRUCTURE_FOUNDATION_DOCS.md` — liste ce qui existe réellement ;
- `00_INDEX.md` — donne l'ordre de lecture et les sources d'autorité.

## Balises automatiques

Les fichiers de structure générés par `update_structures_inventaires.py` peuvent contenir des blocs régénérables :

```text
<!-- STRUCTURE_AUTO_DEBUT -->
<!-- STRUCTURE_AUTO_FIN -->
```

Seul le contenu situé entre les balises peut être remplacé automatiquement. Les explications et règles placées en dehors des balises restent manuelles.

## Règles de maintenance

Lorsqu'un fichier est ajouté, supprimé, renommé ou déplacé :

1. vérifier les liens entre documents ;
2. actualiser l'inventaire ;
3. actualiser la structure logique ;
4. mettre à jour l'index si la source d'autorité ou l'ordre de lecture change ;
5. consigner le changement lorsque celui-ci est significatif.

Éviter :

- les doublons ;
- les anciennes versions non identifiées ;
- les fichiers aux noms ambigus ;
- les règles contradictoires ;
- les exemples spécifiques présentés comme universels ;
- les documents créés uniquement pour remplir une numérotation.

## Critère de réussite

Le répertoire remplit son rôle lorsqu'une personne qui découvre le projet peut :

- comprendre ce que le projet cherche à accomplir ;
- savoir où trouver la règle faisant autorité ;
- distinguer ce qui est décidé, prévu, proposé ou abandonné ;
- identifier les responsabilités, risques et prochaines étapes ;
- reprendre ou transmettre le projet sans dépendre uniquement de la mémoire de ses auteurs.

## Références

- `00_INDEX.md`
- `README_START_HERE.md`
- `METHODOLOGIE_FOUNDATION_DOCS.md`
- `STRUCTURE_FOUNDATION_DOCS.md`
- `01_CONSTITUTION_0.md`
- `20_CHARTE_IA_0.md`
- `23_CHECKLISTS_0.md`
- `26_GLOSSAIRE.md`
