# START_HERE.md — Par où commencer avec Fondation

> Guide de première lecture pour utiliser Fondation comme base de projet.

---

## 1. Comprendre Fondation

Fondation est un socle de départ pour structurer, documenter et transmettre un projet.

Il fournit :

* une structure ;
* des règles ;
* des modèles ;
* une méthode ;
* des outils de génération et de contrôle documentaire.

Fondation ne remplace pas les décisions du porteur de projet.

La décision finale reste humaine.

---

## 2. Ordre conseillé pour un utilisateur

Pour découvrir et utiliser Fondation :

1. Cloner ce dépôt et ouvrir le dossier local.
   - `git clone https://github.com/Aldabar78/github-project-template.git`
   - `cd github-project-template`
2. Basculez sur la branche principale :
   - `git switch principal`
3. Lire `README.md`
4. Lire `START_HERE.md` (ce fichier)
5. Lire `QUICKSTART.md` pour un chemin direct vers la mise en route
6. Lire `docs/livre_blanc/LIVRE_BLANC_FONDATION.md`
7. Pour un parcours détaillé pas à pas, lire `guide_utilisateur/README.md`
8. Comprendre que :
   - `docs/suivi_projet/` sert au suivi humain du projet,
   - `M_poste_de_pilotage/` sert à l’interface ou au tableau de bord.
9. Choisir ou confirmer la licence du projet utilisateur
   (voir `docs/foundation_docs/GUIDE_LICENCES.md`)
10. Compléter les champs `À compléter`
11. Adapter les documents légaux de `docs/LEGAL_ET_CONFORMITE/`
12. Vérifier `.gitignore`
13. Conserver au maximum la structure initiale et retirer uniquement les dossiers qui ne servent pas au projet réel
14. Vérifier que la structure documentaire correspond bien au projet
15. Régénérer les fichiers `STRUCTURE_*.md` lorsque la structure ou le contenu inventorié du projet a changé

Les fichiers `STRUCTURE_*.md` réunissent désormais la représentation de la structure et l’inventaire lisible correspondant.

Il n’est donc plus nécessaire de maintenir parallèlement des fichiers `INVENTAIRE_*.md` séparés.

---

## 3. Points obligatoires avant publication

Avant de publier un projet basé sur Fondation, vérifier au minimum :

* [ ] Licence choisie ou confirmée
* [ ] Titulaire du copyright complété (`LICENSE`, `NOTICE`)
* [ ] Documents légaux adaptés et validés (`docs/LEGAL_ET_CONFORMITE/`)
* [ ] Données sensibles retirées
* [ ] `.gitignore` vérifié
* [ ] `README.md` mis à jour
* [ ] Structure documentaire cohérente avec le contenu réel
* [ ] Fichiers `STRUCTURE_*.md` cohérents avec l’état réel du dépôt
* [ ] Anciennes mentions provenant d’un autre projet vérifiées
  (voir `docs/foundation_docs/README_START_HERE.md` lorsqu’une mention de Gesyra subsiste)

---

## 4. Ce que Fondation fournit

Fondation fournit :

* une structure de départ ;
* une méthode documentaire ;
* des modèles réutilisables ;
* des règles de travail ;
* des outils de génération ;
* des outils de contrôle ;
* des repères pour les utilisateurs humains ;
* des repères pour les assistants IA.

Fondation ne garantit pas que le projet final est juridiquement, techniquement ou commercialement prêt.

Le porteur du projet reste responsable :

* des décisions ;
* des validations ;
* des adaptations ;
* de la conformité ;
* de la publication finale.

---

## 5. Pour Claude, ChatGPT ou un autre assistant IA

Lorsqu’un assistant IA travaille sur ce dépôt, `AGENTS.md` constitue la référence principale des règles applicables aux interventions assistées par IA.

`CLAUDE.md` sert de point d’entrée spécifique à Claude et renvoie vers `AGENTS.md`.

L’IA doit donc prendre connaissance de `AGENTS.md` avant toute intervention significative.

---

## 6. Ordre de lecture pour une IA

Une IA ne doit pas lire systématiquement l’ensemble du dépôt.

Elle doit commencer par obtenir une vue globale, puis ouvrir uniquement les fichiers nécessaires à la tâche demandée.

L’ordre de lecture recommandé est :

```text
AGENTS.md
    ↓
STRUCTURE_GENERALE.md
    ↓
documents réellement nécessaires à la tâche
```

### Étape 1 — `AGENTS.md`

`AGENTS.md` définit :

* les règles de travail ;
* les limites de l’assistant ;
* les règles Git ;
* les règles documentaires ;
* les exigences de validation humaine ;
* les principes de sécurité ;
* la méthode générale d’intervention.

### Étape 2 — `STRUCTURE_GENERALE.md`

`STRUCTURE_GENERALE.md` fournit à l’IA la vue globale du dépôt.

Il lui permet notamment d’identifier :

* les dossiers existants ;
* les fichiers présents ;
* leur emplacement ;
* l’organisation générale du projet ;
* les éléments potentiellement utiles à la tâche.

L’IA doit utiliser cette vue globale comme carte du dépôt avant d’ouvrir d’autres documents.

### Étape 3 — Documents nécessaires

À partir de `STRUCTURE_GENERALE.md`, l’IA identifie les fichiers réellement nécessaires à la demande.

Elle ouvre ensuite uniquement les éléments pertinents, par exemple :

* le fichier à modifier ;
* son `README.md` si nécessaire ;
* une règle spécifique ;
* un guide ;
* une architecture ;
* un ADR ;
* un script ;
* un fichier de configuration ;
* un test ;
* une documentation directement liée.

L’IA doit élargir sa lecture uniquement lorsqu’une dépendance, une incohérence ou la nature de la tâche le nécessite.

---

## 7. Ne pas lire inutilement les structures locales

Les fichiers :

```text
STRUCTURE_<DOSSIER>.md
```

fournissent une vue locale de certains dossiers.

Ils sont particulièrement utiles à un humain souhaitant consulter rapidement le contenu d’une partie du projet.

Pour une IA, leur lecture systématique serait généralement redondante puisque `STRUCTURE_GENERALE.md` contient déjà les informations nécessaires pour localiser les fichiers du dépôt.

L’IA ne doit donc pas ouvrir automatiquement tous les `STRUCTURE_<DOSSIER>.md`.

Elle peut consulter un fichier `STRUCTURE_<DOSSIER>.md` uniquement lorsqu’il apporte une information locale nécessaire qui n’est pas suffisamment disponible dans `STRUCTURE_GENERALE.md`, ou lorsque la tâche porte explicitement sur ce fichier.

---

## 8. Structure et inventaire

Fondation réunit désormais structure et inventaire lisible dans les fichiers :

```text
STRUCTURE_GENERALE.md
STRUCTURE_<DOSSIER>.md
```

Ces fichiers sont générés par :

```text
update_structures_inventaires.py
```

Ils décrivent l’état réel des fichiers et dossiers selon les règles du générateur.

### `STRUCTURE_GENERALE.md`

`STRUCTURE_GENERALE.md` constitue la vue globale du projet.

Il sert notamment :

* de carte générale du dépôt ;
* de point d’entrée technique pour une IA ;
* de vue d’ensemble pour un humain ;
* de représentation lisible de la structure réelle.

### `STRUCTURE_<DOSSIER>.md`

Les fichiers `STRUCTURE_<DOSSIER>.md` fournissent des vues locales destinées notamment à faciliter la consultation humaine des dossiers concernés.

Ils ne constituent pas une étape obligatoire supplémentaire dans le parcours normal d’une IA.

---

## 9. Fin des inventaires séparés

Il ne faut plus demander à un utilisateur ou à une IA de :

* lire « l’INVENTAIRE du dossier » comme s’il existait nécessairement un document distinct ;
* rechercher systématiquement un fichier `INVENTAIRE_*.md` ;
* créer un fichier `INVENTAIRE_*.md` pour chaque dossier ;
* mettre à jour manuellement un inventaire séparé ;
* maintenir parallèlement une structure et un inventaire décrivant les mêmes fichiers.

La structure et l’inventaire lisible sont désormais intégrés aux fichiers `STRUCTURE_*.md`.

Cette organisation évite les doublons documentaires et réduit le risque de divergence entre plusieurs représentations du même dossier.

---

## 10. Génération des fichiers de structure

Les fichiers `STRUCTURE_*.md` sont générés automatiquement par :

```text
update_structures_inventaires.py
```

Le mot « automatiquement » signifie ici que leur contenu est produit de manière déterministe par le script à partir de l’état réel du projet.

Ces fichiers ne doivent pas être reconstruits manuellement par une IA à la place du script.

Lorsqu’une modification change :

* l’arborescence ;
* les fichiers présents ;
* les dossiers ;
* ou tout autre élément pris en compte par le générateur ;

les fichiers de structure concernés doivent être régénérés avec le script prévu à cet effet.

L’exécution du script reste soumise aux règles de validation humaine définies dans `AGENTS.md`.

---

## 11. Pour économiser le contexte de l’IA

La documentation de Fondation est organisée pour permettre une lecture ciblée.

Une IA ne doit pas charger des dizaines de fichiers « au cas où ».

Elle doit utiliser :

```text
STRUCTURE_GENERALE.md
```

comme index technique du dépôt.

Elle peut ainsi déterminer quels documents sont utiles avant de les lire.

Cette méthode permet :

* de réduire les lectures inutiles ;
* d’éviter les informations redondantes ;
* de limiter la consommation de contexte ;
* de réduire la consommation de tokens ;
* de diminuer le risque de confusion entre documents actifs et historiques ;
* de concentrer l’analyse sur les sources réellement pertinentes.

La règle est simple :

> **Voir globalement, puis lire précisément.**

---

## 12. Pour un humain

Un utilisateur humain n’a pas nécessairement les mêmes besoins qu’une IA.

Les fichiers `STRUCTURE_<DOSSIER>.md` restent utiles pour naviguer facilement dans un dossier particulier.

Un humain peut donc utiliser :

```text
STRUCTURE_GENERALE.md
```

pour obtenir la vue globale, puis :

```text
STRUCTURE_<DOSSIER>.md
```

pour consulter plus confortablement une partie précise du projet.

Cette organisation locale est destinée à faciliter la lecture humaine sans imposer ces lectures supplémentaires aux assistants IA.

---

## 13. Règles de prudence pour une IA

Un assistant IA ne doit pas :

* renommer massivement des dossiers sans validation ;
* supprimer des fichiers sans validation ;
* supprimer des rapports historiques sans validation ;
* inventer une licence ;
* inventer une structure absente du dépôt ;
* inventer le contenu d’un fichier qu’il n’a pas lu ;
* considérer automatiquement un ancien document historique comme une règle active ;
* créer manuellement un fichier automatique à la place du générateur ;
* modifier manuellement la partie générée d’un fichier `STRUCTURE_*.md` afin de masquer un problème du script ;
* parcourir inutilement tout le dépôt lorsqu’une lecture ciblée suffit.

L’assistant doit d’abord examiner l’état réel du projet, puis intervenir uniquement sur les éléments nécessaires.

---

## 14. En cas d’incohérence

Lorsqu’une IA constate une incohérence entre :

* `STRUCTURE_GENERALE.md` ;
* un fichier présent sur le disque ;
* une documentation active ;
* une ancienne documentation ;
* une archive ;
* ou une instruction ;

elle ne doit pas choisir arbitrairement quelle version est correcte.

Elle doit :

1. identifier l’incohérence ;
2. vérifier les sources directement concernées ;
3. distinguer l’état réel de l’historique ;
4. signaler le problème ;
5. proposer une correction si nécessaire.

Les archives et documents historiques peuvent contenir volontairement des informations anciennes.

Ils ne doivent pas être réécrits automatiquement pour correspondre à l’état actuel.

---

## 15. Principe de lecture efficace

### Pour une IA

```text
AGENTS.md
    ↓
STRUCTURE_GENERALE.md
    ↓
fichiers nécessaires à la tâche
```

### Pour un humain

```text
README.md
    ↓
START_HERE.md
    ↓
STRUCTURE_GENERALE.md
    ↓
STRUCTURE_<DOSSIER>.md si utile
    ↓
documentation souhaitée
```

Les deux parcours répondent à des besoins différents.

L’IA privilégie une lecture ciblée et économique.

L’humain peut utiliser les vues locales pour faciliter sa navigation.

---

## 16. Règle simple

Court mais spécifique vaut mieux que long et vague.

Une IA doit commencer par la carte du projet avant d’ouvrir les documents détaillés.

Une structure générée qui ne correspond plus au dépôt réel doit être régénérée.

Une information fausse est pire qu’une information absente.

Éviter les doublons documentaires permet d’éviter les contradictions.

**Voir globalement, puis lire précisément.**

La clarté, la traçabilité et la responsabilité humaine comptent plus que la bureaucratie.
