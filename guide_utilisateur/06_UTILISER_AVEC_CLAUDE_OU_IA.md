# Utiliser Fondation avec Claude ou une IA

> Un point de départ concret pour déléguer l'adaptation de Fondation à un assistant IA.

---

## Avant de commencer

Que vous utilisiez Claude, ChatGPT ou une IA locale, donnez-lui d'abord
`CLAUDE.md` (ou `AGENTS.md`) comme règle de travail. Ces fichiers rappellent
les principes de base du dépôt : ne pas renommer massivement, ne pas
supprimer de rapport historique sans validation, ne pas inventer de licence
ou de coordonnées, mettre à jour les inventaires après une modification de
structure.

## Prompt de démarrage prêt à copier

Copiez ce prompt, complétez les champs, et donnez-le à votre assistant :

```text
Tu vas m'aider à adapter Fondation à mon nouveau projet.

Nom du projet :
Objectif :
Public cible :
Type de projet :
Modules nécessaires :
Site internet : oui/non
Base de données : oui/non
Licence souhaitée :
Signature publique :
Dossiers à garder :
Dossiers à supprimer ou ignorer :

Lis d'abord :
- README.md
- START_HERE.md
- guide_utilisateur/README.md
- ORGANISATION_DU_PROJET.md
- INVENTAIRE.md

Ensuite, propose un plan d'adaptation sans modifier les fichiers.
```

## Consigne importante

**L'IA doit d'abord proposer un plan, puis attendre votre validation avant
de modifier les fichiers.** N'acceptez pas qu'un assistant renomme,
supprime ou réécrive une partie du dépôt directement à partir d'une demande
vague — demandez toujours un plan d'abord.

## Pendant le travail

- Demandez à l'assistant de lire le README, l'ORGANISATION et l'INVENTAIRE
  du dossier concerné avant de le modifier.
- Après toute modification de structure, demandez une mise à jour de
  l'inventaire correspondant : un inventaire faux est pire qu'une absence
  d'inventaire.
- Ne laissez pas l'assistant supprimer un rapport historique, réécrire une
  ADR, ou inventer un titulaire de copyright sans validation explicite de
  votre part.
