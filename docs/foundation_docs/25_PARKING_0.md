# 25_PARKING

> Statut : modèle universel à adapter  
> Source d’autorité : éléments différés, idées à réexaminer et questions non prioritaires

## Objectif

Le parking conserve les idées, demandes, hypothèses et pistes qui ne doivent pas être
traitées immédiatement, mais qui méritent de ne pas être oubliées.

Il permet de différer sans perdre, de protéger le périmètre actuel et d’éviter de
réouvrir sans cesse les mêmes discussions.

Le parking n’est ni une roadmap, ni une liste de tâches, ni un registre de décisions.
Il constitue un espace temporaire et organisé entre l’apparition d’une idée et son
classement définitif.

## Principe fondamental

> Mettre au parking signifie « ne pas traiter maintenant », et non « promettre de faire plus tard ».

Un élément placé au parking peut ensuite être :

- intégré à la roadmap ;
- transformé en tâche ;
- soumis à une décision ;
- étudié dans une expérimentation ;
- conservé pour une échéance précise ;
- fusionné avec un autre élément ;
- refusé ;
- abandonné ;
- archivé.

## Quand utiliser le parking

Le parking est adapté lorsqu’un élément :

- présente un intérêt potentiel, mais n’est pas prioritaire ;
- dépasse le périmètre actuellement validé ;
- dépend d’une information encore indisponible ;
- nécessite des ressources non disponibles ;
- doit attendre une étape, une décision ou une validation ;
- mérite une analyse ultérieure ;
- risque de détourner l’équipe de l’objectif actuel ;
- provient d’une bonne idée apparue trop tôt ;
- n’a pas encore de responsable ni d’échéance ;
- ne peut pas encore être accepté ou refusé raisonnablement.

## Quand ne pas utiliser le parking

Ne pas placer au parking :

- une tâche déjà décidée et planifiée ;
- une obligation légale ou réglementaire ;
- un incident en cours ;
- une faille de sécurité ;
- un risque critique non traité ;
- une décision déjà prise ;
- une action avec une échéance engagée ;
- un blocage empêchant le travail actuel ;
- une demande contractuelle acceptée ;
- une information qui relève simplement de la documentation ;
- une idée clairement refusée sans possibilité réaliste de réexamen.

Ces éléments doivent rejoindre leur document d’autorité : roadmap, tâches, risques,
incidents, décisions, architecture, contrat, sécurité ou archives.

## Différence avec les autres documents

| Élément | Document principal |
|---|---|
| trajectoire et grandes étapes | `24_ROADMAP_0.md` |
| travail décidé à réaliser | gestionnaire de tâches ou plan d’action |
| décision structurante | `19_ARCHITECTURE_DECISIONS_0.md` |
| question nécessitant un arbitrage immédiat | `22_DECISION_TREE.md` |
| risque identifié | registre des risques du projet |
| idée intéressante mais non prioritaire | `25_PARKING_0.md` |
| historique des changements réalisés | changelog ou journal du projet |
| élément définitivement abandonné | archives ou registre des abandons |

## Règles de fonctionnement

1. Chaque entrée doit être compréhensible sans dépendre d’une conversation orale.
2. La raison du report doit être indiquée.
3. Le parking ne crée aucun engagement de réalisation.
4. Un élément critique ne peut pas être caché au parking.
5. Les doublons doivent être fusionnés.
6. Les éléments doivent être réexaminés périodiquement.
7. Une entrée devenue active doit quitter le parking.
8. Une décision prise doit rejoindre son registre d’autorité.
9. Un élément sans valeur actuelle ni future doit être retiré explicitement.
10. Le parking ne doit pas devenir une archive infinie.

## Catégories possibles

Un projet peut utiliser les catégories suivantes :

- **fonctionnalité** — capacité ou service envisagé ;
- **amélioration** — perfectionnement d’un élément existant ;
- **idée** — proposition encore peu définie ;
- **question** — point à éclaircir ultérieurement ;
- **expérimentation** — essai à envisager ;
- **recherche** — sujet nécessitant une étude ;
- **partenariat** — collaboration potentielle ;
- **outil** — technologie ou solution à évaluer ;
- **contenu** — document, publication ou ressource à créer ;
- **organisation** — évolution de méthode, rôle ou gouvernance ;
- **infrastructure** — matériel, hébergement ou environnement ;
- **juridique** — question non urgente nécessitant une analyse ;
- **financement** — piste de revenu, subvention ou investissement ;
- **accessibilité** — amélioration différée à évaluer ;
- **écologie** — réduction d’impact ou amélioration environnementale ;
- **autre** — uniquement lorsqu’aucune catégorie existante ne convient.

## Statuts recommandés

| Statut | Signification |
|---|---|
| `À examiner` | idée enregistrée, pas encore analysée |
| `Différé` | intérêt reconnu, mais traitement repoussé |
| `En attente` | dépend d’un événement, d’une réponse ou d’une ressource |
| `À rechercher` | nécessite une étude préalable |
| `Candidat roadmap` | assez mûr pour un arbitrage de planification |
| `Candidat décision` | nécessite une décision formelle |
| `Candidat expérimentation` | peut être testé de manière limitée |
| `Fusionné` | intégré à une autre entrée |
| `Transféré` | déplacé vers son document d’autorité |
| `Refusé` | examiné puis rejeté |
| `Abandonné` | anciennement pertinent, mais plus souhaité |
| `Archivé` | conservé uniquement pour l’historique |

## Priorité indicative

La priorité du parking ne remplace pas celle de la roadmap. Elle sert seulement à
ordonner les prochains réexamens.

| Niveau | Interprétation |
|---|---|
| `P0` | ne devrait pas être au parking : vérifier immédiatement |
| `P1` | à examiner lors de la prochaine revue |
| `P2` | intéressant à moyen terme |
| `P3` | idée lointaine ou opportunité conditionnelle |
| `P4` | conservation historique, faible probabilité d’activation |

Un élément `P0` doit normalement être transféré vers un registre actif : risque,
incident, décision ou tâche.

## Horizons possibles

Une entrée peut être associée à un horizon sans fixer de promesse :

- après le cadrage ;
- après le prototype ;
- après la première livraison ;
- après validation juridique ;
- après obtention d’un financement ;
- après disponibilité d’une personne ;
- à la prochaine révision annuelle ;
- lors d’un changement de contexte ;
- sans horizon défini.

## Motifs de report

Les motifs courants sont :

- hors périmètre actuel ;
- valeur insuffisamment démontrée ;
- dépendance non disponible ;
- manque de budget ;
- manque de temps ;
- manque de compétence ;
- risque trop élevé ;
- priorité plus importante ;
- besoin utilisateur non confirmé ;
- contraintes juridiques à vérifier ;
- technologie insuffisamment mature ;
- données manquantes ;
- impact environnemental à évaluer ;
- décision préalable nécessaire ;
- attente d’un retour externe.

Le motif doit être factuel. « Plus tard » n’est pas un motif suffisant.

## Conditions de réactivation

Chaque entrée importante devrait indiquer ce qui permettrait de la réexaminer.

Exemples :

- dix utilisateurs demandent cette fonctionnalité ;
- le financement est obtenu ;
- le prototype principal est validé ;
- la réglementation est clarifiée ;
- le fournisseur publie une API stable ;
- le coût descend sous un seuil défini ;
- une personne responsable est disponible ;
- le risque principal est levé ;
- une nouvelle version rend l’intégration possible ;
- la roadmap atteint l’étape concernée.

Une condition de réactivation n’est pas une obligation automatique de réalisation.
Elle déclenche seulement un nouvel examen.

## Critères de sortie du parking

Une entrée quitte le parking lorsqu’elle est :

### Acceptée

Elle rejoint :

- la roadmap ;
- le plan d’action ;
- une spécification ;
- une expérimentation ;
- un budget ;
- un dossier de décision.

### Refusée

Le motif du refus est consigné. L’entrée est ensuite archivée ou supprimée selon les
règles du projet.

### Fusionnée

Elle est intégrée dans une autre entrée plus complète. Le lien vers l’entrée cible est
conservé.

### Devenue obsolète

Le contexte a changé et l’idée n’a plus de sens. Elle est marquée `Abandonné` ou
`Archivé` avec une justification courte.

### Devenue urgente

Elle est immédiatement transférée vers le registre approprié. Une urgence ne doit pas
rester dans le parking.

## Processus de revue

### Fréquence

La fréquence dépend du rythme du projet :

- projet court : à chaque jalon majeur ;
- projet actif : mensuellement ou trimestriellement ;
- projet continu : au minimum une à deux fois par an ;
- parking volumineux : revue ciblée par catégorie ;
- changement important : revue exceptionnelle.

### Pendant la revue

Pour chaque entrée :

1. Est-elle encore compréhensible ?
2. Est-elle toujours pertinente ?
3. Le contexte a-t-il changé ?
4. Une condition de réactivation est-elle remplie ?
5. Existe-t-il un doublon ?
6. Faut-il la compléter, la transférer, la fusionner ou l’abandonner ?
7. Qui prend la décision suivante ?
8. Quand aura lieu le prochain examen utile ?

### Après la revue

Mettre à jour :

- le statut ;
- la date de dernière revue ;
- la décision prise ;
- la destination éventuelle ;
- le prochain déclencheur ;
- la personne responsable du suivi, si nécessaire.

## Responsabilités

### Toute personne participante

Peut proposer une nouvelle entrée, à condition de fournir assez de contexte.

### Responsable du parking

Veille à :

- éviter les doublons ;
- maintenir les statuts ;
- organiser les revues ;
- transférer les éléments vers leurs documents d’autorité ;
- empêcher que le parking devienne une zone d’oubli.

### Décideur compétent

Accepte, refuse ou réoriente les éléments qui nécessitent un arbitrage.

### Responsable de projet

S’assure qu’aucun engagement important ni risque critique n’est dissimulé dans le
parking.

## Parking et gouvernance humaine

Le parking ne doit pas servir à :

- éviter une discussion difficile ;
- reporter indéfiniment une demande légitime ;
- neutraliser la parole d’une personne ;
- cacher un désaccord ;
- empêcher une décision transparente ;
- accumuler des promesses vagues ;
- donner l’impression qu’une idée est acceptée alors qu’elle ne l’est pas.

Lorsqu’une entrée concerne directement les droits, la sécurité, la charge de travail ou
les conditions d’une personne, elle doit être traitée avec une attention proportionnée
et ne peut pas être différée sans justification.

## Parking et obligations

Une obligation légale, contractuelle, éthique ou de sécurité ne peut pas être placée au
parking pour éviter son traitement.

Une question juridique non urgente peut être différée, mais :

- son périmètre doit être clair ;
- le risque d’attente doit être évalué ;
- une date ou une condition de réexamen doit être fixée ;
- aucune action dépendante ne doit être lancée sans validation nécessaire.

## Parking et intelligence artificielle

Une IA peut aider à :

- regrouper les doublons ;
- reformuler les entrées ;
- suggérer des catégories ;
- repérer les éléments anciens ;
- proposer des liens vers la roadmap ou les décisions ;
- préparer une revue.

Elle ne doit pas décider seule :

- qu’une idée est abandonnée ;
- qu’une demande humaine est sans valeur ;
- qu’un risque peut être différé ;
- qu’une obligation n’est pas prioritaire ;
- qu’un élément est accepté dans la roadmap.

Les règles de `20_CHARTE_IA_0.md` restent applicables.

## Parking minimal

Pour un petit projet, ce tableau peut suffire :

| ID | Élément | Motif du report | Statut | Réexamen |
|---|---|---|---|---|
| PK-001 | À compléter | À compléter | À examiner | À définir |

## Registre détaillé

| ID | Titre | Catégorie | Description | Origine | Motif du report | Priorité | Statut | Condition de réactivation | Responsable | Dernière revue | Prochaine revue | Destination |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PK-001 | À compléter | Idée | À compléter | À compléter | À compléter | P2 | À examiner | À compléter | À désigner | AAAA-MM-JJ | AAAA-MM-JJ | — |

## Modèle de fiche d’entrée

```markdown
# PK-XXX — Titre court

## Résumé

Décrire l’idée ou la question en quelques lignes.

## Origine

- personne, équipe ou source :
- date d’apparition :
- contexte :

## Catégorie

Fonctionnalité / amélioration / recherche / organisation / autre.

## Valeur potentielle

Quel problème pourrait être résolu ? Pour qui ? Avec quel bénéfice ?

## Motif du report

Pourquoi cet élément n’est-il pas traité maintenant ?

## Risques liés au report

Que pourrait-il se passer si l’élément reste différé ?

## Dépendances

Quelles décisions, ressources, informations ou étapes sont nécessaires ?

## Condition de réactivation

Quel événement justifierait un nouvel examen ?

## Priorité indicative

P1 / P2 / P3 / P4.

## Statut

À examiner / Différé / En attente / À rechercher / autre.

## Responsable du suivi

Nom ou rôle, si nécessaire.

## Prochaine revue

AAAA-MM-JJ, jalon ou condition.

## Historique

- AAAA-MM-JJ — création ;
- AAAA-MM-JJ — revue ;
- AAAA-MM-JJ — transfert, fusion ou clôture.
```

## Modèle de compte rendu de revue

```markdown
# Revue du parking — AAAA-MM-JJ

## Participants

- À compléter.

## Périmètre examiné

- catégories ou identifiants concernés.

## Résultats

| ID | Décision | Justification | Nouvelle destination | Responsable |
|---|---|---|---|---|
| PK-XXX | Maintenu / transféré / refusé / fusionné / archivé | À compléter | À compléter | À compléter |

## Nouveaux éléments

- À compléter.

## Points nécessitant une décision formelle

- À transférer vers `19_ARCHITECTURE_DECISIONS_0.md` ou le registre adapté.

## Prochaine revue

- Date, jalon ou condition.
```

## Exemples génériques

### Exemple 1 — fonctionnalité différée

```markdown
ID : PK-012
Titre : proposer un mode hors ligne
Motif : besoin réel non confirmé et coût de maintenance élevé
Condition de réactivation : demandes récurrentes documentées ou nouveau contexte terrain
Statut : À rechercher
```

### Exemple 2 — partenariat potentiel

```markdown
ID : PK-018
Titre : collaboration avec une organisation locale
Motif : interlocuteur et objectifs communs non identifiés
Condition de réactivation : prise de contact qualifiée et proposition concrète
Statut : En attente
```

### Exemple 3 — idée abandonnée

```markdown
ID : PK-003
Titre : créer une application distincte
Décision : Abandonné
Motif : la solution actuelle couvre désormais le besoin avec moins de complexité
Destination : archives
```

## Signes d’un parking mal entretenu

Le parking doit être nettoyé lorsqu’on observe :

- des entrées incompréhensibles ;
- des idées sans motif de report ;
- des décisions déjà prises encore présentes ;
- des tâches actives cachées dans le document ;
- plusieurs entrées identiques ;
- aucune date de revue ;
- des éléments anciens jamais réexaminés ;
- des obligations ou incidents différés abusivement ;
- des formulations comme « peut-être un jour » sans contexte ;
- un volume tel que personne ne le consulte plus.

## Liste de contrôle avant d’ajouter une entrée

- [ ] L’élément ne doit pas être traité immédiatement.
- [ ] Il n’est pas déjà dans la roadmap ou les tâches.
- [ ] Il n’est pas déjà décidé.
- [ ] Il ne s’agit pas d’un incident, d’un risque critique ou d’une obligation.
- [ ] La valeur potentielle est compréhensible.
- [ ] Le motif du report est indiqué.
- [ ] Une catégorie et un statut sont choisis.
- [ ] Une condition ou un moment de réexamen est indiqué si utile.
- [ ] Les informations sensibles sont protégées.

## Liste de contrôle pendant une revue

- [ ] Les entrées obsolètes ont été identifiées.
- [ ] Les doublons ont été fusionnés.
- [ ] Les éléments devenus actifs ont été transférés.
- [ ] Les décisions nécessaires ont été orientées vers le bon registre.
- [ ] Les éléments refusés ou abandonnés ont une justification.
- [ ] Les prochaines revues sont proportionnées à l’importance des sujets.
- [ ] Aucun risque critique ne reste caché dans le parking.
- [ ] Les responsabilités et destinations sont claires.

## Critères de qualité du parking

Le parking est considéré comme correctement tenu lorsque :

- chaque entrée a une raison d’exister ;
- les éléments actifs se trouvent ailleurs ;
- les statuts reflètent la réalité ;
- les éléments importants sont réexaminés ;
- les décisions sont traçables ;
- les doublons sont limités ;
- les anciennes idées ne masquent pas les nouvelles ;
- le document aide réellement à protéger les priorités du projet.

## Adaptation au projet

Lors de l’utilisation de ce modèle :

1. choisir les catégories utiles ;
2. définir la fréquence de revue ;
3. nommer un responsable si le projet est collectif ;
4. préciser les documents de destination ;
5. supprimer les sections inutiles ;
6. ajouter les contraintes propres au projet ;
7. ne conserver que les entrées encore pertinentes.

## Références internes

- `19_ARCHITECTURE_DECISIONS_0.md` — décisions structurantes ;
- `20_CHARTE_IA_0.md` — usages de l’intelligence artificielle ;
- `21_ANTI_PATTERNS.md` — mauvaises pratiques à éviter ;
- `22_DECISION_TREE.md` — orientation des décisions ;
- `23_CHECKLISTS_0.md` — contrôles transversaux ;
- `24_ROADMAP_0.md` — trajectoire validée du projet.

---

> Un bon parking protège l’attention du projet : il garde les idées utiles sans leur permettre de détourner le travail décidé.
