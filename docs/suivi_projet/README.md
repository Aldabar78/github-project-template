# suivi_projet

Ce dossier accueille le **suivi humain d'un projet dérivé de Fondation** :
idées non tranchées, tâches validées, avancement réel, décisions de suivi
courant.

Les fichiers ci-dessous sont des **gabarits neutres**, prêts à être remplis
par votre projet. Ils ne contiennent aucun historique : c'est à vous de les
alimenter au fil de l'eau.

```text
docs/suivi_projet/
├── README.md
├── BOITE_A_IDEES.md
├── IDEES_VALIDEES_TODO.md
├── SUIVI_PROJET.md
└── DECISIONS.md
```

| Fichier | Rôle |
|---|---|
| `BOITE_A_IDEES.md` | idées libres, non validées |
| `IDEES_VALIDEES_TODO.md` | idées retenues qui deviennent des tâches |
| `SUIVI_PROJET.md` | avancement réel du projet |
| `DECISIONS.md` | décisions de suivi courant, arbitrages et raisons des choix de travail |

## Historique de construction de Fondation

Le suivi et les rapports produits pendant la construction de Fondation
elle-même (chantiers, migrations, restructurations) ne font pas partie du
parcours d'un projet dérivé. Ils ont été archivés, hors du chemin de lecture
principal, et restent consultables :

- suivi historique de Fondation : `archives/fondation/suivi_projet/`
- rapports de chantier historiques : `archives/fondation/rapports/`

## Ne pas confondre avec un autre élément de pilotage

**`M_poste_de_pilotage/`** est l'interface utilisateur ou le futur tableau de
bord du projet ou du programme — pas la mémoire humaine du suivi. Le suivi
humain (idées, tâches, décisions, avancement) reste ici, dans la documentation,
pas dans le poste de pilotage.

## Checklist de complétion de Fondation

Vous pouvez créer un fichier `00_SUIVI_COMPLETION_FONDATION.md` si vous souhaitez
suivre l'avancement du *remplissage* document par document de votre projet dérivé
de Fondation (« pas encore fait / en cours / validé / sans objet »). Ce fichier
n'est pas fourni par Fondation : c'est un outil complémentaire optionnel que vous
pouvez créer selon votre besoin.

## Décisions structurantes vs décisions de suivi courant

`DECISIONS.md` dans ce dossier ne contient que des décisions de **suivi
courant** (arbitrages de travail, priorités). Les décisions **structurantes et
durables** (philosophie, architecture, choix qui engagent le projet dans le
temps) méritent un document dédié — par exemple un registre de décisions
d'architecture (ADR). En cas de doute sur où consigner une décision, elle va
dans une décision structurante, pas ici.
