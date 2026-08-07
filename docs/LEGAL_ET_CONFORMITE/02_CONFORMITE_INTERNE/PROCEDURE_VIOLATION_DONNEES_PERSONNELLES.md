# Procedure Violation Donnees Personnelles

## Statut

- Version : 0.1
- Date : 2026-07-03
- Type : interne
- Responsable : {{RESPONSABLE_PUBLICATION}}
- Statut : brouillon
- Validation humaine : non validé

## Objectif

Prévoir quoi faire en cas de fuite, perte ou accès non autorisé à des données.

Ce document prépare [Nom du projet à compléter] à réagir correctement en cas de fuite, de perte ou d'accès non autorisé à des données, avec les bons réflexes et les bons délais.

## Contenu à compléter

### Étape 1 — Détection

- Comment un incident peut être détecté (alerte technique, signalement d'un utilisateur, signalement d'un sous-traitant) : À compléter

### Étape 2 — Analyse immédiate

- Quelles données sont concernées ?
- Combien de personnes sont potentiellement concernées ?
- Le risque est-il faible, élevé ou très élevé pour les personnes concernées ?

### Étape 3 — Confinement

- Mesures immédiates pour arrêter ou limiter la violation (ex. couper un accès, changer un mot de passe, corriger une faille) : À compléter

### Étape 4 — Notification à l'autorité de contrôle

Le RGPD impose en principe une notification à l'Autorité de protection des données (APD) dans les 72 heures suivant la prise de connaissance d'une violation, sauf si le risque pour les personnes est peu probable.

- Qui est responsable de cette notification : À compléter

### Étape 5 — Information des personnes concernées

Si le risque pour les personnes est élevé, elles doivent en principe être informées directement et sans délai injustifié.

- Modèle de communication : voir `MODELES_COURRIERS_LEGAUX.md` (à compléter avec un modèle dédié si nécessaire)

### Étape 6 — Journalisation

- Toute violation, même non notifiée à l'APD, doit être documentée dans `JOURNAL_DE_CONFORMITE_RGPD.md`, avec les faits, l'analyse et les mesures prises.

## Points à relire par {{RESPONSABLE_PUBLICATION}}

- Identifier dès maintenant qui serait responsable de la notification à l'Autorité de protection des données en cas d'incident, même si le projet est encore petit.
- Garder cette procédure courte et réellement applicable plutôt que théorique : mieux vaut 5 étapes suivies que 15 étapes ignorées.

## Documents liés

- `MESURES_SECURITE_DONNEES.md`
- `JOURNAL_DE_CONFORMITE_RGPD.md`
- `MODELES_COURRIERS_LEGAUX.md`

## Points à vérifier

- [ ] Le contenu correspond au fonctionnement réel du projet.
- [ ] Les informations ne sont pas inventées.
- [ ] Les coordonnées sont exactes.
- [ ] Le document a été relu par un humain.
- [ ] La validation est notée dans les documents internes.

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
