# 27_CHANGELOG_SPEC

> Statut : modèle universel à adapter · Source d’autorité : **règles de tenue de l’historique des changements du projet**

## Objectif

Définir comment consigner les changements réellement apportés au projet, à ses
livrables, à son organisation ou à son fonctionnement.

Le changelog permet de répondre simplement à quatre questions :

1. **Qu’est-ce qui a changé ?**
2. **Quand le changement est-il devenu applicable ?**
3. **Qui est concerné ?**
4. **Où trouver la décision, la preuve ou le détail associé ?**

Il doit rester lisible par une personne qui ne connaît pas tout l’historique du
projet.

---

## 1. Rôle du changelog

Le changelog est l’historique synthétique des changements significatifs.

Il peut concerner :

- un produit ;
- un service ;
- une méthode ;
- un logiciel ;
- un site internet ;
- une documentation ;
- un événement ;
- une organisation ;
- une activité commerciale ;
- un dispositif matériel ;
- une politique interne ;
- un projet culturel, associatif ou institutionnel.

Le changelog ne raconte pas tout ce qui a été fait. Il met en évidence ce qui
modifie réellement l’état, l’usage, le contenu, les responsabilités ou les
engagements du projet.

---

## 2. Ce que le changelog n’est pas

Le changelog ne remplace pas :

- le journal de travail quotidien ;
- la liste des tâches ;
- la roadmap ;
- le parking d’idées ;
- le registre des décisions ;
- les comptes rendus de réunion ;
- les journaux techniques détaillés ;
- l’historique Git ;
- les rapports d’incident ;
- les preuves de test ;
- les archives complètes.

Un commit, un courriel, une conversation ou une ligne de journal ne constitue
pas automatiquement une entrée de changelog.

---

## 3. Principe général

> **Un changement significatif, appliqué ou livré, doit pouvoir être retrouvé
> rapidement dans un historique compréhensible.**

Le changelog doit être :

- **factuel** : il décrit ce qui a réellement changé ;
- **synthétique** : il évite les détails inutiles ;
- **daté** : la date d’application ou de livraison est identifiable ;
- **traçable** : les références utiles sont indiquées ;
- **orienté vers les personnes concernées** : il explique l’effet observable ;
- **proportionné** : le niveau de détail dépend de l’impact ;
- **maintenu** : il ne doit pas être reconstitué uniquement à la fin du projet.

---

## 4. Périmètre à définir

Chaque projet précise ce que couvre son changelog.

```markdown
## Périmètre du changelog

- Projet ou produit concerné :
- Livrables concernés :
- Public principal :
- Responsable de la tenue :
- Emplacement du fichier :
- Fréquence de mise à jour :
- Méthode de versionnement :
- Niveau de détail attendu :
- Historique antérieur disponible ailleurs :
```

Un grand projet peut posséder plusieurs changelogs, par exemple :

- un changelog général ;
- un changelog par module ;
- un changelog public ;
- un changelog interne ;
- un changelog documentaire ;
- un changelog réglementaire ;
- un changelog de données ou de schéma.

La multiplication des changelogs doit toutefois rester justifiée et documentée.

---

## 5. Changements à consigner

Une entrée est généralement nécessaire lorsqu’un changement :

- modifie le résultat livré ;
- modifie un comportement observable ;
- ajoute ou retire une fonctionnalité, un service ou un document important ;
- modifie une règle, une procédure ou une responsabilité ;
- modifie une donnée, une structure de données ou une politique de conservation ;
- modifie une interface, un format ou un point de contact ;
- corrige une erreur significative ;
- corrige une faille ou réduit un risque ;
- modifie une obligation juridique, éthique ou contractuelle ;
- affecte la compatibilité ;
- nécessite une action de la part des utilisateurs ;
- modifie les conditions d’accès, d’usage ou de publication ;
- rend un élément obsolète ;
- retire définitivement un élément ;
- introduit une rupture ou une migration ;
- modifie une dépendance importante ;
- change l’état d’une version, d’un jalon ou d’un livrable.

---

## 6. Changements qui peuvent rester hors changelog

Peuvent généralement rester dans le journal de travail ou l’historique Git :

- correction d’une faute sans effet sur le sens ;
- mise en forme purement interne ;
- renommage temporaire avant publication ;
- expérimentation non retenue ;
- modification locale non livrée ;
- sauvegarde intermédiaire ;
- détail d’implémentation sans conséquence observable ;
- tâche administrative mineure sans effet sur le projet.

Un ensemble de petites modifications peut toutefois devenir significatif par
accumulation. Dans ce cas, une entrée synthétique est utile.

---

## 7. Catégories recommandées

Les catégories suivantes peuvent être utilisées :

| Catégorie | Usage |
|---|---|
| **Ajouté** | nouvel élément, nouvelle capacité ou nouveau contenu |
| **Modifié** | changement d’un élément existant |
| **Corrigé** | correction d’une erreur ou d’un dysfonctionnement |
| **Sécurité** | correction ou amélioration liée à la sécurité |
| **Données** | changement de structure, qualité, origine ou traitement des données |
| **Documentation** | changement documentaire significatif |
| **Organisation** | rôles, processus, gouvernance ou responsabilités |
| **Juridique** | licence, contrat, conformité, mentions ou droits |
| **Accessibilité** | amélioration ou correction d’accessibilité |
| **Performance** | amélioration mesurable de capacité, délai ou consommation |
| **Déprécié** | élément encore disponible mais destiné à disparaître |
| **Supprimé** | élément retiré |
| **Migration** | action nécessaire pour passer d’un état à un autre |
| **Rupture** | changement incompatible ou nécessitant une adaptation |
| **Interne** | changement important pour l’équipe mais non visible publiquement |

Le projet peut adapter cette liste. Les catégories retenues doivent rester
stables ou leur évolution doit être explicitée.

---

## 8. Format minimal d’une entrée

Chaque entrée significative devrait contenir au minimum :

- une date ou une version ;
- une catégorie ;
- une description factuelle ;
- l’effet ou le public concerné ;
- une référence lorsque nécessaire.

Exemple :

```markdown
## [2026-08-05]

### Modifié

- La procédure de validation finale exige désormais une preuve de test et une
  personne responsable identifiée. Cette règle s’applique à tous les livrables.
  Référence : `16_QUALITY_GATE_0.md`.
```

---

## 9. Format recommandé du fichier

```markdown
# CHANGELOG

> Historique synthétique des changements significatifs du projet.

## [À venir]

### Ajouté
- ...

### Modifié
- ...

### Corrigé
- ...

## [Version ou jalon] - AAAA-MM-JJ

### Ajouté
- ...

### Modifié
- ...
```

La section **À venir**, **Non publié** ou **En préparation** contient uniquement
les changements déjà réalisés mais pas encore officiellement livrés ou rendus
applicables.

Les intentions futures appartiennent à la roadmap ou au parking, pas au
changelog.

---

## 10. Ordre des entrées

Par défaut :

- la période ou version la plus récente apparaît en premier ;
- les changements sont regroupés par catégorie ;
- les éléments les plus importants apparaissent avant les détails ;
- les ruptures, migrations et problèmes de sécurité sont visibles immédiatement.

Un autre ordre peut être choisi lorsque le projet l’exige, mais il doit rester
constant et compréhensible.

---

## 11. Dates

Utiliser de préférence le format international :

```text
AAAA-MM-JJ
```

Exemple : `2026-08-05`.

La date indiquée doit être définie clairement. Elle peut représenter :

- la date de livraison ;
- la date de publication ;
- la date d’entrée en vigueur ;
- la date de déploiement ;
- la date de validation ;
- la date de mise à disposition.

Lorsqu’elles diffèrent et que cela est important, plusieurs dates doivent être
précisées.

---

## 12. Versionnement

Le versionnement dépend de la nature du projet. Fondation n’impose pas une
méthode unique.

### 12.1 Versionnement sémantique

Adapté notamment aux logiciels, API et composants compatibles avec le principe :

```text
MAJEUR.MINEUR.CORRECTIF
```

- **MAJEUR** : rupture incompatible ;
- **MINEUR** : ajout compatible ;
- **CORRECTIF** : correction compatible.

### 12.2 Versionnement par date

Exemples :

```text
2026-08-05
2026.08
2026-Q3
```

Adapté à des politiques, catalogues, publications, bases documentaires ou
livraisons périodiques.

### 12.3 Versionnement par phase ou jalon

Exemples :

```text
Cadrage validé
Pilote 1
Ouverture publique
Campagne 2027
Édition 3
```

### 12.4 Versionnement documentaire

Exemples :

```text
V0 — prérempli, non validé
V1 — soumis à validation
V2 — validé
V3 — révisé
```

La signification des statuts ou numéros doit être définie dans le projet.

### 12.5 Absence de version numérotée

Un petit projet peut fonctionner uniquement avec des dates et des jalons. Cette
solution est acceptable si chaque état publié reste identifiable.

---

## 13. Niveau de détail

Une bonne entrée décrit l’effet observable, pas seulement l’action interne.

À éviter :

```markdown
- Modification de plusieurs fichiers.
- Mise à jour du système.
- Corrections diverses.
```

Préférer :

```markdown
- Le formulaire refuse désormais les adresses électroniques incomplètes et
  explique comment les corriger.
- La liste des responsables est désormais centralisée dans le registre de
  gouvernance.
- Les anciennes données sont conservées 30 jours avant suppression définitive.
```

---

## 14. Public du changelog

Le niveau d’information dépend du public.

### Changelog public

Il met l’accent sur :

- les changements visibles ;
- les actions attendues des utilisateurs ;
- les ruptures et migrations ;
- les corrections importantes ;
- les engagements modifiés ;
- les problèmes connus pertinents.

Il ne doit pas exposer :

- des secrets ;
- des vulnérabilités non corrigées exploitables ;
- des données personnelles ;
- des informations confidentielles ;
- des détails internes sans utilité pour le public.

### Changelog interne

Il peut inclure :

- les changements d’organisation ;
- les modifications de procédures ;
- les dépendances et fournisseurs ;
- les migrations internes ;
- les décisions associées ;
- les références aux incidents ou preuves.

Même interne, il respecte les règles de confidentialité et de minimisation.

---

## 15. Références et traçabilité

Une entrée peut renvoyer vers :

- une ADR ;
- une demande ou un ticket ;
- un rapport de test ;
- un livrable ;
- une version archivée ;
- un rapport d’incident ;
- une décision de gouvernance ;
- un document juridique ;
- une procédure de migration ;
- un commit ou une pull request ;
- une publication officielle.

La référence doit aider à comprendre ou vérifier le changement. Elle ne doit pas
remplacer une description claire.

---

## 16. Changements de documentation

Un changement documentaire mérite une entrée lorsqu’il :

- modifie une règle ;
- clarifie une ambiguïté importante ;
- change la source d’autorité ;
- ajoute ou retire un document obligatoire ;
- modifie la structure documentaire ;
- change la licence ou les conditions d’utilisation ;
- corrige une information ayant influencé des décisions ;
- modifie une procédure applicable.

Une simple correction typographique n’a généralement pas besoin d’entrée.

---

## 17. Changements de données

Le changelog doit signaler les modifications importantes concernant :

- les champs ou formats ;
- les sources ;
- les règles de validation ;
- les durées de conservation ;
- les droits d’accès ;
- les migrations ;
- les suppressions ;
- l’anonymisation ;
- la qualité ou la complétude ;
- les transferts vers un tiers.

Lorsque des personnes sont concernées, le changement doit aussi être évalué au
regard de leurs droits.

---

## 18. Changements de sécurité

Une entrée de sécurité doit indiquer, selon ce qui peut être publié sans créer de
risque supplémentaire :

- la nature générale du problème ;
- l’élément affecté ;
- la correction appliquée ;
- la version ou date de correction ;
- l’action attendue des utilisateurs ;
- les références internes utiles.

Une vulnérabilité active ou non corrigée ne doit pas être détaillée publiquement
sans décision de sécurité appropriée.

---

## 19. Ruptures et migrations

Toute rupture doit être clairement visible.

Une entrée de rupture précise :

- ce qui n’est plus compatible ;
- qui est concerné ;
- pourquoi le changement a été décidé ;
- la date d’effet ;
- la procédure de migration ;
- la durée éventuelle de coexistence ;
- le retour arrière possible ;
- le point de contact.

Exemple :

```markdown
### Rupture

- Le format CSV historique n’est plus accepté à partir du 2026-10-01. Les
  fichiers doivent utiliser les nouveaux en-têtes décrits dans
  `MIGRATION_FORMAT_CSV.md`. L’ancien import reste disponible jusqu’au
  2026-09-30.
```

---

## 20. Dépréciation et suppression

Une dépréciation doit être annoncée avant la suppression lorsque cela est
raisonnablement possible.

L’entrée précise :

- l’élément concerné ;
- la raison ;
- l’alternative ;
- la date prévue de suppression ;
- les conséquences ;
- l’assistance disponible.

La suppression effective fait ensuite l’objet d’une nouvelle entrée.

---

## 21. Corrections rétroactives

Le changelog ne doit pas être réécrit silencieusement pour donner l’impression
qu’une erreur n’a jamais existé.

Lorsqu’une ancienne entrée est incorrecte :

- corriger clairement l’information ;
- dater la correction ;
- conserver, si utile, une trace de l’ancienne formulation ;
- expliquer l’effet réel de l’erreur ;
- référencer le rapport ou la décision associés.

Les corrections purement typographiques peuvent être faites sans mention si
elles ne changent pas le sens.

---

## 22. Changements annulés ou retirés

Un changement livré puis annulé reste dans l’historique.

L’entrée d’annulation précise :

- le changement concerné ;
- la date de retrait ;
- le motif ;
- les effets résiduels ;
- les actions nécessaires ;
- le retour à l’état antérieur ou le nouvel état retenu.

---

## 23. Responsabilités

Le projet définit au minimum :

- qui propose les entrées ;
- qui vérifie leur exactitude ;
- qui autorise leur publication ;
- qui peut corriger une ancienne entrée ;
- qui archive les versions ;
- qui contrôle la cohérence avec les décisions et les livrables.

Exemple :

```markdown
| Responsabilité | Personne ou rôle |
|---|---|
| Rédaction | |
| Vérification | |
| Validation | |
| Publication | |
| Archivage | |
```

---

## 24. Fréquence de mise à jour

Le changelog peut être mis à jour :

- à chaque changement significatif ;
- avant chaque livraison ;
- à chaque jalon ;
- à intervalles réguliers ;
- lors de l’entrée en vigueur d’une décision.

Éviter de repousser toute la rédaction à la fin : les dates, raisons et effets
sont alors souvent mal reconstruits.

---

## 25. Processus recommandé

1. Le changement est réalisé ou validé.
2. Son caractère significatif est évalué.
3. Une entrée est rédigée dans la section à venir.
4. Les références et impacts sont vérifiés.
5. L’entrée est relue par la personne responsable.
6. Lors de la livraison ou de l’entrée en vigueur, elle est déplacée sous la
   version, la date ou le jalon correspondant.
7. La version du changelog est archivée avec le livrable si nécessaire.

---

## 26. Modèle d’entrée complète

```markdown
### [Catégorie] — Titre court du changement

- **Date d’application :**
- **Élément concerné :**
- **Description :**
- **Effet observable :**
- **Personnes concernées :**
- **Action requise :** aucune / préciser
- **Compatibilité :** conservée / partielle / rupture
- **Migration :** aucune / référence
- **Décision associée :**
- **Preuve ou test :**
- **Responsable :**
- **Référence :**
```

---

## 27. Modèle de changelog minimal

```markdown
# CHANGELOG

## [À venir]

### Ajouté
- ...

### Modifié
- ...

### Corrigé
- ...

## [AAAA-MM-JJ]

### Ajouté
- ...

### Modifié
- ...
```

---

## 28. Modèle pour un projet non technique

```markdown
# Historique des évolutions

## 2026-09 — Ouverture au public

### Ajouté
- Mise en place d’un accueil téléphonique le mercredi après-midi.

### Modifié
- Les demandes urgentes sont désormais orientées vers la personne de garde.

### Organisation
- Le rôle de validation finale est transféré à la coordination du projet.
```

---

## 29. Modèle pour une documentation

```markdown
# Historique documentaire

## Version 2 — 2026-08-05

### Modifié
- La définition du périmètre inclut désormais les projets sans composant
  logiciel.

### Ajouté
- Un modèle de validation des changements sensibles a été ajouté.

### Supprimé
- Les références propres à l’ancien projet d’origine ont été retirées.
```

---

## 30. Modèle pour une version logicielle

```markdown
# Changelog

## [1.4.0] - 2026-08-05

### Ajouté
- Export au format JSON.

### Corrigé
- Les noms contenant des accents sont désormais conservés correctement.

### Sécurité
- Les fichiers dépassant la taille autorisée sont refusés avant traitement.
```

---

## 31. Qualité d’une entrée

Une bonne entrée est :

- compréhensible sans lire le commit ;
- précise sans être excessivement longue ;
- centrée sur l’effet réel ;
- cohérente avec la version livrée ;
- reliée à la bonne décision ;
- exempte de données confidentielles inutiles ;
- classée dans la bonne catégorie ;
- datée correctement ;
- formulée au passé ou comme état désormais applicable.

---

## 32. Anti-patterns

À éviter :

- « mises à jour diverses » ;
- copier automatiquement tous les commits ;
- annoncer une idée non réalisée comme un changement ;
- masquer une rupture dans une rubrique mineure ;
- supprimer l’historique ancien sans règle ;
- antidater une entrée ;
- mélanger changements publics et secrets internes ;
- utiliser uniquement des références incompréhensibles ;
- annoncer une correction sans vérifier qu’elle est réellement livrée ;
- confondre date de décision et date d’application ;
- réécrire silencieusement une version publiée ;
- imposer SemVer à un projet qui n’en a pas besoin ;
- créer un changelog par fichier sans raison ;
- utiliser le changelog comme liste de souhaits.

Voir aussi `21_ANTI_PATTERNS.md`.

---

## 33. Liens avec les autres documents Fondation

| Document | Rôle par rapport au changelog |
|---|---|
| `19_ARCHITECTURE_DECISIONS_0.md` | explique pourquoi une décision structurante a été prise |
| `24_ROADMAP_0.md` | décrit ce qui est prévu ou envisagé |
| `25_PARKING_0.md` | conserve ce qui est différé ou non décidé |
| `23_CHECKLISTS_0.md` | contrôle que le changelog est mis à jour avant livraison |
| `16_QUALITY_GATE_0.md` | vérifie la traçabilité avant validation |
| `15_TESTS_0.md` | apporte les preuves de vérification |
| `06_REGISTRE_0.md` | indique où sont conservés les historiques et preuves |
| `26_GLOSSAIRE.md` | stabilise le sens des catégories et statuts |
| `11_SYNCHRONISATION_0.md` | décrit les changements résultant d’une synchronisation, si applicable |

Le changelog synthétise **ce qui a changé**. L’ADR explique **pourquoi une décision
structurante a été prise**. La roadmap décrit **ce qui est prévu**.

---

## 34. Critères d’acceptation

Le changelog est conforme lorsque :

- [ ] son périmètre est défini ;
- [ ] son public est identifié ;
- [ ] la méthode de versionnement est explicitée ;
- [ ] les changements significatifs sont présents ;
- [ ] les dates correspondent à une règle connue ;
- [ ] les entrées décrivent les effets observables ;
- [ ] les ruptures et migrations sont clairement visibles ;
- [ ] les éléments non publiés ne sont pas présentés comme livrés ;
- [ ] les références importantes sont accessibles ;
- [ ] aucune donnée sensible inutile n’est exposée ;
- [ ] une personne responsable de la tenue est identifiée ;
- [ ] l’historique publié n’a pas été réécrit silencieusement ;
- [ ] le contenu correspond réellement au livrable ou à l’état applicable.

---

## 35. Checklist avant une livraison

- [ ] Tous les changements significatifs ont-ils été identifiés ?
- [ ] Les entrées « à venir » correspondent-elles à ce qui est réellement livré ?
- [ ] La version ou le jalon est-il correctement nommé ?
- [ ] La date est-elle correcte ?
- [ ] Les ruptures sont-elles visibles ?
- [ ] Les migrations sont-elles documentées ?
- [ ] Les corrections annoncées ont-elles été testées ?
- [ ] Les décisions associées sont-elles référencées ?
- [ ] Les données sensibles ont-elles été retirées ?
- [ ] Le texte est-il compréhensible par le public visé ?
- [ ] Le changelog a-t-il été validé avec le livrable ?

---

## 36. Checklist de revue périodique

- [ ] Le changelog est-il encore maintenu ?
- [ ] Le responsable est-il toujours correct ?
- [ ] Les catégories sont-elles utilisées de manière cohérente ?
- [ ] Des changements significatifs manquent-ils ?
- [ ] Des intentions sont-elles restées par erreur dans « À venir » ?
- [ ] Les liens et références fonctionnent-ils encore ?
- [ ] Les anciennes versions doivent-elles être archivées séparément ?
- [ ] Le niveau de détail correspond-il encore aux besoins ?
- [ ] Le changelog public expose-t-il trop ou trop peu d’informations ?

---

## 37. Règles minimales obligatoires

Même dans un petit projet :

1. les changements importants sont datés ;
2. le texte décrit ce qui a réellement changé ;
3. les intentions futures ne sont pas mélangées aux changements appliqués ;
4. les ruptures sont signalées clairement ;
5. l’historique publié n’est pas effacé sans justification ;
6. les informations confidentielles restent protégées ;
7. le changelog correspond au livrable réel.

---

## Conclusion

Un changelog utile n’est ni une archive exhaustive ni une vitrine marketing.
C’est une mémoire synthétique et honnête des évolutions du projet.

Il permet aux personnes concernées de comprendre ce qui a changé, d’évaluer les
conséquences, d’agir lorsque nécessaire et de retrouver les décisions ou preuves
associées.

<!-- Modèle universel Fondation — à adapter au contexte réel du projet. -->
