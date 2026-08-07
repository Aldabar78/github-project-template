# livre_technique

Statut : rempli (modèle).

Ce dossier accueille le livre technique du projet : la traduction concrète, en
architecture, du besoin et de la philosophie exposés dans le livre blanc.

## Distinction avec les autres niveaux de documentation

```text
Livre blanc              = pourquoi le projet existe (besoin, vision, philosophie)
Fondation documentaire   = quelles règles restent stables (docs/foundation_docs/)
Livre technique          = comment le projet est construit concrètement
Modules                  = implémentation réelle (M1_MODULE_PRINCIPAL/, etc.)
```

Le livre blanc explique une intention. Le livre technique traduit cette
intention en choix concrets : architecture, modules, flux de données,
dépendances, sécurité, déploiement.

## Contenu de ce dossier

```text
docs/livre_technique/
├── README.md                     (ce fichier)
└── LIVRE_TECHNIQUE_MODELE.md     (modèle à dupliquer et compléter par projet)
```

`LIVRE_TECHNIQUE_MODELE.md` est un **modèle générique**, à copier et à
compléter pour chaque projet dérivé de Fondation. Il ne contient aucun choix
technique déjà pris (langage, framework, base de données, hébergement) : ces
choix restent délibérément différés, conformément à la philosophie de
Fondation (voir le livre blanc, chapitre sur la philosophie de conception).

Ne pas inventer de choix technique non validé par le porteur du projet en
remplissant ce modèle : chaque section « À compléter » doit rester ouverte
tant qu'une décision réelle n'a pas été prise.

