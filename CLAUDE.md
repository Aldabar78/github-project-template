# CLAUDE.md

Ce fichier définit les règles de travail pour toute assistance IA (Claude ou autre) sur le dépôt Fondation.

## Identité du projet

- Le dépôt s'appelle github-project-template = **Fondation**.
- **Gesyra = logique, méthode, inspiration. Fondation = socle commun réutilisable pour plusieurs projets.**
- **Gesyni** est un ancien nom, hérité de l'historique du dépôt ; il doit être considéré comme obsolète, sauf dans les portions de contenu clairement historiques (voir `README.md`).
- Les modules `M1_MODULE_PRINCIPAL`, `M2_MODULE_SECONDAIRE`, `M3_MODULE_COMPLEMENTAIRE` sont un héritage direct de Gesyra. Leurs fichiers de repère (`README.md`, `ORGANISATION_*.md`) ont été corrigés pour ne plus mentionner « projet Gesyra » (voir `archives/fondation/rapports/RAPPORT_REMPLISSAGE_README_ORGANISATION_INVENTAIRES.md`) ; le contenu applicatif futur de ces modules devra rester cohérent avec cette correction.
- OpenMemo ou d'autres anciens prototypes doivent être considérés comme **historiques**, pas comme base active de Fondation.

### Règle de publication Fondation

github-project-template est le dépot Github

Fondation est le nom actif du projet.

Les mentions Gesyra, Gesyni, OpenMemo ou PROJECT_FOUNDATION_COMMON peuvent
subsister uniquement dans les documents historiques, les ADR, les rapports
de suivi (`archives/fondation/rapports/`) ou les zones explicitement
présentées comme héritage, inspiration ou matière première.

Elles ne doivent jamais créer l'impression que le projet actif publié porte
un autre nom que Fondation.

## Structure actuelle à respecter

Les noms de dossiers actifs sont :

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

Ne pas guider vers, ni réintroduire comme dossiers actifs, les anciens noms suivants
(présents dans une version antérieure du dépôt, absents de la version actuelle) :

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

Voir `ORGANISATION_DU_PROJET.md` pour le détail du rangement, et `STRUCTURE_GENERALE.md` pour l’état réel du projet et son inventaire technique lisible.

## Règle documentaire

- Les documents humains décrivent leur rôle réel : `GUIDE_DE_RANGEMENT_*`, `REGLES_*`, `METHODOLOGIE_*`, `ARCHITECTURE_*` ou autre nom explicite.
- Les fichiers `STRUCTURE_<DOSSIER>.md` décrivent l'arborescence et l'inventaire lisible, générés par `update_structures_inventaires.py`.

- `README.md` présente le dossier ; il ne remplace ni les règles humaines ni les fichiers automatiques.
- Tous les dossiers n’ont pas besoin du même nombre de documents humains. Les fichiers automatiques sont créés uniquement selon les règles et seuils de leurs scripts.
- Ne jamais créer, renommer ou remplir manuellement un fichier automatique à la place des scripts.
- Les mots « automatique » et « généré » désignent une production déterministe par les scripts Python fournis avec Fondation, déclenchée manuellement par l’utilisateur ou par une automatisation technique.
- Aucun tri, classement, déplacement, renommage ou choix documentaire ne doit être confié à une IA pour produire ces fichiers.
- Les scripts décrivent uniquement l’état réel des fichiers et dossiers ; ils ne prennent aucune décision documentaire.
- Ne pas exécuter les scripts sans validation humaine explicite.
- Voir `ORGANISATION_DU_PROJET.md`, section « Règle documentaire Fondation », pour le détail complet.

## Règles de sécurité Git

- Ne jamais renommer massivement ou supprimer des fichiers sans validation humaine explicite.
- Ne jamais réécrire l'historique Git (pas de `rebase -i` destructif, pas d'`amend` sur des commits déjà partagés, pas de réécriture de branches existantes).
- Ne jamais faire de `push --force`.
- Ne jamais modifier `main` directement sans validation humaine préalable.

## Méthode de travail

- Avant toute modification importante : expliquer le plan et attendre la validation humaine avant d'agir.
- Toujours privilégier des commits petits, lisibles, organisés par sujet.
- Toujours vérifier `git status` et `git diff` avant chaque commit.
- Ne jamais inventer une structure qui ne provient pas d'une source validée par le mainteneur du projet : en cas de doute, proposer et attendre validation plutôt que décider seul.

## Documentation

- La documentation officielle future doit être ajoutée dans le dossier `docs/`.
- Elle ne doit jamais écraser ou remplacer `README.md`.
