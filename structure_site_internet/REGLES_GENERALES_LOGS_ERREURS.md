# Règles générales — Logs et erreurs

## Pourquoi les logs sont indispensables

Un site sans logs d'erreurs est un site difficile à réparer. Les logs sont la seule trace de ce qui s'est réellement passé.

## Pourquoi une erreur sans log est difficile à corriger

Sans trace écrite, il faut deviner ce qui a causé le problème, souvent après que l'utilisateur ait déjà été gêné.

## Les différents types de logs

- **log d'erreur** : note un dysfonctionnement technique ;
- **log d'accès** : note qui a consulté quoi, et quand ;
- **log d'administration** : note les actions faites dans l'espace privé (créer, modifier, supprimer) ;
- **log de sécurité** : note les événements suspects (tentative de connexion échouée, accès refusé) ;
- **log de debug** : note des détails techniques fins, utile uniquement en développement.

## Règles à respecter

- ne jamais afficher les détails techniques d'une erreur à un utilisateur public ;
- toujours afficher à l'utilisateur un message simple, par exemple : « Une erreur est survenue. Merci de réessayer plus tard ou de contacter l'administrateur. » ;
- conserver le détail technique uniquement dans un log privé, non accessible publiquement ;
- ne jamais stocker un mot de passe dans un log ;
- éviter, autant que possible, de stocker des données personnelles dans les logs ;
- prévoir une rotation ou un archivage des logs (ils ne doivent pas s'accumuler indéfiniment) ;
- prévoir une suppression régulière des anciens logs ;
- ne jamais activer un mode debug détaillé sur un site en production.

> Un site sans logs d'erreurs est un site difficile à réparer.


> **Avertissement important**
>
> Ce document est fourni comme **modèle de départ** dans le cadre du projet Fondation.
>
> Il ne constitue pas un conseil juridique, fiscal, comptable, technique ou professionnel.
>
> L’auteur de Fondation ne peut pas être tenu responsable d’un usage incorrect, incomplet, non adapté ou non conforme de ce modèle.
>
> L’utilisateur est seul responsable de compléter, adapter, vérifier et maintenir ce document selon :
>
> - son projet réel ;
> - son pays ;
> - son activité ;
> - son statut juridique ;
> - les données réellement traitées ;
> - la législation en vigueur au moment de l’utilisation.
>
> Pour tout usage public, commercial, associatif, professionnel ou réglementé, une validation par une personne compétente est fortement recommandée avant publication ou utilisation officielle.
