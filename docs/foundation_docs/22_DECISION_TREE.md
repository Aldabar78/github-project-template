# 22_DECISION_TREE

> Statut : modèle universel · Source d’autorité : **règles d’orientation, d’escalade et d’arrêt**

## Objectif

Fournir des règles simples et vérifiables pour savoir quand :

- agir directement ;
- demander une information ;
- proposer plusieurs options ;
- réaliser un essai limité ;
- demander une validation ;
- reporter une décision ;
- refuser une action ;
- arrêter une opération en cours.

Ce document s’applique aux personnes, équipes, prestataires, outils automatiques et systèmes d’intelligence artificielle participant au projet.

Il ne remplace pas la gouvernance, les responsabilités ou les procédures spécialisées. Il aide à choisir le bon chemin lorsqu’une situation n’est pas immédiatement évidente.

---

## Principe directeur

> Plus une décision est difficile à annuler, risquée ou lourde de conséquences, plus la validation doit être explicite et confiée à une personne disposant de l’autorité nécessaire.

En cas d’incertitude importante :

1. ne pas inventer ;
2. ne pas masquer le doute ;
3. préserver l’existant ;
4. décrire le blocage ;
5. proposer des options compréhensibles ;
6. transmettre la décision au bon niveau.

---

## 1. Questions initiales

Avant toute action importante, répondre dans l’ordre :

1. **L’objectif est-il compris ?**
2. **L’action appartient-elle au périmètre autorisé ?**
3. **La personne ou le système possède-t-il l’autorité nécessaire ?**
4. **Les informations disponibles sont-elles suffisantes et fiables ?**
5. **L’action est-elle réversible ?**
6. **Peut-elle affecter des personnes, des données, des droits, de l’argent ou la sécurité ?**
7. **Existe-t-il une règle, une décision ou une obligation applicable ?**
8. **Une preuve ou une validation doit-elle être conservée ?**

Si une réponse essentielle manque, l’action doit être ralentie, limitée ou arrêtée.

---

## 2. Arbre général de décision

```text
Une action est envisagée
        │
        ├── Objectif incompris ? ── oui ──> demander une clarification
        │
        ├── Hors périmètre ? ────── oui ──> transmettre ou refuser
        │
        ├── Autorité insuffisante ? oui ──> demander validation
        │
        ├── Information critique manquante ? oui ──> rechercher ou suspendre
        │
        ├── Risque élevé / action irréversible ? oui ──> validation explicite
        │
        ├── Règle ou obligation applicable ? oui ──> appliquer et documenter
        │
        ├── Incertitude limitée et test sans danger possible ? oui ──> expérimenter
        │
        └── Action courante, autorisée, maîtrisée ──> agir et tracer si nécessaire
```


## 2b. Arbre général de décision — Représentation visuelle

```mermaid
flowchart TD
    A["Une action est<br/>envisagée ?"]
    B{{"Objectif<br/>incompris ?"}}
    C{{"Hors<br/>périmètre ?"}}
    D{{"Autorité<br/>insuffisante ?"}}
    E{{"Info critique<br/>manquante ?"}}
    F{{"Risque élevé /<br/>irréversible ?"}}
    G{{"Règle<br/>applicable ?"}}
    H{{"Expérience<br/>possible ?"}}
    
    A -->|Oui| B
    B -->|Oui| CLARIFY["Demander clarification"]
    B -->|Non| C
    C -->|Oui| TRANSMIT["Transmettre ou refuser"]
    C -->|Non| D
    D -->|Oui| VALIDATE["Demander validation"]
    D -->|Non| E
    E -->|Oui| SEARCH["Rechercher ou suspendre"]
    E -->|Non| F
    F -->|Oui| APPROVE["Validation explicite"]
    F -->|Non| G
    G -->|Oui| APPLY["Appliquer et documenter"]
    G -->|Non| H
    H -->|Oui| EXPERIMENT["Expérimenter"]
    H -->|Non| ACTION["Agir et tracer"]
    EXPERIMENT --> ACTION
    APPLY --> ACTION
    APPROVE --> ACTION
    VALIDATE --> ACTION
    TRANSMIT --> ACTION
    CLARIFY --> ACTION
    SEARCH --> ACTION
```


---

## 3. Niveaux de décision

| Niveau | Situation | Réponse attendue |
|---|---|---|
| D0 — courant | action habituelle, faible risque, réversible | agir selon les règles existantes |
| D1 — à confirmer | détail incomplet mais impact limité | demander une précision ciblée |
| D2 — à proposer | plusieurs options raisonnables | présenter les options et conséquences |
| D3 — à valider | impact important, coût, engagement ou changement structurant | obtenir une validation explicite |
| D4 — à escalader | enjeu juridique, humain, financier, sécuritaire ou conflit d’autorité | transmettre au responsable compétent |
| D5 — à arrêter | danger immédiat, action interdite, perte probable ou absence totale de contrôle | interrompre et sécuriser |

Chaque projet peut adapter les noms, mais doit conserver l’idée d’une progression du risque et de l’autorité.

---

## 4. Arrêt obligatoire

Une action ne doit pas continuer sans validation lorsqu’elle :

1. met en danger une personne ou un bien ;
2. risque de supprimer, écraser ou rendre indisponible une source importante ;
3. engage des dépenses, un contrat ou une responsabilité non autorisés ;
4. traite des données sensibles sans base, protection ou finalité claire ;
5. peut enfreindre une loi, une licence, un règlement ou un droit ;
6. publie une information confidentielle ou non validée ;
7. modifie une décision fondatrice ou une règle de gouvernance ;
8. provoque un changement difficilement réversible ;
9. repose sur une information critique non vérifiée ;
10. masque une erreur, un incident ou une incertitude ;
11. automatise une décision sensible sans contrôle humain prévu ;
12. crée un conflit d’intérêts non traité ;
13. dépasse le mandat donné ;
14. contredit une source d’autorité sans procédure d’arbitrage ;
15. nécessite une compétence professionnelle que l’intervenant ne possède pas.

L’arrêt n’est pas un échec. C’est une mesure de protection du projet et des personnes.

---

## 5. Arbre — information manquante

```text
Une information manque
        │
        ├── Est-elle nécessaire à la sécurité, au droit ou à la validité ?
        │       └── oui ──> arrêter et obtenir l’information
        │
        ├── Peut-elle être trouvée dans une source autorisée ?
        │       └── oui ──> rechercher, citer et vérifier
        │
        ├── Une hypothèse limitée permet-elle d’avancer sans risque ?
        │       └── oui ──> noter explicitement l’hypothèse
        │
        └── Sinon ──> proposer les options et demander une décision
```

Une hypothèse ne doit jamais être présentée comme un fait établi.

---

## 6. Arbre — choisir entre plusieurs options

```text
Plusieurs options existent
        │
        ├── Une option est-elle interdite ou incompatible ? ──> l’écarter et expliquer
        │
        ├── Une option respecte-t-elle mieux les principes fondateurs ? ──> la privilégier
        │
        ├── Les différences sont-elles importantes ? ──> comparer coûts, risques et effets
        │
        ├── La décision est-elle réversible ? ──> préférer l’option testable
        │
        └── La décision engage-t-elle durablement le projet ? ──> formaliser une décision
```

La comparaison peut prendre en compte :

- adéquation au besoin ;
- simplicité ;
- coût total ;
- délai ;
- dépendances ;
- sécurité ;
- accessibilité ;
- maintenabilité ;
- impact humain et environnemental ;
- conformité ;
- réversibilité ;
- capacité de sortie.

---

## 7. Arbre — expérimenter avant de décider

```text
Décision incertaine
        │
        ├── Un test limité est-il possible ? ── non ──> analyser puis valider
        │
        ├── Le test est-il sans danger et réversible ? ── non ──> validation préalable
        │
        ├── Les critères de réussite sont-ils définis ? ── non ──> les définir
        │
        ├── La durée et le périmètre sont-ils limités ? ── non ──> les limiter
        │
        └── oui ──> tester, observer, documenter, décider
```

Une expérimentation doit préciser :

- la question testée ;
- le périmètre ;
- la durée ;
- le responsable ;
- les données utilisées ;
- les critères de réussite et d’arrêt ;
- les personnes informées ;
- la manière de revenir en arrière.

---

## 8. Arbre — nouvelle demande ou nouvelle idée

```text
Nouvelle demande
        │
        ├── Sert-elle la finalité du projet ? ── non ──> écarter ou placer au parking
        │
        ├── Répond-elle à un besoin réel et identifié ? ── non ──> clarifier
        │
        ├── Est-elle urgente et importante ? ── oui ──> prioriser
        │
        ├── Nécessite-t-elle une décision structurante ? ── oui ──> ADR / validation
        │
        ├── Peut-elle attendre sans dommage ? ── oui ──> parking ou roadmap
        │
        └── Sinon ──> intégrer au plan de travail
```

Une idée séduisante n’est pas automatiquement une priorité.

---

## 9. Arbre — modification d’un élément existant

```text
Modification envisagée
        │
        ├── L’élément est-il une source d’autorité ? ── oui ──> procédure formelle
        │
        ├── Des utilisateurs ou partenaires dépendent-ils de l’ancien comportement ?
        │       └── oui ──> analyser compatibilité et migration
        │
        ├── Peut-on sauvegarder ou versionner avant modification ?
        │       └── oui ──> le faire
        │
        ├── Le retour arrière est-il testé ? ── non ──> le préparer
        │
        └── Modifier, vérifier, documenter et communiquer
```

Avant toute suppression, vérifier :

- que l’élément n’est plus utilisé ;
- qu’aucune obligation de conservation ne s’applique ;
- que les dépendances sont connues ;
- qu’une copie ou un historique existe si nécessaire ;
- que la personne autorisée a validé la suppression.

---

## 10. Arbre — incident ou anomalie

```text
Incident détecté
        │
        ├── Danger immédiat ? ── oui ──> sécuriser et interrompre
        │
        ├── Données ou personnes affectées ? ── oui ──> protéger et notifier selon procédure
        │
        ├── Cause connue et correction sûre ? ── oui ──> corriger puis vérifier
        │
        ├── Cause inconnue ? ──> préserver les preuves et diagnostiquer
        │
        ├── Risque de récidive ? ──> mettre une mesure préventive
        │
        └── Documenter l’incident, les décisions et les suites
```

Ne jamais :

- effacer les traces utiles ;
- inventer une cause ;
- déclarer l’incident résolu sans vérification ;
- minimiser un impact non évalué.

---

## 11. Arbre — données personnelles ou sensibles

```text
Données envisagées
        │
        ├── Sont-elles réellement nécessaires ? ── non ──> ne pas les collecter
        │
        ├── La finalité est-elle claire et autorisée ? ── non ──> arrêter
        │
        ├── Les personnes sont-elles informées lorsque requis ? ── non ──> régulariser
        │
        ├── Accès, conservation et suppression sont-ils maîtrisés ? ── non ──> sécuriser
        │
        ├── Un prestataire ou une IA externe les reçoit-il ? ── oui ──> évaluer et valider
        │
        └── Traiter uniquement le minimum nécessaire
```

---

## 12. Arbre — recours à une intelligence artificielle

```text
Usage d’IA envisagé
        │
        ├── L’usage est-il autorisé par la charte ? ── non ──> refuser
        │
        ├── Des données sensibles sont-elles transmises ? ── oui ──> protection/validation
        │
        ├── La sortie influence-t-elle une décision importante ? ── oui ──> contrôle humain
        │
        ├── Le résultat peut-il être vérifié ? ── non ──> ne pas l’utiliser comme preuve
        │
        ├── Une personne pourrait-elle être lésée ? ── oui ──> évaluation renforcée
        │
        └── Utiliser, vérifier, tracer et assumer humainement
```

Référence : `20_CHARTE_IA_0.md`.

---

## 13. Arbre — dépendance, fournisseur ou outil externe

```text
Nouvelle dépendance
        │
        ├── Besoin réel ? ── non ──> ne pas ajouter
        │
        ├── Solution existante suffisante ? ── oui ──> réutiliser
        │
        ├── Conditions, licence et coût connus ? ── non ──> vérifier
        │
        ├── Données ou accès sensibles impliqués ? ── oui ──> évaluation renforcée
        │
        ├── Sortie ou remplacement possible ? ── non ──> accepter explicitement le risque
        │
        └── Documenter, tester et surveiller
```

Références : `13_LICENSE_POLICY_0.md`, `14_DEPENDANCES_0.md`, `18_INTERFACES_0.md`.

---

## 14. Arbre — publier ou communiquer

```text
Contenu prêt à être diffusé
        │
        ├── Public et destinataires identifiés ? ── non ──> clarifier
        │
        ├── Faits et chiffres vérifiés ? ── non ──> vérifier
        │
        ├── Droits, confidentialité et consentements respectés ? ── non ──> arrêter
        │
        ├── Validation requise obtenue ? ── non ──> faire valider
        │
        ├── Format accessible et compréhensible ? ── non ──> adapter
        │
        └── Publier, dater et conserver la version de référence
```

---

## 15. Arbre — accepter une dérogation

Une dérogation est exceptionnelle. Elle ne doit pas devenir une manière habituelle de contourner les règles.

```text
Dérogation demandée
        │
        ├── Règle concernée clairement identifiée ? ── non ──> refuser
        │
        ├── Motif légitime et documenté ? ── non ──> refuser
        │
        ├── Risques compris et acceptables ? ── non ──> refuser
        │
        ├── Mesures compensatoires prévues ? ── non ──> compléter
        │
        ├── Durée et responsable définis ? ── non ──> compléter
        │
        └── Autoriser, suivre et réexaminer à l’échéance
```

---

## 16. Filtre de cohérence

Toute décision importante doit être confrontée aux questions suivantes :

1. Sert-elle la finalité du projet ?
2. Respecte-t-elle les principes fondateurs ?
3. Protège-t-elle les personnes concernées ?
4. Les conséquences négatives sont-elles connues et assumées ?
5. Le projet possède-t-il les moyens de l’appliquer et de la maintenir ?
6. La décision reste-t-elle compréhensible et justifiable ?
7. Existe-t-il une solution plus simple ou plus réversible ?
8. Comment saura-t-on si la décision fonctionne réellement ?

Une réponse négative n’interdit pas automatiquement la décision, mais elle impose une justification.

---

## 17. Comment demander une décision

Lorsqu’une validation humaine est nécessaire, présenter :

```markdown
## Décision demandée

- Sujet :
- Contexte :
- Pourquoi une décision est nécessaire :
- Échéance éventuelle :
- Responsable de la décision :

### Option A
- Description :
- Avantages :
- Inconvénients :
- Coût / délai :
- Risques :
- Réversibilité :

### Option B
- Description :
- Avantages :
- Inconvénients :
- Coût / délai :
- Risques :
- Réversibilité :

### Recommandation argumentée

### Conséquence en l’absence de décision
```

Ne pas surcharger la personne qui décide avec des détails inutiles. Ne pas cacher les conséquences importantes.

---

## 18. Registre des escalades et arrêts

| ID | Date | Sujet | Niveau | Motif | Action suspendue | Décideur | Décision | Suite |
|---|---|---|---|---|---|---|---|---|
| ESC-001 | AAAA-MM-JJ |  | D3 |  |  |  |  |  |

Ce registre peut être intégré au registre général du projet si celui-ci existe déjà.

---

## 19. Liste de contrôle rapide

Avant d’agir :

- [ ] Je comprends le résultat recherché.
- [ ] L’action appartient à mon mandat.
- [ ] Les informations indispensables sont disponibles.
- [ ] Les faits sont distingués des hypothèses.
- [ ] Les conséquences principales ont été envisagées.
- [ ] Les personnes, données et droits sont protégés.
- [ ] L’action est réversible ou explicitement validée.
- [ ] La bonne personne prend la décision.
- [ ] Les preuves nécessaires seront conservées.
- [ ] Je sais quand m’arrêter si la situation change.

---

## 20. Adaptation au projet

Chaque projet doit préciser au minimum :

| Élément | Valeur du projet |
|---|---|
| décisions pouvant être prises sans validation | À compléter |
| seuils financiers | À compléter |
| actions irréversibles | À compléter |
| données considérées sensibles | À compléter |
| personnes habilitées à valider | À compléter |
| canal d’urgence | À compléter |
| registre utilisé | À compléter |
| délai maximal d’escalade | À compléter |
| règles de publication | À compléter |
| procédure d’arrêt | À compléter |

---

## 21. Documents liés

- `01_CONSTITUTION_0.md` — principes et invariants du projet ;
- `04_ARCHITECTURE_0.md` — organisation et frontières ;
- `06_REGISTRE_0.md` — traçabilité générale ;
- `12_SECURITY_0.md` — décisions liées à la sécurité ;
- `13_LICENSE_POLICY_0.md` — licences et droits d’utilisation ;
- `14_DEPENDANCES_0.md` — dépendances externes ;
- `18_INTERFACES_0.md` — échanges et frontières ;
- `19_ARCHITECTURE_DECISIONS_0.md` — décisions structurantes ;
- `20_CHARTE_IA_0.md` — usages de l’intelligence artificielle ;
- `21_ANTI_PATTERNS.md` — mauvaises pratiques à éviter ;
- `25_PARKING_0.md` — sujets reportés ou non décidés.

---

## Principe final

> Décider vite n’est utile que lorsque le projet sait qui décide, sur quelles informations, avec quelles conséquences et avec quelle possibilité de revenir en arrière.

<!-- Modèle universel Fondation — arbre de décision, escalade et arrêt. -->
