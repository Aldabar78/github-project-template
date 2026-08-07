# docs

Documentation officielle du dépôt Fondation.

Ce dossier regroupe cinq sous-ensembles :

```text
docs/
├── foundation_docs/       — règles documentaires et documents d'autorité (vision, architecture, principes, ADR)
├── LEGAL_ET_CONFORMITE/   — mentions légales, conformité, RGPD
├── livre_blanc/           — vision, sens, objectifs du projet
├── livre_technique/       — traduction technique du livre blanc
└── suivi_projet/          — suivi humain du projet
```

## `foundation_docs/`

Documents de référence fondateurs du projet (principes, architecture, roadmap, glossaire,
conventions, registre ADR). Contient des documents hérités de la logique Gesyra, utilisés comme base de
méthode et d'inspiration.

## `LEGAL_ET_CONFORMITE/`

Documents légaux et de conformité, séparés en `01_DOCUMENTS_PUBLICS/` (destinés à être
publiés ou adaptés) et `02_CONFORMITE_INTERNE/` (documents internes de suivi et de preuve).
Voir `LEGAL_ET_CONFORMITE/README.md` pour le détail.

## `livre_blanc/`

Explique **pourquoi** le projet existe : besoin, vision, philosophie de conception.
Contient `LIVRE_BLANC_FONDATION.md`.

## `livre_technique/`

Traduit le livre blanc en architecture concrète : **comment** le projet est construit.
Contient `LIVRE_TECHNIQUE_MODELE.md`, un modèle générique à dupliquer et compléter par
projet dérivé — aucun choix technique (langage, framework, base de données, hébergement)
n'y est imposé.

## `suivi_projet/`

Suivi humain du projet Fondation lui-même : boîte à idées, tâches validées, avancement
réel, décisions de suivi courant. À ne pas confondre avec `M_poste_de_pilotage/`, qui est
l'interface utilisateur ou le tableau de bord — pas la mémoire humaine du suivi.

