# 14_DEPENDANCES

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** règles d’évaluation, d’intégration et de maintenance des dépendances du projet

## Objectif

Définir comment une dépendance est :

* identifiée ;
* évaluée ;
* choisie ;
* documentée ;
* intégrée ;
* mise à jour ;
* surveillée ;
* remplacée ;
* supprimée.

Ce document doit permettre de vérifier qu’une dépendance répond à un besoin réel et qu’elle ne crée pas un risque disproportionné pour :

* la sécurité ;
* la stabilité ;
* la maintenance ;
* la licence ;
* la confidentialité ;
* la pérennité ;
* la portabilité ;
* l’autonomie du projet.

La politique générale des licences est définie dans `13_LICENSE_POLICY_0.md`.

## Applicabilité

Ce document s’applique notamment :

* aux bibliothèques logicielles ;
* aux paquets ;
* aux frameworks ;
* aux outils de construction ;
* aux outils de test ;
* aux extensions ;
* aux plugins ;
* aux services externes ;
* aux API ;
* aux bases de données ;
* aux plateformes d’hébergement ;
* aux applications tierces ;
* aux dépendances matérielles ;
* aux ressources nécessaires à la production du projet.

Un projet sans code peut également dépendre :

* d’un prestataire ;
* d’un format ;
* d’un outil propriétaire ;
* d’une plateforme ;
* d’une source de données ;
* d’un fournisseur ;
* d’une personne possédant une compétence unique.

Ces dépendances doivent elles aussi être identifiées lorsqu’elles sont importantes.

## Périmètre

Ce document définit :

* les critères de choix ;
* les catégories de dépendances ;
* la fiche documentaire minimale ;
* la procédure d’ajout ;
* la gestion des versions ;
* la vérification des licences ;
* la sécurité ;
* la maintenance ;
* les mises à jour ;
* le retrait ;
* les invariants.

Il ne remplace pas :

* la politique des licences ;
* l’architecture ;
* la documentation de sécurité ;
* les procédures de déploiement ;
* le catalogue détaillé des vulnérabilités ;
* les contrats conclus avec les fournisseurs.

## Principe général

Une dépendance ne doit être ajoutée que lorsqu’elle apporte un bénéfice réel supérieur à son coût global.

Ce coût ne comprend pas seulement son installation.

Il comprend également :

* son apprentissage ;
* sa configuration
