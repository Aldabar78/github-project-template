# Mesures Securite Donnees

## Statut

- Version : 0.1
- Date : 2026-07-03
- Type : interne
- Responsable : {{RESPONSABLE_PUBLICATION}}
- Statut : brouillon
- Validation humaine : non validé

## Objectif

Lister les mesures de sécurité : accès, sauvegardes, mots de passe, mises à jour, journalisation.

Ce document liste les mesures de sécurité concrètes mises en place pour protéger les données du projet : accès, mots de passe, sauvegardes, mises à jour, journalisation.

## Contenu à compléter

### Accès

- Gestion des accès aux comptes d'administration (hébergeur, base de données, code source) : À compléter
- Principe du moindre privilège appliqué : À compléter

### Mots de passe et authentification

- Politique de mots de passe (longueur, gestionnaire de mots de passe utilisé) : À compléter
- Double authentification activée sur les comptes sensibles (hébergeur, dépôt de code, e-mail) : À compléter

### Sauvegardes

Voir `HEBERGEMENT_ET_LOCALISATION_DONNEES.md`.

### Mises à jour

- Fréquence de mise à jour des dépendances et du système : À compléter
- Suivi des vulnérabilités connues (ex. veille sur les bibliothèques utilisées) : À compléter

### Journalisation

- Quels événements sont journalisés (connexions, erreurs, accès administrateur) : À compléter
- Durée de conservation des journaux techniques : À compléter, en cohérence avec `DUREES_DE_CONSERVATION.md`

### Chiffrement

- Données chiffrées en transit (HTTPS) : À compléter
- Données sensibles chiffrées au repos, le cas échéant : À compléter

## Points à relire par {{RESPONSABLE_PUBLICATION}}

- Activer la double authentification au minimum sur les comptes d'hébergement, de dépôt de code et d'e-mail, si ce n'est pas déjà fait.
- Définir une routine simple de mise à jour des dépendances (voir aussi la charte de code du projet sur les dépendances).

## Documents liés

- `ANALYSE_RISQUES_DONNEES.md`
- `HEBERGEMENT_ET_LOCALISATION_DONNEES.md`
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
