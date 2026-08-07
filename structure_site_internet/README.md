# Module optionnel — Site internet + base de données

Ce module fait partie du dépôt Fondation. Il est intégré comme dossier optionnel à la racine du dépôt :

`structure_site_internet/`

Un projet dérivé de Fondation peut l’utiliser tel quel, l’adapter ou l’ignorer entièrement s’il n’a pas besoin de site internet ni de base de données.

Ce module ne construit pas de site et ne crée pas de base de données. Il prépare un cadre propre, lisible et réutilisable pour les projets qui en auront besoin.

Il vaut mieux prévoir un emplacement clair dès le départ que devoir reconstruire plus tard une structure devenue confuse.

## Pour qui est fait ce module

Ce module est destiné à toute personne qui souhaite, un jour, construire ou faire construire :

- un site internet ;
- une base de données ;
- une partie visible par tout le monde ;
- une partie réservée ou administrative ;
- une organisation minimale pour la sécurité, les logs, les erreurs et le RGPD.

Vous n’avez pas besoin d’être développeur pour lire ce module. Il est écrit pour être compris par tout le monde.

## Ce que ce module contient déjà

Ce module contient :

- une structure de dossiers pour organiser un site internet et une base de données ;
- des fichiers de repère pour expliquer le rôle des principaux dossiers ;
- des règles générales sur les logs, les erreurs, la sécurité et le RGPD ;
- une checklist avant mise en ligne ;
- une liste des décisions techniques à prendre plus tard.

Selon l’évolution du projet, certains dossiers peuvent contenir un `README.md`, un fichier d’inventaire ou un document de structure plus détaillé.

## Ce que ce module ne contient pas volontairement

Ce module ne contient pas :

- de vrai code de site internet ;
- de vraie base de données ;
- de mot de passe réel ;
- de clé API réelle ;
- de donnée personnelle réelle ;
- de choix imposé de langage de programmation ;
- de choix imposé de framework ;
- de choix imposé d’hébergeur.

Ces choix sont volontairement laissés pour plus tard. Voir :

`DECISIONS_A_PRENDRE_PLUS_TARD.md`

## À quoi sert ce module

Ce module sert à poser une base d’organisation.

Il aide à ne pas oublier les zones importantes d’un projet web :

- espace public ;
- espace privé ;
- administration ;
- configuration ;
- sécurité ;
- mentions légales ;
- RGPD ;
- logs et erreurs ;
- tests ;
- déploiement ;
- base de données éventuelle ;
- sauvegardes ;
- imports et exports.

Il ne remplace pas le travail d’un développeur, mais il aide à mieux préparer ce travail.

## Par où commencer si vous n’y connaissez rien

Commencez par lire :

`GUIDE_DEMARRAGE_DEBUTANT.md`

C’est le point de départ conseillé pour comprendre le module sans connaissance technique.

## Comment utiliser ce module

1. Lire `README.md`, c’est-à-dire ce fichier.
2. Lire `GUIDE_DEMARRAGE_DEBUTANT.md`.
3. Lire `ARCHITECTURE_STRUCTURE_SITE_INTERNET.md` pour comprendre la logique générale.
4. Parcourir les dossiers `site_internet/` et `base_de_donnees/`.
5. Garder `DECISIONS_A_PRENDRE_PLUS_TARD.md` sous la main pour le moment où un vrai choix technique devra être fait.
6. Utiliser `CHECKLIST_AVANT_MISE_EN_LIGNE.md` avant toute publication d’un vrai site.

## Attention aux fichiers sensibles

Les dossiers prévus pour les logs, les erreurs, les accès, les sauvegardes, les fichiers privés ou les données personnelles peuvent exister dans la structure.

Mais leur contenu réel ne doit pas être publié dans Git.

Avant toute publication, vérifiez que le `.gitignore` protège correctement les contenus sensibles du projet réel.

---

Ce projet est né de la conviction que notre travail prend de la valeur lorsqu’il est partagé.

Utilisez-le, améliorez-le, partagez-le et transmettez-le à votre tour.

**« Le savoir grandit lorsqu’il est partagé. »**  
**— Aldabar**