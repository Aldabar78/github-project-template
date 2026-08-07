# STRUCTURE — docs
> Composition et structure de la documentation

---

## Principe

`docs/` distingue cinq sous-ensembles, chacun avec un rôle exclusif. Ne pas
mélanger leur contenu.

## À placer dans chaque sous-dossier

```text
docs/livre_blanc/         = vision, sens, objectifs du projet ("pourquoi")
docs/livre_technique/     = traduction technique du livre blanc ("comment")
docs/foundation_docs/     = règles documentaires, philosophie, décisions (ADR), glossaire
docs/LEGAL_ET_CONFORMITE/ = mentions légales, RGPD, conformité
docs/suivi_projet/        = suivi humain du projet (idées, tâches, décisions de suivi, avancement)
```

## Critère de routage rapide

- Une question de type « pourquoi ce projet existe » → `livre_blanc/`.
- Une question de type « comment c'est construit techniquement » →
  `livre_technique/`.
- Une règle durable, une décision d'architecture, un principe →
  `foundation_docs/` (et son registre ADR,
  `19_ARCHITECTURE_DECISIONS_0.md`, pour les décisions structurantes).
- Une obligation légale ou réglementaire → `LEGAL_ET_CONFORMITE/`.
- Une idée, une tâche, une décision de suivi courant, un état d'avancement →
  `suivi_projet/`.

## À ne pas faire

- Créer un second registre de décisions structurantes en dehors de
  `foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`.
- Confondre `suivi_projet/` (documentation, suivi humain) avec
  `M_poste_de_pilotage/` (interface utilisateur, hors de `docs/`).
- Dupliquer dans `docs/` une règle déjà posée ailleurs : y renvoyer plutôt.

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble du dépôt.

