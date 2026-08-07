# STRUCTURE — M_poste_de_pilotage
> Composition et structure du poste de pilotage

---

## Principe

Ce dossier reste centré sur l'interface utilisateur. Il ne remplace ni ne
duplique le suivi humain du projet, qui vit dans `docs/suivi_projet/`.

## À placer ici

- interface (web, locale, CLI, GUI de bureau, dashboard) ;
- vues et composants d'interface ;
- contrôleurs qui font le lien entre l'interface et le reste du projet ;
- maquettes éventuelles.

## À ne pas placer ici

- le suivi humain du projet : boîte à idées, tâches, décisions de suivi,
  avancement (→ `docs/suivi_projet/`) ;
- un changelog général du projet (→ `CHANGELOG.md` à la racine) ;
- la documentation générale (→ `docs/`) ;
- le cœur fonctionnel du projet (→ `M1_MODULE_PRINCIPAL/`).

## Relations avec les autres dossiers

L'interface peut afficher des informations issues d'autres modules, mais ne
doit pas devenir le lieu où ces informations sont décidées ou rédigées : la
décision et la rédaction humaine restent dans `docs/suivi_projet/` ; ce
dossier ne fait qu'afficher ou piloter.

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble.

