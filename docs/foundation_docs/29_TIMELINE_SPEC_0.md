# 29_TIMELINE_SPEC

> Statut : modèle universel à adapter · Source d’autorité : chronologie du projet

## Objectif

Définir comment construire, maintenir et utiliser une **chronologie fiable du projet**.

La timeline répond principalement aux questions suivantes :

- que s’est-il passé ;
- quand cela s’est-il passé ;
- dans quel ordre ;
- pendant quelle période ;
- à partir de quelle source ;
- avec quelles conséquences ;
- quelles dates sont certaines, prévues, estimées ou inconnues.

Elle peut concerner un projet logiciel, documentaire, commercial, associatif, culturel, scientifique, institutionnel, matériel, événementiel ou personnel.

## Principe

> Une chronologie organise les événements dans le temps ; elle ne remplace ni la roadmap, ni le changelog, ni le registre des décisions.

La timeline doit rester lisible, traçable et proportionnée au besoin réel.

Elle peut présenter :

- l’histoire complète du projet ;
- une période particulière ;
- la vie d’un livrable ;
- l’évolution d’une décision ;
- la succession des versions ;
- les incidents ;
- les changements d’organisation ;
- les échéances futures ;
- une combinaison de ces éléments.

## 1. Différence avec les autres documents

| Document | Question principale | Orientation |
|---|---|---|
| Roadmap | Où voulons-nous aller ? | principalement future |
| Planning | Qui fait quoi et quand ? | opérationnelle |
| Timeline | Que s’est-il passé, se passe ou doit se passer dans le temps ? | passée, présente et future |
| Changelog | Qu’est-ce qui a réellement changé entre deux états ? | historique des changements |
| ADR / décisions | Pourquoi un choix structurant a-t-il été pris ? | justification |
| Journal de travail | Quelles actions ont été réalisées au quotidien ? | suivi détaillé |
| Logs | Quels événements techniques ou opérationnels ont été enregistrés ? | traces brutes ou structurées |
| Rapport | Que faut-il comprendre d’une période ou d’un événement ? | analyse et synthèse |

Une même information peut être référencée dans plusieurs documents, mais elle ne doit pas être copiée intégralement sans nécessité.

## 2. Périmètre de la timeline

Avant de créer une timeline, préciser :

- son objectif ;
- son public ;
- la période couverte ;
- les types d’événements inclus ;
- les types d’événements exclus ;
- son niveau de détail ;
- sa fréquence de mise à jour ;
- sa source d’autorité ;
- la personne responsable.

### Exemple de cadrage

```markdown
Nom : Chronologie générale du projet
Période couverte : du lancement à la clôture
Public : équipe projet et partenaires autorisés
Granularité : événements structurants
Mise à jour : après chaque événement majeur
Responsable : [rôle ou nom]
Sources : décisions, changelog, comptes rendus et preuves datées
```

## 3. Types d’éléments temporels

### 3.1 Événement

Fait ponctuel ou considéré comme tel.

Exemples :

- décision validée ;
- contrat signé ;
- version publiée ;
- incident déclaré ;
- réunion tenue ;
- autorisation reçue ;
- changement d’équipe ;
- livraison effectuée.

### 3.2 Période

Intervalle ayant un début et une fin.

Exemples :

- phase d’étude ;
- période de test ;
- campagne de communication ;
- indisponibilité d’un service ;
- expérimentation ;
- consultation publique.

### 3.3 Jalon

Point de passage important permettant d’évaluer l’avancement ou d’autoriser la suite.

Exemples :

- cadrage validé ;
- prototype accepté ;
- contrôle juridique terminé ;
- mise en production ;
- clôture officielle.

### 3.4 Échéance

Date avant laquelle une action ou un résultat est attendu.

Une échéance peut être :

- ferme ;
- indicative ;
- réglementaire ;
- contractuelle ;
- dépendante d’une autre action ;
- encore non confirmée.

### 3.5 Fenêtre temporelle

Période pendant laquelle une action peut ou doit avoir lieu.

Exemples :

- maintenance autorisée entre 22 h et 2 h ;
- dépôt possible du 1er au 30 septembre ;
- consultation pendant quinze jours ;
- livraison prévue au cours du trimestre.

## 4. Statut des dates

Toutes les dates ne présentent pas le même niveau de certitude.

| Statut | Signification |
|---|---|
| Réalisée | événement effectivement survenu |
| Confirmée | date future officiellement validée |
| Prévue | date retenue pour l’organisation actuelle |
| Estimée | approximation fondée sur les informations disponibles |
| Souhaitée | objectif non encore engagé |
| Conditionnelle | dépend d’un événement ou d’une validation |
| Reportée | date initiale abandonnée au profit d’une nouvelle |
| Annulée | événement ou échéance supprimé |
| Inconnue | date non établie |
| Contestée | plusieurs sources ou interprétations divergent |

Une date estimée ou souhaitée ne doit jamais être présentée comme certaine.

## 5. Précision des dates

Utiliser le niveau de précision réellement connu :

- année : `2027` ;
- mois : `2027-03` ;
- jour : `2027-03-18` ;
- heure : `2027-03-18 14:30` ;
- période : `du 2027-03-01 au 2027-03-18` ;
- approximation : `vers mars 2027` ;
- incertitude : `entre mars et mai 2027`.

Ne pas inventer un jour ou une heure lorsqu’ils ne sont pas connus.

Pour les événements sensibles au fuseau horaire, préciser celui-ci :

```text
2027-03-18 14:30 Europe/Brussels
```

## 6. Fiche universelle d’événement

```markdown
### EVT-0001 — [Titre court]

- Date ou période :
- Statut temporel : réalisée / confirmée / prévue / estimée / autre
- Type : événement / jalon / échéance / période / incident / décision
- Domaine :
- Description :
- Importance : faible / moyenne / forte / critique
- Responsable ou acteur principal :
- Personnes ou entités concernées :
- Élément précédent :
- Élément suivant :
- Dépendances :
- Conséquences :
- Source ou preuve :
- Niveau de confidentialité : public / interne / restreint
- Documents liés :
- Dernière mise à jour :
```

Tous les champs ne sont pas obligatoires. Le projet conserve uniquement ceux qui apportent une valeur réelle.

## 7. Format minimal recommandé

Pour une timeline simple :

```markdown
## 2027

### Mars

- 2027-03-04 — Validation du cadrage.
- 2027-03-12 — Démarrage de la phase de réalisation.
- 2027-03-28 — Première revue qualité.

### Avril

- 2027-04-10 — Livraison du prototype.
- 2027-04-17 — Retour des utilisateurs pilotes.
```

## 8. Format tabulaire

```markdown
| Date / période | Statut | Événement | Responsable | Source | Conséquence |
|---|---|---|---|---|---|
| 2027-03-04 | Réalisée | Cadrage validé | Direction du projet | CR-004 | Réalisation autorisée |
| 2027-04 | Prévue | Tests utilisateurs | Équipe produit | Roadmap | Validation attendue |
```

Le tableau convient aux vues synthétiques. Une fiche détaillée reste préférable pour les événements complexes ou sensibles.

## 9. Chronologie passée, présente et future

### 9.1 Historique

La partie historique doit privilégier :

- les faits vérifiables ;
- les dates réelles ;
- les sources ;
- les corrections explicites ;
- les événements structurants.

### 9.2 Situation actuelle

La timeline peut indiquer :

- la phase en cours ;
- les périodes actives ;
- les échéances proches ;
- les événements bloqués ;
- les incertitudes actuelles.

### 9.3 Prévisions

Les éléments futurs doivent afficher clairement leur statut : confirmé, prévu, estimé, souhaité ou conditionnel.

La timeline future ne doit pas donner l’illusion qu’une intention est un engagement ferme.

## 10. Dépendances temporelles

Un événement peut dépendre :

- d’une décision ;
- d’une livraison ;
- d’un financement ;
- d’une autorisation ;
- de la disponibilité d’une personne ;
- d’un fournisseur ;
- d’une condition technique ;
- d’un délai légal ;
- d’un résultat expérimental.

### Types de relations

| Relation | Signification |
|---|---|
| Avant | A doit précéder B |
| Après | A ne peut commencer qu’après B |
| Simultané | A et B doivent se produire ensemble |
| Pendant | A doit avoir lieu durant B |
| Au plus tard | A doit être terminé avant une limite |
| Au plus tôt | A ne peut commencer avant une date |
| Conditionnel | A n’existe que si B se réalise |

Les dépendances critiques doivent également apparaître dans la roadmap ou le planning opérationnel.

## 11. Sources et preuves

Chaque événement important doit pouvoir être relié à une source lorsque cela est pertinent :

- décision formelle ;
- contrat ;
- courrier ;
- compte rendu ;
- facture ;
- preuve de livraison ;
- publication ;
- registre ;
- journal technique ;
- photographie ;
- résultat de test ;
- témoignage identifié ;
- donnée horodatée.

La timeline synthétise les sources ; elle ne doit pas modifier leur contenu.

En cas de divergence :

1. conserver les versions en présence ;
2. indiquer que la date ou l’événement est contesté ;
3. citer les sources ;
4. faire trancher la personne compétente ;
5. consigner la correction.

## 12. Corrections et révisions

Une erreur historique ne doit pas être masquée silencieusement.

### Modèle de correction

```markdown
- Entrée corrigée : EVT-0012
- Information précédente : livraison le 12 avril 2027
- Information corrigée : livraison le 14 avril 2027
- Motif : preuve de réception datée
- Source : [référence]
- Date de correction : 2027-04-20
- Auteur de la correction : [rôle ou nom]
```

Pour une date future reportée, conserver si utile :

- la date initiale ;
- la nouvelle date ;
- la date du report ;
- le motif ;
- les impacts.

## 13. Granularité

La granularité doit être adaptée au public.

### Vue stratégique

Conserve seulement :

- phases ;
- décisions majeures ;
- jalons ;
- incidents critiques ;
- livraisons ;
- changements structurants.

### Vue opérationnelle

Peut inclure :

- tâches importantes ;
- dépendances ;
- réunions ;
- validations ;
- tests ;
- passages de relais.

### Vue détaillée ou technique

Peut reprendre des événements nombreux ou automatisés, mais elle ne doit pas rendre la timeline générale illisible.

Lorsque les événements deviennent trop nombreux, créer des timelines spécialisées plutôt qu’un document unique surchargé.

## 14. Timelines spécialisées

Le projet peut maintenir plusieurs vues :

- timeline générale ;
- timeline des décisions ;
- timeline documentaire ;
- timeline des versions ;
- timeline juridique ;
- timeline financière ;
- timeline des incidents ;
- timeline des données ;
- timeline d’un fournisseur ;
- timeline d’un bénéficiaire ou dossier individuel, lorsque cela est légal et nécessaire ;
- timeline publique simplifiée.

Chaque vue doit indiquer sa source d’autorité et son niveau de confidentialité.

## 15. Données personnelles et informations sensibles

Une timeline peut révéler des informations sensibles par simple rapprochement de dates.

Avant de publier ou partager une chronologie, vérifier :

- si les noms sont nécessaires ;
- si certaines dates doivent être approximatives ;
- si des personnes peuvent être identifiées indirectement ;
- si un incident est encore confidentiel ;
- si une obligation de secret s’applique ;
- si la durée de conservation est justifiée ;
- si le public destinataire est autorisé.

Ne jamais utiliser la timeline comme outil de surveillance disproportionnée des personnes.

## 16. Événements impliquant des personnes

Pour les événements humains sensibles :

- distinguer les faits des appréciations ;
- éviter les formulations accusatoires non établies ;
- citer la source ;
- limiter l’accès ;
- prévoir un mécanisme de correction ;
- respecter les droits des personnes ;
- ne conserver que ce qui est utile au projet.

## 17. Automatisation

Une timeline peut être générée à partir de :

- changelogs ;
- systèmes de tickets ;
- calendriers ;
- bases de données ;
- journaux techniques ;
- historiques de versions ;
- outils de gestion de projet ;
- registres documentaires.

L’automatisation doit préciser :

- les sources importées ;
- les règles de sélection ;
- les transformations ;
- le fuseau horaire ;
- les doublons possibles ;
- le traitement des corrections ;
- la fréquence de génération ;
- la responsabilité de validation.

Une timeline générée automatiquement ne doit pas présenter des données brutes non vérifiées comme une interprétation humaine validée.

## 18. Représentations visuelles

Selon le besoin, la chronologie peut être représentée sous forme de :

- liste datée ;
- tableau ;
- frise chronologique ;
- diagramme de Gantt ;
- calendrier ;
- graphe de dépendances ;
- carte temporelle ;
- tableau de bord.

La version visuelle doit rester accompagnée d’une représentation textuelle ou exportable lorsque l’accessibilité, l’archivage ou la réutilisation l’exigent.

## 19. Accessibilité

Une chronologie accessible doit :

- ne pas reposer uniquement sur la couleur ;
- conserver un ordre de lecture logique ;
- utiliser des dates explicites ;
- expliquer les symboles ;
- offrir un équivalent textuel aux frises graphiques ;
- permettre la navigation au clavier lorsqu’elle est interactive ;
- rester compréhensible sans animation.

## 20. Responsabilités

| Rôle | Responsabilité possible |
|---|---|
| Responsable de la timeline | organise et maintient la chronologie |
| Producteur de l’information | fournit l’événement et sa source |
| Validateur | confirme les événements sensibles ou structurants |
| Responsable documentaire | contrôle cohérence, classement et conservation |
| Responsable sécurité ou juridique | contrôle les informations sensibles |
| Lecteur autorisé | signale les erreurs ou incohérences |

Une même personne peut remplir plusieurs rôles dans un petit projet.

## 21. Fréquence de mise à jour

La timeline peut être mise à jour :

- après chaque événement structurant ;
- lors d’une revue hebdomadaire ou mensuelle ;
- à chaque version ;
- avant une réunion de gouvernance ;
- lors d’un incident ;
- à la clôture d’une phase ;
- automatiquement, puis validée périodiquement.

Une chronologie rarement mise à jour doit indiquer sa date de dernière révision.

## 22. Archivage et conservation

À la clôture du projet :

- figer une version finale ;
- indiquer la période couverte ;
- conserver les sources indispensables ;
- retirer ou protéger les données devenues inutiles ;
- documenter les lacunes connues ;
- préciser si la timeline reste maintenue après la clôture.

Une timeline publique et une timeline interne peuvent avoir des durées de conservation différentes.

## 23. Critères d’acceptation

Une timeline est acceptable lorsque :

- son objectif et son périmètre sont clairs ;
- les dates utilisent un format cohérent ;
- le niveau de certitude est indiqué ;
- les événements structurants sont sourcés ;
- les faits sont distingués des prévisions ;
- les corrections restent traçables ;
- les dépendances critiques sont visibles ;
- les données sensibles sont maîtrisées ;
- la granularité convient au public ;
- les liens avec roadmap, décisions, changelog et logs sont cohérents ;
- la date de dernière mise à jour est connue ;
- une personne ou un rôle en assure la responsabilité.

## 24. Anti-patterns

Éviter :

- la frise jolie mais invérifiable ;
- les dates prévues présentées comme acquises ;
- les dates artificiellement précises ;
- la copie complète du changelog ;
- l’accumulation de micro-événements sans valeur ;
- la suppression silencieuse d’une ancienne date ;
- les événements sans source lorsqu’une preuve est nécessaire ;
- le mélange entre faits et commentaires ;
- une chronologie publique contenant des informations internes ;
- les couleurs sans légende ;
- l’absence de responsable ;
- une timeline automatiquement générée mais jamais contrôlée.

## 25. Modèle de timeline générale

```markdown
# TIMELINE — [Nom du projet]

> Période couverte :
> Public :
> Responsable :
> Dernière mise à jour :
> Sources principales :

## Avant le lancement

- [date ou période] — [événement]

## Lancement

- [date] — [événement]

## Réalisation

- [date ou période] — [événement]

## Mise en service ou publication

- [date] — [événement]

## Exploitation

- [date ou période] — [événement]

## Clôture ou suite

- [date] — [événement]

## Dates futures

- [date] — [statut] — [événement]

## Dates incertaines ou contestées

- [période] — [description et sources]
```

## 26. Registre synthétique

| ID | Date ou période | Statut | Type | Événement | Source | Confidentialité |
|---|---|---|---|---|---|---|
| EVT-0001 |  |  |  |  |  |  |

## 27. Liste de contrôle avant publication

- [ ] Le public destinataire est identifié.
- [ ] Les dates futures portent un statut explicite.
- [ ] Les faits importants sont sourcés.
- [ ] Les dates inconnues ne sont pas inventées.
- [ ] Les données personnelles ont été contrôlées.
- [ ] Les événements sensibles sont correctement restreints.
- [ ] Les anciennes dates reportées restent compréhensibles.
- [ ] La timeline ne contredit pas le changelog ou les ADR.
- [ ] Les légendes et symboles sont expliqués.
- [ ] Une version textuelle accessible existe.
- [ ] La date de dernière mise à jour est indiquée.

## 28. Relations avec les autres documents Fondation

- `03_RESULTAT_ATTENDU_0.md` définit les résultats et échéances attendus.
- `04_ARCHITECTURE_0.md` décrit les éléments structurants dont l’évolution peut être retracée.
- `06_REGISTRE_0.md` identifie les documents et preuves disponibles.
- `11_SYNCHRONISATION_0.md` traite les mises à jour entre sources.
- `16_QUALITY_GATE_0.md` fixe les validations nécessaires avant certains jalons.
- `18_INTERFACES_0.md` documente les échanges dont les événements peuvent apparaître dans la timeline.
- `19_ARCHITECTURE_DECISIONS_0.md` explique les décisions structurantes.
- `22_DECISION_TREE.md` aide à orienter les choix lorsqu’un événement exige une décision.
- `24_ROADMAP_0.md` présente la trajectoire future.
- `25_PARKING_0.md` conserve les idées et sujets différés.
- `27_CHANGELOG_SPEC_0.md` décrit les changements effectivement apportés.
- `28_LOG_SPEC_0.md` définit les traces détaillées ou automatisées.

## Conclusion

Une bonne timeline ne cherche pas à tout enregistrer.

Elle permet de comprendre l’ordre des événements, de distinguer les faits des prévisions et de retrouver les preuves utiles sans réécrire toute l’histoire du projet.
