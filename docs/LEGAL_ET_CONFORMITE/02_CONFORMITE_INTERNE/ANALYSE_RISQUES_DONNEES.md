# Analyse Risques Donnees

## Statut

- Version : 0.1
- Date : 2026-07-03
- Type : interne
- Responsable : {{RESPONSABLE_PUBLICATION}}
- Statut : brouillon
- Validation humaine : non validé

## Objectif

Identifier les risques liés aux données, leur probabilité, leur impact et les mesures prévues.

Ce document sert à repérer, en amont, les risques principaux liés aux données traitées par [Nom du projet à compléter], pour prioriser les mesures de sécurité utiles plutôt que d'en faire trop ou trop peu.

## Contenu à compléter

### Méthode

Pour chaque traitement de données identifié dans `REGISTRE_TRAITEMENTS_RGPD.md`, évaluer :
- la probabilité qu'un incident survienne (faible / moyenne / élevée) ;
- l'impact pour la personne concernée si l'incident survient (faible / moyen / élevé) ;
- les mesures déjà en place pour réduire ce risque.

### Tableau des risques identifiés

| Traitement concerné | Risque identifié | Probabilité | Impact | Mesure prévue |
|---|---|---|---|---|
| À compléter | À compléter | À compléter | À compléter | À compléter |

### Risques génériques à examiner dans tous les cas

- Accès non autorisé à la base de données ou aux fichiers de configuration.
- Perte de données par absence de sauvegarde.
- Fuite de données via un service tiers (sous-traitant).
- Erreur humaine (mauvaise manipulation, envoi à la mauvaise personne).

À compléter : cocher et détailler ceux qui s'appliquent réellement au projet, et écarter explicitement les autres avec une justification courte.

## Points à relire par {{RESPONSABLE_PUBLICATION}}

- Passer en revue le tableau une fois par trimestre, ou après tout changement important d'architecture.
- S'assurer qu'aucun risque lié à des données de santé n'apparaît, conformément à `DONNEES_SENSIBLES_ET_EXCLUSIONS.md`.

## Documents liés

- `MESURES_SECURITE_DONNEES.md`
- `DONNEES_SENSIBLES_ET_EXCLUSIONS.md`
- `PROCEDURE_VIOLATION_DONNEES_PERSONNELLES.md`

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
