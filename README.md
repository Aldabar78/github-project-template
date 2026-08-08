# Fondation

## Présentation

**Fondation** est un dépôt GitHub commun destiné à servir de structure de départ pour organiser des projets propres, lisibles et transmissibles.

Ce dépôt n’est pas un modèle minimal.  
Il est pensé comme un **contenant complet**, avec plusieurs espaces déjà prévus pour accueillir les besoins possibles d’un projet :

- documentation fondatrice ;
- documents légaux ;
- modules principaux ;
- plugins ;
- poste de pilotage ;
- site internet éventuel ;
- base de données éventuelle ;
- tests ;
- logs ;
- consignes pour les assistants IA.

Tous les dossiers ne seront pas forcément utilisés dans chaque projet.  
Ce n’est pas un problème.

L’objectif est d’avoir dès le départ une structure claire, complète et compréhensible, même si certaines parties restent vides ou inutilisées selon le projet.

---

## Intention du dépôt

Fondation sert à éviter de repartir de zéro à chaque nouveau projet.

Il propose un cadre général dans lequel chaque élément a sa place.

La logique est simple :

> Un dossier = une responsabilité.

Le but n’est pas d’obliger tous les projets à utiliser toute la structure.  
Le but est de prévoir un contenant propre pour que le projet puisse évoluer sans devenir confus.

Un petit projet pourra ignorer certains dossiers.  
Un projet plus complet pourra les utiliser progressivement.

---

## Utiliser Fondation pour démarrer un projet

Pour un chemin encore plus direct, voir :

[`QUICKSTART.md`](QUICKSTART.md)

### Démarrage rapide

1. Cloner le dépôt et ouvrir le bon dossier.
   - `git clone https://github.com/Aldabar78/github-project-template.git`
   - `cd github-project-template`
2. Basculez sur la branche principale :
   - `git switch principal`
3. Choisir si vous utilisez Fondation comme :
   - un dépôt de référence complet, ou
   - une base de départ pour votre projet.
4. Conserver au maximum la structure initiale et ne retirer que les dossiers qui ne sont clairement pas utiles.
5. Compléter d’abord : `foundation_project.yaml`, `README.md`, `.gitignore`, `LICENSE` et la licence.
6. Si la structure du dépôt change, régénérez les inventaires : `python update_structures_inventaires.py --apply`

### Que garder dans un projet dérivé ?

| Dossier | Rôle | Statut conseillé |
|---|---|---|
| `README.md`, `START_HERE.md`, `AGENTS.md`, `ORGANISATION_DU_PROJET.md`, `STRUCTURE_GENERALE.md` | Documents d’orientation | recommandé |
| `foundation_project.yaml` | Configuration structurée du projet | recommandé |
| `docs/` | Documentation officielle et légale | recommandé sauf si projet très minimal |
| `docs/suivi_projet/` | Suivi humain du projet (idées, tâches, décisions, avancement) | recommandé si vous gardez le suivi dans le dépôt |
| `M_poste_de_pilotage/` | Interface utilisateur ou tableau de bord du projet | optionnel selon besoin |
| `guide_utilisateur/` | Guide d’adaptation du template | optionnel |
| `M1_MODULE_PRINCIPAL/` à `M4_PLUGINS/`, `structure_site_internet/`, `tests/` | Espaces réservés au contenu projet | optionnel selon besoin |
| `archives/`, `logs/`, `.github/` | Historique, traces, contribution | historique / à conserver seulement si utile |

### Fichiers clés à connaître

- `README.md` : présentation du dépôt et du modèle.
- `START_HERE.md` : premier parcours conseillé.
- `AGENTS.md` : règles d’usage pour les assistants IA.
- `ORGANISATION_DU_PROJET.md` : organisation et rangement du dépôt.
- `STRUCTURE_GENERALE.md` : inventaire automatique de l’arborescence.
- `foundation_project.yaml` : configuration structurée du projet.
- `.gitignore` : exclusions à adapter pour un projet réel.
- `update_structures_inventaires.py` : script pour régénérer les inventaires de structure.
- `guide_utilisateur/` : guide d’adaptation du template.

Un guide pratique est disponible ici :

[`guide_utilisateur/`](guide_utilisateur/)

Ce dossier aide à transformer Fondation en base de nouveau projet :

- par où commencer ;
- quels fichiers compléter ;
- comment adapter le nom, la licence et la signature ;
- comment gérer `.gitignore` ;
- comment utiliser Fondation avec Claude ou une autre IA.

Une fois votre projet adapté, vous pouvez :

- conserver `guide_utilisateur/` comme aide ;
- le supprimer ;
- ou l’ignorer dans votre propre dépôt si vous ne souhaitez pas le publier avec votre projet.

`guide_utilisateur/` n’est pas une partie obligatoire d’un projet dérivé de Fondation.  
C’est un outil de démarrage, pas une dépendance du template.

> Les inventaires et structures du projet peuvent être générés par les scripts Python fournis avec Fondation, lancés manuellement ou par une automatisation technique. Cette génération décrit l’arborescence réelle et ne repose sur aucun tri ni aucune décision d’une IA.

---

## Fondation, Gesyra et Gesyni

Dans ce dépôt :

```text
Fondation = le socle commun réutilisable pour organiser des projets.
Gesyra    = nom et méthode historiques ayant inspiré Fondation.
Gesyni    = ancien nom historique, à ne pas utiliser comme identité active.
Seules les mentions historiques de Gesyra et Gesyni sont admises dans des documents d’héritage ou des archives.