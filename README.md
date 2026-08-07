# Fondation

## Présentation

**Fondation** est un dépôt GitHub commun destiné à servir de structure de départ pour organiser des projets propres, lisibles et transmissibles.

Ce dépôt n’est pas un modèle minimal.  
Il est pensé comme un **contenant complet**, avec plusieurs espaces déjà prévus pour accueillir les besoins possibles d’un projet :

- documentation fondatrice ;
- documents légaux ;
- modules principaux ;
- plugins ;
- poste de pilotage ;
- site internet éventuel ;
- base de données éventuelle ;
- tests ;
- logs ;
- consignes pour les assistants IA.

Tous les dossiers ne seront pas forcément utilisés dans chaque projet.  
Ce n’est pas un problème.

L’objectif est d’avoir dès le départ une structure claire, complète et compréhensible, même si certaines parties restent vides ou inutilisées selon le projet.

---

## Intention du dépôt

Fondation sert à éviter de repartir de zéro à chaque nouveau projet.

Il propose un cadre général dans lequel chaque élément a sa place.

La logique est simple :

> Un dossier = une responsabilité.

Le but n’est pas d’obliger tous les projets à utiliser toute la structure.  
Le but est de prévoir un contenant propre pour que le projet puisse évoluer sans devenir confus.

Un petit projet pourra ignorer certains dossiers.  
Un projet plus complet pourra les utiliser progressivement.

---

## Utiliser Fondation pour démarrer un projet

Un guide pratique est disponible ici :

[`guide_utilisateur/`](guide_utilisateur/)

Ce dossier aide à transformer Fondation en base de nouveau projet :

- par où commencer ;
- quels fichiers compléter ;
- comment adapter le nom, la licence et la signature ;
- comment gérer `.gitignore` ;
- comment utiliser Fondation avec Claude ou une autre IA.

Une fois votre projet adapté, vous pouvez :

- conserver `guide_utilisateur/` comme aide ;
- le supprimer ;
- ou l’ignorer dans votre propre dépôt si vous ne souhaitez pas le publier avec votre projet.

`guide_utilisateur/` n’est pas une partie obligatoire d’un projet dérivé de Fondation.  
C’est un outil de démarrage, pas une dépendance du template.

> Les inventaires et structures du projet peuvent être générés par les scripts Python fournis avec Fondation, lancés manuellement ou par une automatisation technique. Cette génération décrit l’arborescence réelle et ne repose sur aucun tri ni aucune décision d’une IA.

---

## Fondation, Gesyra et Gesyni

Dans ce dépôt :

```text
Fondation = le socle commun réutilisable pour organiser des projets.
Gesyra    = la logique, la méthode, l’inspiration et l’héritage historique.
Gesyni    = ancien nom historique, à ne pas utiliser comme nom actif.