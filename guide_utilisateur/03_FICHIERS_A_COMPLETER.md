# Fichiers à compléter

> Ce que remplir en priorité, et ce qu'il vaut mieux ne pas toucher au début.

---

## Priorité 1 — à adapter dès le départ

- `README.md` — nom, description, structure de votre projet.
- `START_HERE.md` — adapter si votre parcours de démarrage diffère.
- `CLAUDE.md` et `AGENTS.md` — règles de travail pour un assistant IA sur
  votre projet.
- `CHANGELOG.md` — reprendre à zéro ou continuer, selon votre choix (voir
  `08_FAQ.md`).
- `LICENSE` — choisir la licence de votre projet (voir
  `05_LICENCE_ET_SIGNATURE.md`).
- `NOTICE`, si vous le conservez — adapter les mentions d'attribution.

## Priorité 2 — à adapter selon vos besoins réels

- Les documents de `docs/` propres à votre projet : `docs/livre_blanc/`,
  `docs/livre_technique/`.
- Les fichiers de repère de chaque module que vous utilisez réellement
  (`README.md`, `ORGANISATION_*.md`, `STRUCTURE_*.md` de
  `M1_MODULE_PRINCIPAL/` et des autres modules choisis).
- `structure_site_internet/`, si votre projet a un site internet ou une
  base de données — sinon, ce dossier peut rester vide ou être retiré.
- `logs/`, `tests/`, selon l'usage réel que vous en ferez.

## À ne pas modifier au début

- Le registre ADR (`docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`) —
  documente des décisions passées de Fondation, pas de votre projet. Vous
  créerez vos propres ADR si besoin, plutôt que de modifier celles-ci.
- Les rapports de suivi (`archives/fondation/rapports/`) — historique de
  construction de Fondation, à conserver ou retirer en bloc, pas à modifier
  au cas par cas.
- Les documents historiques propres à Fondation
  (`docs/foundation_docs/`) — sauf besoin clair et réfléchi.
- Les fichiers de traçabilité en général, sauf besoin clair.

## Méthode conseillée

Ne cherchez pas l'exhaustivité dès le premier commit. Complétez la priorité
1, faites un commit, puis avancez sur la priorité 2 au fil de l'avancement
réel de votre projet. Un champ encore marqué « À compléter » n'est pas un
problème tant que ce n'est pas oublié avant publication — voir
`07_CHECKLIST_AVANT_PREMIER_COMMIT.md`.
