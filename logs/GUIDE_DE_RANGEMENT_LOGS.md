# GUIDE DE RANGEMENT — logs

> Règles de rangement internes des journaux et traces.

---

## Principe

Les logs sont des traces de ce qui s'est passé, pas des décisions ni de la
documentation. Ils doivent rester séparés du reste du projet et traités avec
prudence côté sécurité.

## À placer ici

- journaux d'exécution ;
- rapports techniques générés automatiquement ;
- modèles ou exemples de format de log (sans donnée réelle).

## À ne pas placer ici

- des secrets, mots de passe, clés API ;
- des données personnelles réelles ;
- de la documentation générale (→ `docs/`) ;
- des décisions ou du suivi humain (→ `docs/suivi_projet/`).

## Règles de nommage

Un projet dérivé peut organiser ce dossier par date, par type de log ou par
composant, selon ses besoins réels — Fondation n'impose pas de convention de
nommage interne pour ce dossier.

## Relation avec `.gitignore`

Toujours vérifier que `.gitignore` exclut les vrais fichiers de logs générés
par le projet avant publication.

## Relations avec les autres dossiers

Voir `ORGANISATION_DU_PROJET.md` (racine) et `.github/SECURITY.md` pour les règles
générales de sécurité.

