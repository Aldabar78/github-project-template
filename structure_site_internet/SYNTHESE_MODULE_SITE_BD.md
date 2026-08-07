# Synthèse du module Site + Base de données

## Objectif du module

Préparer, à l'avance, tout ce qu'un projet de site internet avec base de données finit toujours par avoir besoin — pour ne pas le découvrir trop tard.

## À quoi sert une base de données

Une base de données range les informations du site de façon organisée : membres, produits, messages, commandes, contenus... Elle permet de retrouver, modifier et supprimer une information précise, rapidement et de façon fiable.

## À quoi sert le site internet

Le site internet est la partie visible et utilisable : les pages consultées par les visiteurs, les formulaires, l'espace d'administration, les e-mails envoyés.

## Pourquoi séparer les deux

Le site et la base de données évoluent différemment et ne sont pas menacés par les mêmes risques (perte de données, panne d'affichage, faille de sécurité...). Les séparer clairement permet de diagnostiquer un problème plus vite et de remplacer l'un sans casser l'autre.

## Pourquoi prévoir un espace privé dès le départ

Parce qu'un site qui grandit finit presque toujours par avoir besoin d'une administration, d'un accès réservé, ou d'informations qui ne doivent pas être publiques. Le prévoir dès le début évite de devoir séparer en urgence, plus tard, ce qui était mélangé.

## Pourquoi prévoir les logs dès le départ

Un problème qui n'est pas noté quelque part est un problème impossible à comprendre après coup. Les logs sont la mémoire technique du site.

## Pourquoi prévoir les erreurs dès le départ

Toute application a des erreurs, même bien construite. Ce qui compte, c'est de savoir où elles sont notées, et que l'utilisateur ne voie jamais un message technique brut.

## Pourquoi prévoir la maintenance dès le départ

Un site vit dans le temps : mises à jour, sauvegardes, vérifications. Sans procédure prévue, la maintenance devient improvisée et risquée.

## Pourquoi prévoir la sécurité dès le départ

La sécurité ajoutée après coup, une fois qu'un problème est arrivé, coûte toujours plus cher — en temps, en confiance, parfois en données perdues.

## Pourquoi prévoir le RGPD dès le départ

Dès qu'un site touche à des informations concernant des personnes réelles (visiteurs, membres, clients), des obligations légales s'appliquent. Les anticiper évite un rattrapage difficile plus tard.

## Rappels importants

- aucune technologie n'est imposée par ce module ;
- aucun mot de passe réel n'est présent dans ce module ;
- aucune donnée personnelle réelle n'est présente dans ce module.
