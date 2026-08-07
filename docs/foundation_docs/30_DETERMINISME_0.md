# 30_DETERMINISME

> Statut : modèle universel à adapter · Source d’autorité : règles de reproductibilité, de stabilité et de maîtrise des variations

## Objectif

Définir les règles qui permettent d’obtenir un résultat **identique, équivalent ou explicablement différent** lorsqu’une même opération est répétée dans les mêmes conditions.

Le déterminisme ne concerne pas uniquement le code. Il peut aussi s’appliquer à :

- un calcul ;
- une transformation de données ;
- un export ;
- une génération documentaire ;
- une procédure métier ;
- une attribution automatique ;
- une décision assistée ;
- un classement ;
- un tirage contrôlé ;
- une fabrication ;
- une publication récurrente ;
- une opération humaine standardisée.

Le but n’est pas de supprimer toute variation. Il est de distinguer :

1. ce qui doit rester stable ;
2. ce qui peut varier ;
3. ce qui dépend explicitement d’un contexte ;
4. ce qui relève d’un aléa volontaire ;
5. ce qui constitue une anomalie.

---

## Principe général

> À conditions équivalentes, un processus maîtrisé doit produire un résultat identique ou une variation prévue, explicable et traçable.

Une différence de résultat ne doit jamais être attribuée vaguement au système, à l’outil ou au hasard. Elle doit pouvoir être reliée à :

- une entrée différente ;
- une règle différente ;
- une version différente ;
- un contexte différent ;
- une date ou une heure volontairement prise en compte ;
- un choix humain ;
- un aléa explicitement prévu ;
- une source externe ayant changé ;
- une erreur ou un incident.

---

## 1. Niveaux de reproductibilité

Tous les projets n’ont pas besoin du même niveau de déterminisme.

| Niveau | Attente | Exemple |
|---|---|---|
| D0 — Non requis | le résultat peut varier librement | séance créative exploratoire |
| D1 — Cohérence | le résultat doit respecter les mêmes règles générales | compte rendu rédigé par plusieurs personnes |
| D2 — Équivalence | le résultat peut différer dans la forme, mais pas dans le sens ou la valeur | export PDF et HTML d’un même contenu |
| D3 — Identité fonctionnelle | mêmes entrées → mêmes décisions, calculs ou effets | calcul tarifaire |
| D4 — Identité stricte | mêmes entrées → sortie identique caractère par caractère ou octet par octet | archive de référence, empreinte, fichier généré |

Le niveau attendu doit être fixé pour chaque processus important.

### Modèle

| Processus | Niveau attendu | Variations autorisées | Preuve |
|---|---|---|---|
|  | D0 / D1 / D2 / D3 / D4 |  |  |

---

## 2. Périmètre du déterminisme

Pour chaque processus, préciser :

- l’entrée ;
- la règle appliquée ;
- le contexte ;
- la version de la règle ;
- la sortie ;
- les variations autorisées ;
- les éléments exclus ;
- la preuve attendue.

### Fiche de cadrage

```markdown
## Processus : [nom]

- Responsable :
- Niveau de déterminisme attendu : D0 / D1 / D2 / D3 / D4
- Entrées :
- Contexte pris en compte :
- Règles appliquées :
- Version des règles :
- Sorties :
- Variations autorisées :
- Sources externes :
- Aléa volontaire : oui / non
- Preuve de reproductibilité :
- Procédure en cas d’écart :
```

---

## 3. Entrées maîtrisées

Un résultat ne peut être reproductible que si les entrées sont identifiées.

Les entrées peuvent inclure :

- des fichiers ;
- des données ;
- des réponses humaines ;
- des paramètres ;
- une configuration ;
- une version logicielle ;
- un modèle d’IA ;
- une date de référence ;
- une devise ;
- une unité ;
- un état précédent ;
- une source externe ;
- un ordre de traitement.

### Règles

1. Toute entrée importante doit être nommée.
2. Sa version ou sa date doit être connue lorsque cela influence le résultat.
3. Les valeurs par défaut doivent être explicites.
4. Une entrée absente, vide ou invalide doit avoir un comportement défini.
5. Les dépendances implicites doivent être supprimées ou documentées.
6. Les paramètres sensibles doivent être validés avant exécution.

---

## 4. Contexte et environnement

Un même processus peut produire des résultats différents selon :

- le système d’exploitation ;
- la langue ou la locale ;
- le fuseau horaire ;
- la résolution d’écran ;
- la version d’un outil ;
- le navigateur ;
- la configuration régionale ;
- les droits d’accès ;
- le matériel ;
- la disponibilité d’un service externe ;
- la personne qui réalise l’opération.

Ces influences doivent être :

- neutralisées ;
- fixées ;
- enregistrées ;
- ou reconnues comme variations autorisées.

### Matrice de contexte

| Élément de contexte | Influence possible | Règle choisie |
|---|---|---|
| Fuseau horaire | changement de date | utiliser une zone explicite |
| Langue | tri ou format | fixer la locale ou définir un tri neutre |
| Version d’outil | rendu différent | verrouiller ou enregistrer la version |
| Personne | interprétation | procédure, formation ou double validation |

---

## 5. Temps, dates et horodatages

Le temps est une source fréquente de variation.

### Règles

- distinguer la **date métier** de la date d’exécution ;
- distinguer la date certaine, prévue, estimée ou inconnue ;
- utiliser un fuseau horaire explicite lorsque nécessaire ;
- ne pas intégrer un horodatage dans un contenu qui doit rester strictement identique ;
- isoler les métadonnées d’exécution des données de référence ;
- fixer une date de référence pour les tests ;
- documenter les règles de changement d’heure ;
- éviter les expressions relatives ambiguës dans les preuves durables.

### Exemple

Un rapport peut contenir :

- un contenu calculé à partir des données du 5 août 2026 ;
- une métadonnée indiquant qu’il a été généré le 6 août 2026 à 09:12.

La seconde information ne doit pas modifier les calculs du premier contenu.

---

## 6. Ordre et tri

L’ordre implicite est une source classique d’incohérence.

Tout ordre observable doit être défini par une règle :

- alphabétique ;
- chronologique ;
- numérique ;
- par priorité ;
- par identifiant ;
- par date de création ;
- par ordre manuel validé.

### Règles

- ne pas dépendre de l’ordre de lecture d’un dossier, d’une base ou d’une API ;
- préciser la gestion des majuscules, accents et caractères spéciaux ;
- prévoir une clé secondaire en cas d’égalité ;
- conserver un tri stable ;
- ne pas laisser un outil choisir silencieusement l’ordre final.

---

## 7. Noms, identifiants et chemins

Les règles de nommage doivent éviter qu’un même élément reçoive plusieurs identités selon l’environnement.

### Principes

- privilégier les identifiants stables ;
- distinguer l’identifiant du libellé affiché ;
- éviter les chemins absolus dans les données portables ;
- définir les séparateurs et caractères autorisés ;
- préciser la sensibilité à la casse ;
- normaliser les espaces et caractères Unicode si nécessaire ;
- détecter les collisions ;
- ne jamais écraser silencieusement un élément existant.

### Exemple de fonction de normalisation à adapter

1. prendre le nom fourni explicitement, sinon le nom de la source ;
2. supprimer les espaces inutiles ;
3. appliquer une casse définie ;
4. normaliser les caractères Unicode ;
5. remplacer les séparateurs interdits ;
6. réduire les séparateurs répétés ;
7. appliquer une longueur maximale ;
8. produire une valeur de repli si le résultat est vide ;
9. signaler toute collision.

Cette procédure n’est qu’un modèle. Chaque projet doit choisir sa règle selon ses contraintes linguistiques, juridiques et techniques.

---

## 8. Texte et encodage

Pour les sorties textuelles reproductibles, définir :

- l’encodage ;
- la présence ou non d’un BOM ;
- les fins de ligne ;
- la normalisation Unicode ;
- les espaces de fin de ligne ;
- la terminaison finale du fichier ;
- le format des nombres ;
- la langue ;
- la ponctuation ;
- les règles de typographie.

### Valeurs souvent adaptées

- UTF-8 ;
- fins de ligne `\n` ;
- Unicode NFC ;
- absence d’espaces finaux ;
- une fin de ligne finale ;
- séparateur décimal défini selon le format cible.

Ces choix ne sont pas obligatoires, mais ils doivent être explicites.

---

## 9. Nombres, devises, unités et arrondis

Un calcul reproductible exige des règles précises.

Définir :

- l’unité de stockage ;
- l’unité d’affichage ;
- la précision ;
- la méthode d’arrondi ;
- le moment de l’arrondi ;
- la devise ;
- le taux de conversion utilisé ;
- la date du taux ;
- le traitement des valeurs manquantes ;
- les limites minimales et maximales.

### Exemple

```markdown
- Montants stockés en centimes entiers.
- Calculs intermédiaires sans arrondi prématuré.
- Arrondi commercial à deux décimales au résultat final.
- Devise obligatoire dans chaque échange externe.
```

---

## 10. Sérialisation et formats structurés

Pour JSON, YAML, XML, CSV ou formats analogues, préciser :

- l’ordre des champs ;
- les champs obligatoires ;
- les valeurs nulles ;
- les types ;
- le format des dates ;
- les nombres ;
- l’échappement ;
- l’encodage ;
- le séparateur ;
- la version du schéma.

Pour une identité stricte, il peut être nécessaire de fixer :

- l’ordre des clés ;
- l’indentation ;
- les espaces ;
- le caractère de fin de ligne ;
- la représentation des nombres ;
- l’ordre des collections.

---

## 11. Empreintes et preuves d’intégrité

Une empreinte permet de vérifier qu’un contenu n’a pas changé.

### Règles

- préciser l’algorithme ;
- préciser exactement les octets ou données couverts ;
- exclure les métadonnées variables si elles ne font pas partie du contenu ;
- ne pas utiliser une empreinte comme preuve d’auteur ou de date sans mécanisme complémentaire ;
- conserver la méthode de calcul ;
- recalculer l’empreinte après toute transformation pertinente.

Une empreinte identique prouve l’identité du contenu comparé selon la méthode choisie, pas l’ensemble de son histoire.

---

## 12. Archives et paquets reproductibles

Pour rendre une archive reproductible, définir :

- l’ordre des entrées ;
- les noms internes ;
- les permissions ;
- les dates internes ;
- le niveau de compression ;
- les fichiers inclus ou exclus ;
- les métadonnées ;
- le format et sa version.

Une archive contenant automatiquement l’heure actuelle ne peut pas être identique octet par octet, même si son contenu logique est inchangé.

---

## 13. Données externes et services tiers

Une source externe peut évoluer sans que le projet change.

Pour chaque dépendance externe, préciser :

- la source ;
- la date de consultation ;
- la version ou l’identifiant obtenu ;
- les règles de cache ;
- la durée de validité ;
- le comportement en cas d’indisponibilité ;
- la stratégie en cas de résultat modifié ;
- la conservation éventuelle d’un instantané.

### Approches possibles

- figer un instantané ;
- enregistrer la réponse brute ;
- utiliser une version d’API ;
- autoriser explicitement les variations ;
- comparer les changements avant application ;
- demander une validation humaine.

---

## 14. Intelligence artificielle

Les systèmes d’IA générative ne sont généralement pas strictement déterministes.

Même avec une demande identique, le résultat peut varier selon :

- le modèle ;
- sa version ;
- les paramètres ;
- le contexte transmis ;
- les outils disponibles ;
- les données récupérées ;
- les mises à jour du fournisseur.

### Règles

- ne pas annoncer une reproductibilité stricte lorsqu’elle n’existe pas ;
- conserver la consigne, le contexte, le modèle et la date pour les usages sensibles ;
- fixer les paramètres lorsque l’outil le permet ;
- exiger une validation humaine ;
- tester le résultat plutôt que faire confiance à la formulation ;
- utiliser des règles déterministes pour les décisions critiques ;
- isoler l’IA des écritures ou actions irréversibles non validées ;
- prévoir une solution sans IA pour les fonctions essentielles.

L’IA peut proposer, résumer, classer ou assister. La règle de décision finale doit rester explicite.

---

## 15. Aléa volontaire

Un projet peut avoir besoin de hasard : tirage, échantillonnage, simulation, jeu, répartition ou anonymisation.

Dans ce cas, l’aléa doit être maîtrisé.

### À préciser

- pourquoi l’aléa est nécessaire ;
- quelle méthode est utilisée ;
- si une graine est conservée ;
- si le tirage doit pouvoir être reproduit ;
- qui peut relancer le tirage ;
- comment éviter les manipulations ;
- quelles preuves sont conservées ;
- quelles obligations juridiques s’appliquent.

### Principe

> L’aléa volontaire est une règle du processus. L’aléa caché est une perte de maîtrise.

---

## 16. Processus humains

Une procédure réalisée par des personnes ne sera pas toujours identique, mais elle peut être cohérente et auditable.

Pour augmenter sa reproductibilité :

- définir les étapes ;
- fournir les critères ;
- donner des exemples et contre-exemples ;
- former les personnes ;
- utiliser une fiche ou check-list ;
- prévoir un second regard pour les cas sensibles ;
- enregistrer les dérogations ;
- mesurer les écarts d’interprétation ;
- réviser la procédure lorsque les écarts sont récurrents.

La standardisation ne doit pas supprimer le jugement humain lorsqu’il est nécessaire.

---

## 17. Décisions automatiques

Toute décision automatique doit préciser :

- les entrées ;
- les règles ;
- les seuils ;
- l’ordre des règles ;
- les cas d’égalité ;
- les exceptions ;
- la version ;
- la preuve produite ;
- la possibilité de recours ;
- l’autorité humaine compétente.

Pour une même situation, deux résultats différents doivent être explicables par une différence d’entrée, de règle ou de version.

---

## 18. Gestion des versions

Une sortie reproductible doit être liée aux règles qui l’ont produite.

Conserver selon les besoins :

- version du projet ;
- version du schéma ;
- version des règles métier ;
- version du modèle ;
- version des dépendances ;
- version de la configuration ;
- version de la source externe.

Une règle modifiée peut légitimement produire un résultat différent. Cette différence doit apparaître dans le changelog et, si elle est structurante, dans une décision d’architecture.

---

## 19. Variations autorisées

Certaines variations n’altèrent pas la valeur du résultat.

Exemples :

- pagination différente ;
- police de substitution ;
- métadonnée de génération ;
- ordre visuel sans signification ;
- compression différente ;
- reformulation équivalente ;
- identifiant d’exécution ;
- heure de journalisation.

Elles doivent être classées comme :

- sans effet ;
- acceptables sous conditions ;
- à surveiller ;
- interdites.

### Registre

| Variation | Effet | Autorisée ? | Condition |
|---|---|---|---|
|  |  | oui / non / sous conditions |  |

---

## 20. Écarts et incidents de reproductibilité

Un écart doit déclencher une analyse proportionnée.

### Questions

1. Les entrées étaient-elles réellement identiques ?
2. Les règles étaient-elles de même version ?
3. Le contexte était-il identique ?
4. Une source externe a-t-elle changé ?
5. Une date ou un aléa est-il intervenu ?
6. Une étape humaine a-t-elle été interprétée différemment ?
7. La sortie contient-elle une métadonnée variable ?
8. S’agit-il d’une variation autorisée ?
9. Le résultat métier est-il affecté ?
10. Faut-il corriger, documenter ou accepter l’écart ?

### Fiche d’écart

```markdown
## Écart de reproductibilité

- Identifiant :
- Date :
- Processus :
- Niveau attendu :
- Résultat A :
- Résultat B :
- Entrées comparées :
- Versions comparées :
- Contexte comparé :
- Cause identifiée :
- Impact :
- Variation autorisée : oui / non
- Correction :
- Décision :
- Responsable :
- Preuve de résolution :
```

---

## 21. Tests de reproductibilité

Selon le niveau attendu, utiliser :

- double exécution ;
- comparaison fonctionnelle ;
- comparaison de fichiers ;
- empreinte ;
- test de référence ;
- test sur plusieurs environnements ;
- test avec fuseaux horaires différents ;
- test avec locales différentes ;
- test de stabilité du tri ;
- test des valeurs limites ;
- test avec source externe simulée ;
- revue par plusieurs personnes ;
- test de restauration.

### Critères d’acceptation possibles

- même entrée et même version → résultat identique ;
- toute différence est documentée et autorisée ;
- aucune dépendance implicite à l’heure, la locale ou l’ordre ;
- les métadonnées variables sont isolées ;
- les règles d’arrondi et de tri sont testées ;
- les sources externes sont versionnées ou archivées ;
- les procédures humaines atteignent un niveau d’accord défini.

---

## 22. Preuves à conserver

Selon le risque :

- jeux d’entrées ;
- sorties attendues ;
- empreintes ;
- versions ;
- configuration ;
- rapports de tests ;
- journaux d’exécution ;
- instantanés de sources ;
- décisions et dérogations ;
- fiches d’écarts ;
- validations humaines.

La conservation doit respecter les règles de sécurité, de confidentialité et de protection des données.

---

## 23. Responsabilités

| Responsabilité | Personne ou rôle |
|---|---|
| Définir le niveau attendu |  |
| Valider les règles |  |
| Implémenter ou appliquer |  |
| Tester |  |
| Analyser les écarts |  |
| Accepter une variation |  |
| Maintenir les preuves |  |

Aucune variation sensible ne doit être acceptée par une personne qui n’en a pas l’autorité.

---

## 24. Dérogations

Une dérogation doit préciser :

- la règle non respectée ;
- la cause ;
- le risque ;
- la durée ;
- les mesures compensatoires ;
- l’autorité qui l’accepte ;
- la date de révision ;
- la sortie prévue.

Une dérogation permanente doit devenir une règle explicite ou être supprimée.

---

## 25. Liste de contrôle rapide

### Avant conception

- [ ] Le niveau de reproductibilité attendu est défini.
- [ ] Les entrées et sorties sont identifiées.
- [ ] Les variations autorisées sont connues.
- [ ] Les sources externes sont recensées.
- [ ] Le rôle du temps, de la locale et de l’aléa est défini.

### Avant livraison

- [ ] Les règles de tri, format, arrondi et nommage sont explicites.
- [ ] Les versions nécessaires sont conservées.
- [ ] Les métadonnées variables sont isolées.
- [ ] Les tests de reproductibilité sont réussis.
- [ ] Les écarts connus sont documentés.
- [ ] Les preuves nécessaires sont disponibles.

### Après modification

- [ ] Le niveau attendu reste respecté.
- [ ] Les sorties de référence ont été mises à jour volontairement.
- [ ] Le changelog indique les différences attendues.
- [ ] Les utilisateurs concernés sont informés des ruptures.

---

## 26. Articulation avec les autres documents

- `01_CONSTITUTION_0.md` fixe les principes et invariants fondamentaux.
- `04_ARCHITECTURE_0.md` décrit les composants et responsabilités.
- `05_MODELES_DE_DONNEES_0.md` définit les structures manipulées.
- `09_EXPORTS_0.md` précise les formats et paquets produits.
- `11_SYNCHRONISATION_0.md` traite des échanges et mises à jour.
- `15_TESTS_0.md` définit les preuves par les tests.
- `16_QUALITY_GATE_0.md` fixe les conditions de validation.
- `17_CONVENTIONS_DE_CODAGE_0.md` précise les règles de réalisation technique.
- `19_ARCHITECTURE_DECISIONS_0.md` conserve les choix structurants.
- `20_CHARTE_IA_0.md` encadre les usages d’intelligence artificielle.
- `27_CHANGELOG_SPEC_0.md` trace les changements de règles ou de comportement.
- `28_LOG_SPEC_0.md` trace les événements d’exécution.
- `29_TIMELINE_SPEC_0.md` conserve la chronologie utile du projet.

---

## Principe final

> Un projet maîtrisé ne promet pas que tout sera toujours identique. Il sait ce qui doit l’être, ce qui peut varier, pourquoi cela varie et comment le prouver.
