# Données sensibles et exclusions

## Statut

- Version : 0.1
- Date : 2026-07-03
- Type : interne
- Responsable : {{RESPONSABLE_PUBLICATION}}
- Statut : brouillon
- Validation humaine : non validé

## Règle générale

Le projet {{NOM_PROJET}} ne doit pas collecter de données médicales de patients.

Le projet peut afficher des informations pratiques sur des professionnels, des horaires, des spécialités, des disponibilités générales et des lieux.

Le projet ne doit pas enregistrer :

- motif de consultation ;
- symptôme ;
- diagnostic ;
- historique médical ;
- urgence médicale personnelle ;
- donnée de santé liée à un patient ;
- information vétérinaire confidentielle liée à un animal identifié et son propriétaire ;
- information permettant de reconstituer un dossier médical.

Toute évolution du projet qui toucherait à ces données doit être validée humainement avant développement.

Si une donnée sensible est reçue par erreur, elle doit être supprimée ou isolée selon une procédure documentée.

## Métaphore de référence

> Cette section est un **exemple concret**, hérité du projet Gesyra (le service
> d'information médicale qui a inspiré cette règle), conservé ici pour
> illustrer le raisonnement. Elle ne s'applique telle quelle que si le projet
> réel a une nature comparable (annuaire ou service d'orientation). Si ce
> n'est pas le cas, adapter ou retirer cette section, sans supprimer le
> principe général ci-dessus (ne pas collecter de données médicales de
> patients par défaut, sauf si le projet est explicitement conçu pour cela et
> encadré en conséquence).

Gesyra, c’est l’accueil qui sait si le médecin est encore là ou pas.

L’accueil connaît la liste des médecins, leurs spécialités, leurs horaires, et peut donner le chemin.

Mais l’accueil ne pose pas le diagnostic et ne remplace pas le médecin.

## Procédure si une donnée sensible est reçue par erreur

- Identifier immédiatement où se trouve cette donnée (formulaire, message, fichier importé).
- La supprimer ou l'isoler sans la traiter davantage.
- Noter l'incident dans `JOURNAL_DE_CONFORMITE_RGPD.md`, même si aucune fuite n'a eu lieu, pour garder une trace de vigilance.
- Si le volume ou la gravité le justifie, appliquer `PROCEDURE_VIOLATION_DONNEES_PERSONNELLES.md`.

À compléter : désigner qui, concrètement, est responsable de cette suppression/isolation en pratique (probablement {{RESPONSABLE_PUBLICATION}} au stade actuel du projet).

## Points à relire par {{RESPONSABLE_PUBLICATION}}

- Vérifier régulièrement, à chaque nouvelle fonctionnalité, qu'aucune de ces catégories de données sensibles n'est collectée même involontairement (ex. champ libre mal utilisé par un utilisateur).
- Confirmer que cette règle est bien reflétée dans `POLITIQUE_CONFIDENTIALITE_RGPD_0.md` avant publication.

## Documents liés

- `POLITIQUE_CONFIDENTIALITE_RGPD_0.md`
- `REGISTRE_TRAITEMENTS_RGPD.md`
- `PROCEDURE_VIOLATION_DONNEES_PERSONNELLES.md`
- `JOURNAL_DE_CONFORMITE_RGPD.md`

## Historique

| Date | Version | Changement | Validé par |
|---|---|---|---|
| 2026-07-03 | 0.1 | Création du squelette | Non validé |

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
