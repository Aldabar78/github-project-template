# QUICKSTART — Fondation

Ce fichier donne le chemin le plus court pour démarrer un projet à partir de Fondation.

## 1. Préparer le dépôt

1. Cloner le dépôt :
   - `git clone https://github.com/Aldabar78/github-project-template.git`
2. Ouvrir le dossier cloné :
   - `cd github-project-template`
3. Vérifier ou basculer sur la branche principale :
   - `git switch principal`
4. Contrôler l’état du dépôt :
   - `git status`

## 2. Choisir votre mode d’utilisation

- **Dépôt de référence complet** : vous gardez toute la méthode et l’historique.
- **Base de départ pour un projet** : vous adaptez, nettoyez et ne conservez que ce qui est utile.

## 3. Conserver au maximum, retirer uniquement si inutile

Priorité haute :

- `README.md`
- `START_HERE.md`
- `ORGANISATION_DU_PROJET.md`
- `STRUCTURE_GENERALE.md`
- `foundation_project.yaml`
- `.gitignore`
- `LICENSE`
- `AGENTS.md`

Par défaut, gardez la structure initiale complète.
Ne retirez un dossier que si vous avez vérifié qu’il ne sera pas utile au projet.

Optionnel selon besoin :

- `docs/`
- `docs/suivi_projet/`
- `tests/`
- `M1_MODULE_PRINCIPAL/` à `M4_PLUGINS/`
- `M_poste_de_pilotage/` (interface ou tableau de bord)
- `structure_site_internet/`

Historique / à conserver seulement si pertinent :

- `archives/`
- `logs/`
- `.github/`

## 4. Compléter en priorité

1. `foundation_project.yaml` : renseigner le dépôt, le projet, les contacts et la gouvernance.
2. `README.md` : expliquer ce que ce dépôt offre et comment il doit être utilisé.
3. `.gitignore` : activer les exclusions nécessaires au projet réel.
4. `LICENSE` / `NOTICE` : vérifier la licence et le titulaire du copyright.

## 4. Adapter la structure

- Conserver au maximum la structure initiale et retirer uniquement les dossiers qui ne servent vraiment pas au projet.
- Ne conservez pas des éléments historiques qui ajoutent du bruit sans valeur.
- Garder les documents de méthode seulement si cela apporte de la valeur.

## 5. Valider avant publication

- vérifier que les mentions historiques de `Gesyra` ou `Gesyni` sont bien limitées aux archives ou aux explications d’héritage.
- s’assurer que `foundation_project.yaml` reflète la branche et le dépôt réel.
- exécuter `python update_structures_inventaires.py --apply` si l’arborescence a changé.
- relire `README.md` et `START_HERE.md` pour qu’ils correspondent au projet réel.
- vérifier que la branche active est `principal` si vous travaillez sur le dépôt original.
