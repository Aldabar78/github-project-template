# Module complémentaire — Site internet + Base de données

Ce module est **autonome**. Il n'est pas encore intégré à un projet.

Il pourra être ajouté plus tard à un « Projet Fondation » existant, comme un bloc que l'on vient poser à côté des autres.

Ce module ne construit pas encore le site et ne crée pas encore la base de données.
Il prépare seulement un cadre propre, lisible et réutilisable pour les projets qui en auront besoin.

Il vaut mieux prévoir un répertoire qui ne servira pas tout de suite que devoir réparer plus tard une structure où un élément essentiel a été oublié.

## Pour qui est fait ce module

Pour toute personne qui veut, un jour, faire construire ou construire elle-même :

- un site internet ;
- avec une base de données ;
- une partie visible par tout le monde (espace public) ;
- une partie réservée (espace privé / administration) ;
- un minimum de sécurité, de logs et de préparation RGPD.

Vous n'avez pas besoin d'être développeur pour lire ce module. Il est écrit pour être compris par tout le monde.

## Ce que ce module contient déjà

- une structure complète de dossiers ;
- dans chaque dossier important, un `README.md` humain et les fichiers automatiques `STRUCTURE_<DOSSIER>.md` générés par `update_structures_inventaires.py` ;
- des règles générales sur les logs, les erreurs, la sécurité et le RGPD ;
- une checklist avant mise en ligne ;
- une liste des décisions techniques à prendre plus tard.

## Ce que ce module ne contient pas (volontairement)

- aucun vrai code de site internet ;
- aucune vraie base de données ;
- aucun mot de passe réel ;
- aucune clé API réelle ;
- aucune donnée personnelle réelle ;
- aucun choix de langage de programmation, de framework, ou d'hébergeur.

Ces choix sont volontairement laissés pour plus tard (voir `DECISIONS_A_PRENDRE_PLUS_TARD.md`).

## Par où commencer si vous n'y connaissez rien

Voir `GUIDE_DEMARRAGE_DEBUTANT.md`. C'est le point de départ conseillé.

## Comment ce module s'articule

1. Lire `README_DOCS_MODULE.md` (ce fichier) et `GUIDE_DEMARRAGE_DEBUTANT.md`.
2. Lire `ARCHITECTURE_DOCS_MODULE.md` pour comprendre la logique générale.
3. Parcourir `base_de_donnees/` et `site_internet/`.
4. Garder `DECISIONS_A_PRENDRE_PLUS_TARD.md` sous la main pour le jour où un vrai choix technique devra être fait.
5. Utiliser `CHECKLIST_AVANT_MISE_EN_LIGNE.md` avant toute publication d'un vrai site.

---

## Signature Aldabar

La signature officielle du projet est définie dans `SIGNATURE_ALDABAR.md`.
