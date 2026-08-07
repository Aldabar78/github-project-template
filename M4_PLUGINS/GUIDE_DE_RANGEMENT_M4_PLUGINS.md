# STRUCTURE — M4_PLUGINS
> Composition et structure des plugins

---

## Principe

Un plugin doit rester isolé autant que possible : ajoutable, retirable ou
remplaçable sans casser le cœur du projet.

## À placer ici

- un sous-dossier par plugin (`M4_PLUGINS/nom_du_plugin/`), si plusieurs
  plugins coexistent ;
- pour chaque plugin : son propre README expliquant son rôle, ses
  dépendances et comment l'activer ou le désactiver.

## À ne pas placer ici

- le cœur fonctionnel du projet (→ `M1_MODULE_PRINCIPAL/`) ;
- un module important mais non optionnel (→ `M2_MODULE_SECONDAIRE/` ou
  `M3_MODULE_COMPLEMENTAIRE/`).

## Règle d'isolation

Un plugin ne doit jamais modifier le cœur du projet directement. Toute
interaction doit passer par une interface claire et documentée. Un plugin
désactivé ne doit provoquer aucune erreur dans le reste du projet.

## Règles de nommage

Un sous-dossier de plugin porte le nom du plugin lui-même, en minuscules avec
underscores, sans préfixe numérique (contrairement aux répertoires principaux
du dépôt).

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) pour la vue d'ensemble.

