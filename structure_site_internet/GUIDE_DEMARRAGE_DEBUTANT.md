# Guide de démarrage — pour quelqu'un qui n'y connaît rien

Ce guide s'adresse à une personne qui n'a jamais construit de site internet et qui ne sait pas par où commencer.

## Vous n'avez rien à coder maintenant

Ce module n'est pas un site internet. C'est un rangement, préparé à l'avance, pour qu'un futur site (fait par vous, ou par quelqu'un que vous engagez) ne parte pas dans tous les sens.

Personne ne construit une maison sans plan. Ce module est le plan des pièces, avant même de savoir quels matériaux seront utilisés.

## Les 5 questions à vous poser avant tout

1. **À quoi va servir le site ?** (vitrine, boutique, association, blog, outil interne...)
2. **Qui doit pouvoir le voir ?** (tout le monde, ou seulement certaines personnes)
3. **Qui doit pouvoir le modifier ?** (vous seul, une équipe, des utilisateurs inscrits)
4. **Le site va-t-il stocker des informations sur des personnes ?** (noms, e-mails, adresses...) Si oui, le RGPD s'applique.
5. **Avez-vous déjà un nom de domaine et un hébergement, ou pas encore ?**

Il n'est pas grave de ne pas avoir de réponse tout de suite. C'est justement le rôle de `DECISIONS_A_PRENDRE_PLUS_TARD.md` de garder ces questions en attente sans les perdre.

## Dans quel ordre lire ce module

1. `GLOSSAIRE_SIMPLE.md` — pour comprendre les mots utilisés.
2. `SYNTHESE_MODULE_SITE_BD.md` — pour comprendre pourquoi chaque grande partie existe.
3. `ARCHITECTURE_STRUCTURE_SITE_INTERNET.md` — pour voir le plan d'ensemble.
4. `site_internet/README.md` puis `base_de_donnees/README.md`.
5. `CHECKLIST_AVANT_MISE_EN_LIGNE.md` — à garder pour le jour de la mise en ligne réelle.

## Ce qu'il ne faut jamais faire, même en débutant

- ne jamais mettre un vrai mot de passe dans un fichier texte ou dans ce module ;
- ne jamais publier un site sans mentions légales si la loi les exige ;
- ne jamais publier un site qui collecte des données personnelles sans en informer les visiteurs ;
- ne jamais faire confiance à un formulaire sans vérification derrière ;
- ne jamais improviser la sécurité « plus tard, une fois que ça marche ».

## Si vous faites appel à quelqu'un pour construire le site

Vous pouvez lui transmettre ce module tel quel. Il comprendra immédiatement :

- ce qui est prévu ;
- ce qui ne l'est pas encore ;
- ce qui doit rester séparé (public / privé, code / données, logs / contenu).

Cela évite les oublis classiques : pas de page 404, pas de sauvegarde, pas de mentions légales, mots de passe oubliés dans le code, etc.
