# LEGAL_ET_CONFORMITE

Ce dossier rassemble les documents légaux et de conformité du projet {{NOM_PROJET}}.

> **Exemple hérité de Gesyra.** Le projet Gesyra, qui a inspiré cette
> structure de documents légaux, est un service d'information, d'orientation
> et d'organisation pratique. Sa métaphore de référence illustre bien pourquoi
> certaines exclusions de données existent :
>
> > Gesyra, c'est l'accueil qui sait si le médecin est encore là ou pas.
> > L'accueil connaît la liste des médecins, leurs spécialités, leurs horaires, et peut donner le chemin.
> > Mais l'accueil ne pose pas le diagnostic et ne remplace pas le médecin.
>
> Cet exemple guide la logique de `02_CONFORMITE_INTERNE/DONNEES_SENSIBLES_ET_EXCLUSIONS.md` :
> un projet de ce type traite des informations pratiques et administratives,
> jamais des données médicales de patients. **Il ne s'applique tel quel que
> si le projet {{NOM_PROJET}} a une nature comparable** — à adapter ou à
> retirer sinon.

Il est séparé en deux parties :

1. `01_DOCUMENTS_PUBLICS/` : documents destinés au public.
2. `02_CONFORMITE_INTERNE/` : documents internes de suivi, preuve et conformité.

Aucun document légal ne doit être publié ou remplacé sans validation humaine.

Ce dossier ne remplace pas une relecture juridique professionnelle lorsque le projet passe en production.

Pour une vue d’ensemble des documents et des vérifications à effectuer, voir `CHECKLIST_CONFORMITE.md`.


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

> Ce fichier est un modèle de départ.
> Les champs entre doubles accolades, comme `{{RESPONSABLE_PUBLICATION}}`, doivent être remplacés par les informations réelles du projet avant toute publication.

Ce module utilise principalement `{{RESPONSABLE_PUBLICATION}}`. Voir la « Convention des
variables de template » dans le `README.md` à la racine du dépôt Fondation pour la liste
complète des variables disponibles (`{{NOM_PROJET}}`, `{{PORTEUR_PROJET}}`,
`{{VALIDATEUR_HUMAIN}}`, `{{RESPONSABLE_PUBLICATION}}`, `{{EDITEUR_SITE}}`,
`{{EMAIL_CONTACT}}`, `{{ADRESSE_CONTACT}}`, `{{NUMERO_ENTREPRISE}}`) et leur rôle.
