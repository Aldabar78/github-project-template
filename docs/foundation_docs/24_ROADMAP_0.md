# 24_ROADMAP

> Statut : modèle universel à adapter · Source d’autorité : **trajectoire validée du projet**

## Objectif

La roadmap décrit **la trajectoire choisie pour faire évoluer le projet** depuis son état actuel vers les résultats attendus.

Elle répond notamment aux questions suivantes :

- où en sommes-nous aujourd’hui ?
- quelle est la prochaine étape utile ?
- dans quel ordre les grands résultats doivent-ils être obtenus ?
- quelles dépendances empêchent d’avancer ?
- quels critères permettent de passer à l’étape suivante ?
- quelles hypothèses doivent encore être vérifiées ?
- quels éléments sont volontairement reportés ?
- comment adapter la trajectoire si le contexte change ?

La roadmap ne remplace ni la liste détaillée des tâches, ni le calendrier, ni le registre des décisions. Elle donne une **vision structurée et partagée du chemin**.

---

## 1. Périmètre d’application

Ce document peut être utilisé pour :

- un logiciel ou un service numérique ;
- un site internet ;
- une activité commerciale ;
- une association ou une organisation ;
- un événement ;
- un projet culturel ou pédagogique ;
- un produit matériel ;
- une recherche ou une expérimentation ;
- une transformation interne ;
- une publication ;
- un projet personnel ou collectif ;
- un projet temporaire ou un service permanent.

Les sections non pertinentes peuvent être marquées **Sans objet**, avec une justification courte.

---

## 2. Ce que la roadmap est — et n’est pas

### 2.1 La roadmap est

- une représentation des grandes étapes ;
- un outil de cohérence entre vision, priorités et réalisation ;
- un support de décision ;
- une manière de rendre visibles les dépendances ;
- une base de communication entre les parties prenantes ;
- un document révisable lorsque les faits changent ;
- une expression de l’intention actuelle, pas une promesse absolue.

### 2.2 La roadmap n’est pas

- une liste exhaustive de tâches ;
- un planning minute par minute ;
- une garantie de date lorsque les inconnues sont importantes ;
- un contrat implicite, sauf si elle est explicitement intégrée à un contrat ;
- un substitut au budget ;
- un substitut aux décisions d’architecture ;
- un endroit où cacher les désaccords ou les risques ;
- une justification pour continuer une trajectoire devenue inutile.

---

## 3. Documents complémentaires

La roadmap s’articule avec les documents suivants :

| Document | Rôle complémentaire |
|---|---|
| `01_CONSTITUTION_0.md` | fixe les principes et limites qui ne doivent pas être violés |
| `03_RESULTAT_ATTENDU_0.md` | définit les résultats recherchés |
| `04_ARCHITECTURE_0.md` | décrit la structure cible ou actuelle |
| `16_QUALITY_GATE_0.md` | fixe les portes qualité et critères de passage |
| `19_ARCHITECTURE_DECISIONS_0.md` | conserve les décisions structurantes |
| `22_DECISION_TREE.md` | aide à choisir lorsqu’une situation est ambiguë ou risquée |
| `23_CHECKLISTS_0.md` | fournit les contrôles opérationnels |
| `25_PARKING_0.md` | conserve les idées et sujets reportés |
| calendrier ou planning du projet | précise les dates et disponibilités |
| registre des risques | suit les menaces et mesures de réduction |
| registre des changements | conserve l’historique des évolutions réalisées |

La roadmap indique **quoi et dans quel ordre**. Les autres documents expliquent **pourquoi, comment, par qui, à quelle date et avec quelles preuves**.

---

## 4. Principes de construction

Une roadmap utile respecte les principes suivants.


## Phases d'une roadmap — Représentation visuelle

```mermaid
flowchart TD
    A["Vision<br/>(objectifs)"]
    B["Exploration<br/>(V0)"]
    C["Validation<br/>(V1)"]
    D["Amélioration<br/>(V1.x)"]
    E["Extension<br/>(V2)"]
    F["Stabilité &<br/>Maintenance"]
    
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    
    style A fill:#fff3e0
    style F fill:#f3e5f5
```



### 4.1 Partir du résultat, pas de la solution préférée

Les étapes doivent être reliées à un besoin ou à un résultat attendu. Une technologie, un outil ou un fournisseur ne constitue pas à lui seul un objectif.

### 4.2 Rendre visibles les dépendances

Une étape ne doit pas être annoncée comme immédiatement réalisable si elle dépend :

- d’une décision non prise ;
- d’un financement ;
- d’une autorisation ;
- d’une donnée manquante ;
- d’une compétence non disponible ;
- d’un partenaire externe ;
- d’une validation juridique ou éthique ;
- d’un résultat expérimental incertain.

### 4.3 Définir des critères de sortie

Une étape est terminée lorsque ses critères de sortie sont satisfaits, pas seulement lorsque du temps a été consacré au sujet.

### 4.4 Distinguer engagement et intention

Chaque élément de la roadmap doit préciser son niveau d’engagement.

| Niveau | Signification |
|---|---|
| **Engagé** | ressources et décision disponibles ; réalisation réellement planifiée |
| **Prévu** | intention validée, mais certaines conditions restent à réunir |
| **Exploratoire** | hypothèse à tester avant décision |
| **Optionnel** | utile mais non nécessaire au résultat principal |
| **Reporté** | volontairement repoussé |
| **Abandonné** | retiré de la trajectoire actuelle, avec justification |

### 4.5 Préserver la possibilité d’apprendre

Une roadmap peut être modifiée lorsque :

- une hypothèse est invalidée ;
- le besoin évolue ;
- le risque devient inacceptable ;
- une solution plus simple apparaît ;
- une contrainte externe change ;
- les ressources disponibles diminuent ou augmentent ;
- le projet ne produit plus suffisamment de valeur.

Modifier la roadmap n’est pas un échec si la modification est fondée, décidée et documentée.

---

## 5. Choisir le type de roadmap

Tous les projets ne suivent pas la même logique.

### 5.1 Roadmap par phases

Adaptée lorsque le projet traverse de grandes étapes distinctes : cadrage, conception, réalisation, lancement, exploitation, clôture.

### 5.2 Roadmap par versions

Adaptée aux produits ou services qui évoluent par versions successives.

Exemples de repères possibles :

- prototype ;
- version expérimentale ;
- version pilote ;
- première version utilisable ;
- version stabilisée ;
- évolution majeure.

Les numéros `V0`, `V1`, `V2` sont facultatifs. Ils ne doivent pas être utilisés s’ils créent une fausse impression de précision.

### 5.3 Roadmap par résultats

Adaptée lorsque l’essentiel est d’obtenir des effets mesurables plutôt que de produire des fonctionnalités.

Exemple :

1. rendre le service compréhensible ;
2. permettre son utilisation autonome ;
3. réduire les erreurs ;
4. assurer sa continuité ;
5. élargir son public.

### 5.4 Roadmap par capacités

Adaptée aux organisations ou systèmes qui doivent acquérir progressivement des capacités.

Exemples :

- observer ;
- décider ;
- produire ;
- contrôler ;
- publier ;
- maintenir ;
- transmettre.

### 5.5 Roadmap expérimentale

Adaptée lorsque la faisabilité ou la valeur sont incertaines.

Chaque étape doit alors comporter :

- une hypothèse ;
- une expérience ;
- une durée ou une limite ;
- un résultat observable ;
- une règle de décision : poursuivre, adapter ou arrêter.

### 5.6 Roadmap continue

Adaptée aux services permanents sans « fin » nette.

Elle peut être structurée autour de cycles :

- maintenir ;
- sécuriser ;
- améliorer ;
- simplifier ;
- renouveler ;
- retirer les éléments obsolètes.

### 5.7 Roadmap hybride

Un projet peut combiner plusieurs approches. Par exemple :

- phases générales ;
- versions pour le produit ;
- résultats pour les utilisateurs ;
- expériences pour les sujets incertains.

Le choix doit rester lisible. Une roadmap trop complexe perd sa fonction d’orientation.

---

## 6. État de départ

Avant de tracer la suite, décrire honnêtement la situation actuelle.

### 6.1 Fiche d’état initial

| Élément | Description |
|---|---|
| Date de référence | À compléter |
| État actuel du projet | À compléter |
| Résultats déjà obtenus | À compléter |
| Éléments disponibles | À compléter |
| Éléments manquants | À compléter |
| Décisions déjà prises | À compléter |
| Dettes ou problèmes connus | À compléter |
| Risques principaux | À compléter |
| Ressources disponibles | À compléter |
| Contraintes externes | À compléter |
| Prochaine décision nécessaire | À compléter |

Une roadmap fondée sur un état initial fictif produit rapidement des engagements irréalistes.

---

## 7. Horizon et niveaux de précision

Plus un horizon est lointain, moins il doit être détaillé.

### 7.1 Horizon proche

Il peut contenir :

- des résultats précis ;
- des responsables identifiés ;
- des critères de sortie ;
- des dépendances vérifiées ;
- des dates ou périodes réalistes.

### 7.2 Horizon intermédiaire

Il peut contenir :

- des objectifs structurants ;
- des hypothèses ;
- des dépendances encore ouvertes ;
- des fourchettes temporelles ;
- des décisions attendues.

### 7.3 Horizon lointain

Il doit surtout exprimer :

- une direction ;
- des possibilités ;
- des conditions de déclenchement ;
- des sujets à explorer.

Présenter une date lointaine précise sans preuve suffisante crée une fausse promesse.

---

## 8. Structure d’une étape

Chaque étape importante devrait être décrite avec les éléments suivants.

### 8.1 Fiche universelle d’étape

| Champ | Contenu attendu |
|---|---|
| Identifiant | code stable, par exemple `ETAPE-001` |
| Nom | formulation courte et compréhensible |
| Statut | proposé, engagé, en cours, bloqué, terminé, reporté, abandonné |
| Niveau d’engagement | engagé, prévu, exploratoire ou optionnel |
| Objectif | résultat recherché |
| Valeur attendue | utilité pour le projet ou ses bénéficiaires |
| Périmètre inclus | ce qui est couvert |
| Hors périmètre | ce qui ne l’est pas |
| Responsable | personne ou rôle responsable |
| Participants | personnes ou équipes concernées |
| Prérequis | éléments nécessaires avant de commencer |
| Dépendances | décisions, personnes, outils ou événements externes |
| Livrables ou résultats | éléments observables attendus |
| Critères de sortie | conditions pour déclarer l’étape terminée |
| Preuves | documents, mesures, validations ou tests attendus |
| Risques | principaux risques de l’étape |
| Hypothèses | éléments encore incertains |
| Date ou période cible | si pertinente et suffisamment fondée |
| Porte qualité | contrôle applicable avant passage à la suite |
| Étape suivante | suite prévue après validation |
| Dernière mise à jour | date et auteur |

---

## 9. Statuts d’avancement

Utiliser un vocabulaire stable.

| Statut | Définition |
|---|---|
| **Proposé** | étape envisagée mais non validée |
| **Validé** | étape approuvée mais pas encore commencée |
| **Prêt** | prérequis réunis, démarrage possible |
| **En cours** | travail commencé |
| **À vérifier** | réalisation annoncée, preuves ou contrôles encore nécessaires |
| **Bloqué** | impossible d’avancer sans résolution externe ou décision |
| **Suspendu** | interrompu volontairement |
| **Terminé** | critères de sortie et validations satisfaits |
| **Terminé avec réserves** | accepté malgré des réserves explicitement suivies |
| **Reporté** | déplacé à un horizon ultérieur |
| **Abandonné** | retiré de la roadmap avec justification |
| **Remplacé** | couvert par une autre étape ou trajectoire |

Le pourcentage d’avancement est facultatif. Il ne doit être utilisé que s’il repose sur une méthode cohérente. Un « 90 % » sans critères précis est souvent trompeur.

---

## 10. Dépendances

### 10.1 Types de dépendances

- décisionnelle ;
- humaine ;
- financière ;
- technique ;
- documentaire ;
- juridique ;
- réglementaire ;
- logistique ;
- matérielle ;
- contractuelle ;
- fournisseur ;
- donnée ;
- calendrier externe ;
- validation d’un bénéficiaire ou d’une autorité.

### 10.2 Registre synthétique des dépendances

| ID | Étape concernée | Dépendance | Responsable | Échéance ou condition | État | Solution de repli |
|---|---|---|---|---|---|---|
| DEP-001 | À compléter | À compléter | À compléter | À compléter | Ouverte | À compléter |

### 10.3 Dépendance critique

Une dépendance est critique lorsqu’elle peut :

- bloquer plusieurs étapes ;
- rendre le résultat inutilisable ;
- provoquer un retard majeur ;
- créer un risque juridique ou humain ;
- rendre une dépense inutile ;
- enfermer le projet chez un fournisseur ;
- empêcher le retour en arrière.

Les dépendances critiques doivent être visibles directement dans la roadmap.

---

## 11. Jalons

Un jalon est un événement observable marquant un passage important.

Exemples :

- cadrage validé ;
- budget obtenu ;
- prototype testé ;
- autorisation reçue ;
- première utilisation réelle ;
- documentation publiée ;
- migration terminée ;
- service ouvert ;
- audit réussi ;
- transfert de responsabilité effectué ;
- clôture approuvée.

### 11.1 Modèle de jalon

| Champ | Valeur |
|---|---|
| Identifiant | `JALON-001` |
| Nom | À compléter |
| Résultat observable | À compléter |
| Date ou condition | À compléter |
| Responsable de validation | À compléter |
| Preuves attendues | À compléter |
| Étapes débloquées | À compléter |
| État | À compléter |

Un jalon n’est pas une simple date. Il doit correspondre à un résultat ou une décision vérifiable.

---

## 12. Critères de passage

Avant de passer à l’étape suivante, vérifier au minimum :

- le résultat attendu de l’étape est obtenu ;
- les preuves nécessaires existent ;
- les risques bloquants sont traités ou acceptés explicitement ;
- les personnes responsables ont validé ;
- la documentation est à jour ;
- les impacts sur les personnes et les données ont été examinés ;
- les coûts futurs sont compris ;
- les réserves restantes sont attribuées et suivies ;
- l’étape suivante est réellement prête ;
- le passage ne viole pas la constitution du projet.

Les critères détaillés peuvent être liés à `16_QUALITY_GATE_0.md` et `23_CHECKLISTS_0.md`.

---

## 13. Priorisation

La roadmap ne doit pas transformer toutes les idées en engagements.

### 13.1 Questions de priorité

Pour chaque élément, examiner :

1. contribue-t-il directement au résultat attendu ?
2. répond-il à un besoin réel et vérifié ?
3. réduit-il un risque important ?
4. débloque-t-il d’autres étapes ?
5. est-il obligatoire ?
6. existe-t-il une solution plus simple ?
7. le projet possède-t-il les ressources nécessaires ?
8. son coût futur est-il soutenable ?
9. que se passe-t-il si on ne le fait pas maintenant ?
10. doit-il plutôt aller dans le parking ?

### 13.2 Catégories de priorité possibles

| Catégorie | Sens |
|---|---|
| **Critique** | nécessaire à la sécurité, la légalité, la continuité ou au résultat principal |
| **Haute** | forte valeur ou dépendance importante |
| **Normale** | utile, mais sans urgence particulière |
| **Faible** | amélioration secondaire |
| **À explorer** | valeur ou faisabilité encore inconnue |
| **Parking** | non retenu dans la trajectoire actuelle |

La priorité ne dépend pas uniquement de l’envie ou de la visibilité d’une fonctionnalité.

---

## 14. Incertitudes et hypothèses

Une roadmap honnête distingue les faits des hypothèses.

### 14.1 Registre des hypothèses de roadmap

| ID | Hypothèse | Étapes concernées | Méthode de vérification | Date limite | Résultat | Décision associée |
|---|---|---|---|---|---|---|
| HYP-001 | À compléter | À compléter | À compléter | À compléter | Non vérifiée | À compléter |

### 14.2 Règle

Une hypothèse critique non vérifiée ne doit pas être présentée comme un fait acquis. Elle doit conduire à :

- une recherche ;
- un test ;
- un prototype ;
- une consultation ;
- un devis ;
- une validation juridique ;
- ou une décision explicite d’accepter l’incertitude.

---

## 15. Scénarios et variantes

Lorsque l’avenir dépend d’une condition importante, prévoir plusieurs trajectoires.

### 15.1 Exemple de scénarios

| Scénario | Condition | Trajectoire |
|---|---|---|
| Minimal | ressources limitées | protéger le résultat essentiel et reporter les extensions |
| Référence | ressources prévues disponibles | suivre la trajectoire principale |
| Accéléré | ressources supplémentaires confirmées | avancer certaines étapes sans supprimer les contrôles |
| Dégradé | contrainte ou incident majeur | maintenir le service essentiel et activer le plan de repli |
| Arrêt | valeur insuffisante ou risque inacceptable | clôturer proprement et préserver les acquis utiles |

Les scénarios ne doivent pas servir à masquer l’absence de choix. Une trajectoire principale doit être identifiable.

---

## 16. Gestion des dates

### 16.1 Types de date

- date ferme : engagement réellement confirmé ;
- date cible : objectif raisonnable mais révisable ;
- période : mois, trimestre, saison ou fenêtre ;
- condition : démarrage après un événement ;
- horizon : proche, intermédiaire ou lointain ;
- sans date : élément non planifié ou exploratoire.

### 16.2 Règles

- ne pas inventer une date pour remplir une case ;
- distinguer date de début, date de résultat et date de validation ;
- documenter les contraintes externes ;
- mettre à jour les dates devenues impossibles ;
- conserver l’historique des changements significatifs ;
- ne pas accélérer en supprimant les contrôles essentiels ;
- éviter de présenter une estimation comme une certitude.

---

## 17. Ressources et capacité

Une roadmap doit rester compatible avec la capacité réelle.

Examiner :

- temps disponible ;
- compétences ;
- budget ;
- matériel ;
- disponibilité des décideurs ;
- charge de maintenance ;
- dépendances externes ;
- périodes d’absence ;
- obligations courantes ;
- marge pour les imprévus.

### 17.1 Tableau de capacité

| Ressource | Disponible | Nécessaire | Écart | Mesure prévue |
|---|---:|---:|---:|---|
| Temps | À compléter | À compléter | À compléter | À compléter |
| Budget | À compléter | À compléter | À compléter | À compléter |
| Compétences | À compléter | À compléter | À compléter | À compléter |
| Matériel | À compléter | À compléter | À compléter | À compléter |
| Prestataires | À compléter | À compléter | À compléter | À compléter |

Une roadmap qui dépasse durablement les ressources n’est pas ambitieuse : elle est inexécutable.

---

## 18. Risques liés à la trajectoire

Examiner notamment :

- accumulation de dépendances ;
- chemin critique trop fragile ;
- étape trop grande ;
- absence de solution de repli ;
- verrouillage fournisseur ;
- dette technique ou documentaire ;
- épuisement des personnes ;
- calendrier imposé sans moyens ;
- publication prématurée ;
- coût de maintenance sous-estimé ;
- migration irréversible ;
- promesse externe avant validation ;
- multiplication des objectifs ;
- perte de cohérence avec le besoin initial.

Les risques importants doivent être liés au registre des risques et aux décisions correspondantes.

---

## 19. Roadmap minimale

Pour un petit projet, la roadmap peut rester simple.

| Étape | Résultat attendu | Prérequis | Critère de sortie | Statut |
|---|---|---|---|---|
| 1. Comprendre | besoin et périmètre clarifiés | informations de départ | cadrage validé | À compléter |
| 2. Choisir | solution et trajectoire décidées | options comparées | décision enregistrée | À compléter |
| 3. Préparer | ressources et conditions réunies | budget, personnes, données | porte de préparation franchie | À compléter |
| 4. Réaliser | résultat principal produit | préparation terminée | résultat vérifiable | À compléter |
| 5. Vérifier | qualité, sécurité et conformité contrôlées | résultat disponible | réserves traitées ou acceptées | À compléter |
| 6. Livrer | résultat transmis ou mis en service | validation obtenue | réception confirmée | À compléter |
| 7. Maintenir ou clôturer | continuité ou fin propre organisée | responsabilités définies | transfert ou clôture validé | À compléter |

---

## 20. Modèle de roadmap détaillée

| ID | Horizon | Étape ou résultat | Engagement | Responsable | Dépendances | Critère de sortie | Période cible | Statut |
|---|---|---|---|---|---|---|---|---|
| ETAPE-001 | Proche | À compléter | Engagé | À compléter | À compléter | À compléter | À compléter | Proposé |
| ETAPE-002 | Proche | À compléter | Prévu | À compléter | ETAPE-001 | À compléter | À compléter | Proposé |
| ETAPE-003 | Intermédiaire | À compléter | Exploratoire | À compléter | À compléter | À compléter | À compléter | Proposé |
| ETAPE-004 | Lointain | À compléter | Optionnel | À compléter | À compléter | À compléter | À compléter | Proposé |

---

## 21. Modèle par versions

À utiliser seulement si la notion de version est réellement utile.

| Version | Finalité | Contenu principal | Hors périmètre | Critères de sortie | Dépendances | Statut |
|---|---|---|---|---|---|---|
| Prototype | vérifier la faisabilité | À compléter | À compléter | hypothèse principale vérifiée | À compléter | À compléter |
| Pilote | vérifier l’usage réel | À compléter | À compléter | retour d’usage exploitable | À compléter | À compléter |
| Première version utilisable | fournir le résultat essentiel | À compléter | À compléter | résultat principal utilisable et contrôlé | À compléter | À compléter |
| Stabilisation | rendre le résultat fiable et maintenable | À compléter | À compléter | incidents majeurs traités, documentation à jour | À compléter | À compléter |
| Évolution | étendre la valeur | À compléter | À compléter | bénéfice démontré | À compléter | À compléter |

Une première version utilisable n’est pas nécessairement minimale. Elle doit être adaptée au contexte, notamment lorsque la sécurité, le droit ou la continuité exigent un niveau élevé dès le départ.

---

## 22. Modèle expérimental

| Expérience | Hypothèse | Méthode | Limite | Indicateur | Résultat | Décision |
|---|---|---|---|---|---|---|
| EXP-001 | À compléter | À compléter | temps, budget ou périmètre | À compléter | Non réalisée | poursuivre / adapter / arrêter |

Une expérience doit être assez petite pour apprendre sans engager prématurément tout le projet.

---

## 23. Révision de la roadmap

### 23.1 Fréquence

La roadmap peut être revue :

- à chaque jalon ;
- après une décision structurante ;
- après un incident ;
- lorsque les ressources changent ;
- lorsqu’une hypothèse critique est vérifiée ou invalidée ;
- avant un engagement externe ;
- à une fréquence régulière adaptée au projet.

### 23.2 Questions de révision

- le résultat attendu est-il toujours pertinent ?
- l’ordre des étapes reste-t-il logique ?
- certaines dépendances ont-elles changé ?
- une étape est-elle devenue inutile ?
- un risque nouveau exige-t-il un changement ?
- les dates restent-elles crédibles ?
- la capacité réelle correspond-elle à la trajectoire ?
- les éléments exploratoires doivent-ils être décidés ?
- des sujets doivent-ils passer au parking ?
- la maintenance ou la clôture sont-elles suffisamment préparées ?

### 23.3 Historique des révisions

| Date | Modification | Motif | Décision ou preuve | Auteur |
|---|---|---|---|---|
| À compléter | Création de la roadmap | À compléter | À compléter | À compléter |

Les anciennes orientations importantes ne doivent pas disparaître sans explication. Elles peuvent être conservées dans l’historique ou dans une décision.

---

## 24. Communication

Une roadmap peut être diffusée à différents publics, mais le niveau de détail doit être adapté.

### 24.1 Version interne

Peut inclure :

- risques détaillés ;
- dépendances sensibles ;
- hypothèses ;
- contraintes de capacité ;
- arbitrages ;
- incertitudes.

### 24.2 Version externe

Doit :

- éviter les promesses non confirmées ;
- distinguer clairement les intentions des engagements ;
- protéger les informations confidentielles ;
- rester compréhensible ;
- ne pas masquer les conditions importantes ;
- respecter les obligations contractuelles et réglementaires.

### 24.3 Règle de cohérence

Les versions internes et externes peuvent avoir des niveaux de détail différents, mais elles ne doivent pas se contredire.

---

## 25. Changement urgent de trajectoire

En cas d’incident, de risque grave ou de contrainte nouvelle :

1. sécuriser les personnes, données et biens ;
2. suspendre les étapes risquées si nécessaire ;
3. établir les faits disponibles ;
4. identifier l’autorité de décision ;
5. choisir une mesure temporaire ;
6. documenter la décision urgente ;
7. informer les personnes concernées ;
8. réviser la roadmap ;
9. vérifier les impacts en cascade ;
10. organiser le retour à une trajectoire maîtrisée.

Une urgence ne justifie pas l’effacement des décisions ni l’absence de traçabilité.

---

## 26. Arrêt ou clôture anticipée

La roadmap doit aussi permettre d’arrêter proprement.

Un arrêt peut être décidé lorsque :

- le besoin n’existe plus ;
- la valeur attendue n’est pas démontrée ;
- le risque devient inacceptable ;
- les ressources nécessaires ne sont plus disponibles ;
- une obligation empêche la poursuite ;
- une autre solution répond mieux au besoin ;
- les coûts futurs dépassent les bénéfices ;
- la constitution du projet ne peut plus être respectée.

Avant l’arrêt :

- décider explicitement ;
- protéger les personnes et les données ;
- honorer ou clôturer les engagements ;
- préserver les éléments utiles ;
- documenter les acquis et limites ;
- informer les parties concernées ;
- appliquer le plan de cessation ou de clôture.

---

## 27. Anti-patterns de roadmap

À éviter :

- tout annoncer comme prioritaire ;
- confondre idée et engagement ;
- fixer des dates sans vérifier les dépendances ;
- présenter des hypothèses comme des certitudes ;
- détailler l’horizon lointain comme l’horizon proche ;
- mesurer uniquement la quantité produite ;
- conserver une étape devenue inutile par habitude ;
- ignorer la maintenance et la clôture ;
- cacher les blocages ;
- empiler les versions sans résultat utilisable ;
- utiliser la roadmap comme outil de pression ;
- modifier silencieusement les engagements ;
- confondre vitesse et valeur ;
- supprimer les contrôles pour tenir une date ;
- dépendre d’une personne ou d’un fournisseur sans solution de repli.

Voir également `21_ANTI_PATTERNS.md`.

---

## 28. Checklist de création

- [ ] L’état initial est décrit honnêtement.
- [ ] Le résultat attendu est clair.
- [ ] Le type de roadmap est adapté au projet.
- [ ] Les grandes étapes sont compréhensibles.
- [ ] Chaque étape apporte une valeur identifiable.
- [ ] Les dépendances principales sont visibles.
- [ ] Les hypothèses critiques sont distinguées des faits.
- [ ] Les critères de sortie sont définis.
- [ ] Les responsabilités sont identifiées.
- [ ] Le niveau d’engagement est indiqué.
- [ ] Les dates sont fondées ou présentées comme cibles.
- [ ] Les risques majeurs sont pris en compte.
- [ ] Les ressources correspondent à la trajectoire.
- [ ] Les sujets non retenus sont placés au parking.
- [ ] La maintenance, le transfert ou la clôture sont prévus.
- [ ] La roadmap respecte la constitution du projet.

---

## 29. Checklist de revue

- [ ] Les résultats attendus restent pertinents.
- [ ] Les étapes terminées possèdent leurs preuves.
- [ ] Les blocages sont explicites.
- [ ] Les dépendances sont à jour.
- [ ] Les dates impossibles ont été corrigées.
- [ ] Les nouveaux risques ont été intégrés.
- [ ] Les éléments exploratoires ont une règle de décision.
- [ ] Les changements importants sont tracés.
- [ ] Les versions diffusées ne se contredisent pas.
- [ ] Les réserves possèdent un responsable et une échéance.
- [ ] Les étapes futures restent compatibles avec la capacité réelle.
- [ ] La prochaine étape est réellement prête.

---

## 30. Fiche synthétique prête à remplir

### Identité

- **Projet :**
- **Responsable de la roadmap :**
- **Date de référence :**
- **Période couverte :**
- **Type de roadmap :**
- **Version du document :**

### Situation actuelle

- **État actuel :**
- **Résultats déjà obtenus :**
- **Problèmes principaux :**
- **Ressources disponibles :**
- **Décision urgente éventuelle :**

### Trajectoire

| Horizon | Résultat ou étape | Engagement | Dépendance principale | Critère de sortie | Statut |
|---|---|---|---|---|---|
| Maintenant |  |  |  |  |  |
| Ensuite |  |  |  |  |  |
| Plus tard |  |  |  |  |  |
| Exploratoire |  |  |  |  |  |

### Jalons

| Jalon | Condition ou date | Validateur | Preuve |
|---|---|---|---|
|  |  |  |  |

### Points ouverts

- **Hypothèses à vérifier :**
- **Risques :**
- **Décisions nécessaires :**
- **Éléments au parking :**
- **Scénario de repli :**

### Validation

- **Décideur :**
- **Date :**
- **Décision :** accepté / accepté avec réserves / à revoir
- **Réserves :**
- **Prochaine revue :**

---

## 31. Règle finale

> Une roadmap n’a pas pour fonction de prédire parfaitement l’avenir. Elle sert à rendre visible la meilleure trajectoire connue aujourd’hui, les conditions qui la rendent possible et les raisons qui justifieront de la modifier demain.

Une roadmap est fiable lorsqu’elle reste :

- reliée au résultat attendu ;
- compréhensible ;
- réaliste ;
- vérifiable ;
- révisable ;
- honnête sur ses incertitudes ;
- respectueuse des personnes, des ressources et des principes du projet.
