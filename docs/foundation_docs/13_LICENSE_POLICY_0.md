# 13_POLITIQUE_DES_LICENCES

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** politique générale des licences du projet

## Objectif

Définir les règles applicables :

* à la licence principale du projet ;
* aux différents types de contenus ;
* aux dépendances ;
* aux ressources externes ;
* aux contributions ;
* aux extensions ;
* aux distributions ;
* aux éventuelles utilisations commerciales.

Ce document doit permettre de vérifier que chaque élément intégré, distribué ou publié peut être utilisé légalement et conformément aux objectifs du projet.

La liste détaillée des dépendances et de leurs licences est tenue dans `14_DEPENDANCES_0.md` ou dans le registre équivalent.

## Périmètre

Cette politique s’applique notamment :

* au code source ;
* à la documentation ;
* aux modèles ;
* aux exemples ;
* aux images ;
* aux polices ;
* aux données ;
* aux dépendances logicielles ;
* aux extensions ;
* aux bibliothèques ;
* aux outils de construction ;
* aux fichiers générés ;
* aux contributions externes ;
* aux contenus provenant de tiers.

Elle ne remplace pas un avis juridique lorsque :

* la licence est ambiguë ;
* plusieurs licences interagissent ;
* la distribution est commerciale ;
* un contenu protégé est réutilisé ;
* une marque est concernée ;
* des obligations importantes ne sont pas comprises.

## Principe général

Aucun contenu ne doit être intégré au projet sans que son droit d’utilisation soit identifiable.

Pour chaque élément externe important, le projet doit pouvoir connaître :

* son auteur ou son origine ;
* sa licence ;
* ses conditions d’utilisation ;
* ses obligations ;
* ses restrictions ;
* sa compatibilité avec la licence du projet ;
* les mentions à conserver ;
* les conditions de modification ;
* les conditions de redistribution.

Une absence de licence ne signifie pas que le contenu est librement utilisable.

## Licence principale de Fondation

Sauf mention contraire explicite, le modèle Fondation est distribué sous :

> **Apache License 2.0**

Le fichier `LICENSE` placé à la racine du dépôt constitue la référence principale.

Cette licence s’applique aux éléments du modèle Fondation qui ne portent pas une autre mention explicite.

### Conséquences générales

La licence Apache-2.0 permet notamment :

* l’utilisation ;
* la modification ;
* la redistribution ;
* l’utilisation commerciale ;
* l’intégration dans d’autres projets.

Elle impose notamment de respecter les mentions applicables, la licence et les éventuelles obligations relatives au fichier `NOTICE`.

Le projet qui utilise Fondation doit décider explicitement s’il conserve cette licence ou adopte une autre licence compatible avec son contenu et ses objectifs.

## Licence du projet dérivé

Fondation fournit un modèle de départ.

Le projet créé à partir de Fondation doit préciser sa propre licence.

### À renseigner

* **Licence du projet :** [licence]
* **Version :** [version]
* **Fichier d’autorité :** `LICENSE`
* **Titulaire des droits :** [personne ou organisation]
* **Année de première publication :** [année]
* **Utilisation commerciale :** [autorisée / limitée / interdite]
* **Redistribution :** [conditions]
* **Modifications :** [conditions]

L’utilisation de Fondation ne doit pas laisser entendre que tous les projets dérivés sont automatiquement soumis à la même licence.

## Séparation des catégories de contenus

Un projet peut utiliser des licences différentes selon la nature des contenus.

| Catégorie              | Licence retenue                        | Fichier d’autorité |
| ---------------------- | -------------------------------------- | ------------------ |
| Code source            | [licence]                              | `LICENSE`          |
| Documentation          | [licence]                              | [fichier]          |
| Exemples               | [licence]                              | [fichier]          |
| Données                | [licence]                              | [fichier]          |
| Images et médias       | [licence]                              | [fichier]          |
| Extensions officielles | [licence]                              | [fichier]          |
| Marques et logos       | droits réservés / licence particulière | [fichier]          |

Lorsqu’un élément utilise une licence différente, cette exception doit être clairement visible.

## Code source

La licence du code doit être choisie selon les objectifs du projet.

### Licences permissives

Exemples :

* MIT ;
* BSD-2-Clause ;
* BSD-3-Clause ;
* ISC ;
* Apache-2.0.

Elles permettent généralement une réutilisation large, y compris dans des projets propriétaires, sous réserve du respect de leurs obligations.

### Licences à réciprocité limitée

Exemple :

* MPL-2.0.

Elles imposent certaines obligations sur les fichiers modifiés ou redistribués, sans nécessairement imposer la même licence à tout le projet.

### Licences copyleft

Exemples :

* GPL ;
* LGPL ;
* AGPL.

Elles peuvent imposer des obligations importantes lors de la distribution, de l’intégration ou de la mise à disposition d’un service.

Elles ne doivent pas être refusées ou acceptées automatiquement sans analyser :

* le mode d’utilisation ;
* le type de liaison ;
* la distribution ;
* les modifications ;
* les obligations de publication ;
* la compatibilité avec la licence du projet.

## Documentation

La documentation peut suivre :

* la même licence que le code ;
* une licence Creative Commons ;
* une licence spécifique ;
* un régime de droits réservés.

### Licences possibles

* CC0 ;
* CC BY 4.0 ;
* CC BY-SA 4.0 ;
* Apache-2.0 ;
* autre licence explicitement choisie.

Une licence Creative Commons ne doit généralement pas être utilisée pour du code logiciel.

La licence retenue doit préciser :

* les droits de reproduction ;
* les droits de modification ;
* les obligations d’attribution ;
* les obligations de partage à l’identique ;
* l’usage commercial ;
* les éventuelles restrictions.

## Images, logos et médias

Les médias doivent être traités séparément lorsque nécessaire.

Cela concerne :

* logos ;
* photographies ;
* illustrations ;
* vidéos ;
* sons ;
* icônes ;
* captures ;
* polices ;
* éléments graphiques.

### Règles

* Conserver la preuve de l’origine.
* Vérifier la licence réelle.
* Conserver l’attribution exigée.
* Vérifier le droit à la modification.
* Vérifier le droit à l’usage commercial.
* Vérifier les droits liés aux personnes représentées.
* Ne pas supposer qu’une image trouvée en ligne est libre.
* Ne pas confondre licence du fichier et droit d’utiliser une marque.

## Marques et noms

Une licence de code n’accorde pas automatiquement le droit d’utiliser :

* un nom commercial ;
* une marque ;
* un logo ;
* une identité visuelle ;
* un nom de domaine ;
* un label.

Le projet doit distinguer :

```text
Licence du contenu ≠ droit d’utiliser la marque
```

Les règles applicables aux marques doivent être précisées séparément lorsque nécessaire.

## Données

Les données peuvent être soumises :

* au droit d’auteur ;
* au droit des bases de données ;
* à une licence ouverte ;
* à des obligations contractuelles ;
* à des règles de confidentialité ;
* à la protection des données personnelles.

### Questions à vérifier

* Qui a créé les données ?
* Qui les possède ?
* Leur réutilisation est-elle autorisée ?
* Leur redistribution est-elle autorisée ?
* Une attribution est-elle exigée ?
* Peuvent-elles être modifiées ?
* Contiennent-elles des données personnelles ?
* Peuvent-elles être publiées ?

Une donnée accessible publiquement n’est pas nécessairement librement réutilisable.

## Dépendances logicielles

Toute dépendance doit être examinée avant son intégration.

### Informations minimales

| Élément                 | Description                        |
| ----------------------- | ---------------------------------- |
| Nom                     | nom officiel                       |
| Version                 | version utilisée                   |
| Source                  | dépôt ou distributeur              |
| Licence                 | licence déclarée                   |
| Usage                   | rôle dans le projet                |
| Distribution            | oui / non                          |
| Modification            | oui / non                          |
| Dépendances transitives | vérifiées / à vérifier             |
| Obligations             | attribution, source, notice, autre |
| Décision                | acceptée / refusée / à valider     |

La fiche détaillée est conservée dans `14_DEPENDANCES_0.md`.

## Dépendances transitives

La licence d’un paquet principal ne suffit pas toujours.

Il faut également examiner les dépendances qu’il introduit.

### Exemple

```text
Bibliothèque principale : MIT
Dépendance transitive : GPL
```

La compatibilité du projet ne peut pas être évaluée uniquement à partir de la licence de la bibliothèque principale.

Le niveau d’analyse requis dépend :

* du mode d’intégration ;
* de la distribution ;
* de la plateforme ;
* du type de liaison ;
* de la licence concernée ;
* du contexte commercial ou public.

## Grille indicative de décision

La grille suivante constitue une orientation générale, pas une conclusion juridique automatique.

| Licence                     | Position générale                   | Contrôle nécessaire                       |
| --------------------------- | ----------------------------------- | ----------------------------------------- |
| Domaine public / CC0 / 0BSD | généralement compatible             | vérifier l’origine et la portée           |
| MIT / ISC                   | généralement compatible             | conserver les mentions                    |
| BSD-2 / BSD-3               | généralement compatible             | conserver les mentions                    |
| Apache-2.0                  | généralement compatible             | licence, attribution, `NOTICE` éventuel   |
| PSF                         | généralement compatible             | vérifier les conditions de redistribution |
| MPL-2.0                     | à examiner                          | obligations au niveau des fichiers        |
| LGPL                        | à examiner                          | mode de liaison et modifications          |
| GPL                         | à examiner avec attention           | distribution et compatibilité             |
| AGPL                        | à examiner avec attention renforcée | usage en réseau et mise à disposition     |
| Licence propriétaire        | selon autorisation                  | contrat et redistribution                 |
| Licence inconnue            | refus provisoire                    | autorisation ou clarification obligatoire |
| Absence de licence          | refus provisoire                    | tous droits réservés par défaut           |

## Licences inconnues ou absentes

Un contenu sans licence identifiable ne doit pas être intégré dans une publication ou une distribution.

Les solutions possibles sont :

* demander l’autorisation ;
* obtenir une licence écrite ;
* retrouver la source officielle ;
* choisir une alternative ;
* recréer le contenu ;
* exclure l’élément.

La mention :

```text
Trouvé sur Internet
```

ne constitue pas une autorisation.

## Compatibilité

Deux licences peuvent être incompatibles même si chacune autorise séparément la réutilisation.

La vérification doit prendre en compte :

* la licence du projet ;
* la licence de la dépendance ;
* le mode d’intégration ;
* les modifications ;
* la redistribution ;
* l’utilisation en service ;
* la création d’une œuvre dérivée ;
* les obligations de publication du code ;
* les clauses de brevet ;
* les restrictions supplémentaires.

Une incompatibilité importante doit bloquer l’intégration jusqu’à décision.

## Obligations d’attribution

Lorsqu’une licence exige une attribution, celle-ci doit être conservée dans un emplacement approprié.

Emplacements possibles :

* `LICENSES.md` ;
* `THIRD_PARTY_NOTICES.md` ;
* `NOTICE` ;
* documentation utilisateur ;
* écran de crédits ;
* paquet distribué ;
* fichier accompagnant un média.

L’attribution doit rester lisible et liée au bon élément.

## Fichier `NOTICE`

Lorsqu’un élément sous Apache-2.0 contient un fichier `NOTICE`, le projet doit vérifier les mentions qui doivent être conservées.

Le projet ne doit pas ajouter automatiquement toutes les informations d’un dépôt tiers sans comprendre leur statut.

## Registre des licences tierces

Le projet peut conserver un fichier :

```text
THIRD_PARTY_NOTICES.md
```

ou :

```text
LICENSES.md
```

### Contenu recommandé

| Élément   | Version   | Licence   | Auteur   | Source   | Mention requise |
| --------- | --------- | --------- | -------- | -------- | --------------- |
| [Élément] | [Version] | [Licence] | [Auteur] | [Source] | [Mention]       |

Ce registre doit être mis à jour lorsqu’une dépendance est ajoutée, supprimée ou remplacée.

## Contributions

Les conditions de contribution doivent préciser sous quelle licence les contributions sont acceptées.

### Formulation possible

> En soumettant une contribution, le contributeur confirme qu’il possède les droits nécessaires et accepte que sa contribution soit distribuée sous la licence du projet.

Selon le projet, il peut être utile d’utiliser :

* un Developer Certificate of Origin ;
* un accord de contribution ;
* une déclaration dans `CONTRIBUTING.md` ;
* une procédure spécifique pour les entreprises.

## Code copié ou adapté

Tout code copié ou adapté doit être identifié.

Il faut conserver :

* la source ;
* l’auteur ;
* la licence ;
* la version ;
* les modifications ;
* les mentions obligatoires.

Une réécriture partielle ne supprime pas automatiquement les obligations de la licence d’origine.

## Contenus générés par une intelligence artificielle

Le projet doit traiter avec prudence les contenus générés ou transformés par une IA.

Il faut notamment vérifier :

* les conditions du service utilisé ;
* les droits annoncés sur les sorties ;
* la présence possible de contenu reproduit ;
* l’origine des données introduites dans la demande ;
* la possibilité de publier le résultat ;
* la nécessité d’une vérification humaine.

Une sortie d’IA ne doit pas être considérée automatiquement comme libre de tout droit ou de toute obligation.

## Extensions et plugins

Les extensions peuvent utiliser une licence différente du cœur du projet.

Elles doivent toutefois déclarer :

* leur licence ;
* leurs dépendances ;
* leur auteur ;
* leurs obligations ;
* leur compatibilité ;
* leurs restrictions ;
* leur statut officiel ou tiers.

Une extension propriétaire peut être autorisée si elle ne contrevient pas aux principes du projet et si son caractère propriétaire est clairement annoncé.

## Services externes

Un service externe n’est pas une dépendance logicielle classique, mais ses conditions d’utilisation peuvent affecter :

* les droits sur les données ;
* les contenus produits ;
* les exports ;
* les utilisateurs ;
* la possibilité de quitter le service ;
* la confidentialité ;
* la redistribution.

Les conditions contractuelles importantes doivent être identifiées.

## Distribution

Avant toute publication ou distribution, vérifier :

* la présence du fichier `LICENSE` ;
* les attributions ;
* le fichier `NOTICE` éventuel ;
* les licences tierces ;
* les sources devant être fournies ;
* les modifications à signaler ;
* les médias ;
* les polices ;
* les données ;
* les extensions ;
* les fichiers générés ;
* les obligations spécifiques à la plateforme de distribution.

## Distribution binaire

Lorsqu’un logiciel est distribué sous forme compilée ou empaquetée, les obligations ne disparaissent pas.

Il peut être nécessaire de fournir :

* la licence ;
* les mentions ;
* les sources correspondantes ;
* les instructions pour obtenir les sources ;
* les licences des bibliothèques ;
* les notices ;
* les modifications.

## Utilisation en ligne

Certaines licences imposent des obligations spécifiques lorsqu’un logiciel modifié est proposé comme service en ligne.

Ce point doit être vérifié notamment pour les licences comportant des obligations liées à l’usage réseau.

## Modification de licence

Changer la licence d’un projet existant peut nécessiter l’accord de tous les titulaires de droits concernés.

Avant tout changement, identifier :

* les auteurs ;
* les contributeurs ;
* les accords existants ;
* les contenus tiers ;
* les versions concernées ;
* les droits réellement détenus.

Une nouvelle licence ne peut pas être appliquée rétroactivement à un contenu sans disposer des droits nécessaires.

## Double licence

Un projet peut proposer plusieurs licences.

### Exemples

* licence libre + licence commerciale ;
* licence communautaire + licence entreprise ;
* licence distincte selon l’usage.

La double licence doit être clairement expliquée.

Elle nécessite que le responsable du projet détienne les droits suffisants pour proposer ces options.

## Modèle économique

La licence et le modèle économique doivent rester distingués.

Un projet libre peut financer son développement par :

* du support ;
* de l’installation ;
* de l’hébergement ;
* de la formation ;
* de la maintenance ;
* des développements spécifiques ;
* des extensions ;
* du conseil ;
* une offre gérée ;
* une double licence.

Le financement du projet ne doit pas reposer sur une présentation trompeuse des droits accordés.

## Liberté et réversibilité

Lorsque ces principes font partie de la constitution du projet, le modèle économique ne doit pas imposer :

* la rétention artificielle des données ;
* l’impossibilité d’exporter ;
* la dépendance cachée à un serveur privé ;
* la télémétrie obligatoire non justifiée ;
* une limitation contractuelle contraire à la licence annoncée ;
* une confusion entre logiciel libre et service gratuit.

La licence du code ne suffit toutefois pas à garantir à elle seule la portabilité des données ou l’autonomie de l’utilisateur.

## Exceptions

Une exception à la politique générale doit être :

* motivée ;
* documentée ;
* limitée ;
* validée par l’autorité du projet ;
* inscrite dans les décisions ;
* accompagnée de ses conséquences.

### Fiche d’exception

* **Élément concerné :** [élément]
* **Licence :** [licence]
* **Raison :** [justification]
* **Alternative étudiée :** [alternative]
* **Risques :** [risques]
* **Obligations :** [obligations]
* **Décision :** [acceptée / refusée]
* **Validateur :** [acteur]
* **Date :** [date]

## Procédure d’ajout d’une dépendance

Avant d’ajouter une dépendance :

1. vérifier son utilité réelle ;
2. identifier sa source officielle ;
3. relever sa version ;
4. vérifier sa licence ;
5. examiner les dépendances transitives pertinentes ;
6. vérifier la compatibilité ;
7. identifier les obligations ;
8. vérifier la maintenance et les risques ;
9. documenter la décision ;
10. mettre à jour les fichiers de licences.

Une dépendance ne doit pas être intégrée uniquement parce qu’elle est techniquement pratique.

## Procédure de suppression

Lorsqu’une dépendance est retirée :

* supprimer son code inutilisé ;
* mettre à jour le registre des dépendances ;
* mettre à jour les licences tierces ;
* vérifier les attributions ;
* vérifier les fichiers générés ;
* vérifier les binaires ou archives ;
* conserver une trace si le changement est significatif.

## Invariants

### L1 — Licence principale identifiable

Le projet possède une licence principale explicite ou indique clairement qu’il n’est pas encore publiable.

### L2 — Aucun élément sans origine connue

Tout élément externe important possède une source identifiable.

### L3 — Absence de licence = refus provisoire

Un contenu sans licence claire n’est pas intégré à une distribution.

### L4 — Compatibilité vérifiée

Toute dépendance distribuée avec le projet est évaluée selon sa licence et son mode d’intégration.

### L5 — Obligations conservées

Les mentions, notices et attributions exigées sont conservées.

### L6 — Dépendances transitives considérées

Les dépendances importantes introduites indirectement sont prises en compte.

### L7 — Exceptions documentées

Toute dérogation à la politique générale est explicitement validée.

### L8 — Catégories distinguées

Le code, la documentation, les données, les médias et les marques ne sont pas supposés relever automatiquement de la même licence.

### L9 — Contributions autorisées

Les contributions ne sont acceptées que si leur auteur possède les droits nécessaires.

### L10 — Distribution contrôlée

Toute publication vérifie la présence des licences et mentions nécessaires.

### L11 — Changement de licence maîtrisé

Une relicence n’est pas réalisée sans disposer des droits nécessaires.

### L12 — Registre à jour

Les dépendances et éléments tiers actifs sont reflétés dans le registre des licences.

## Exemple

Un projet sous Apache-2.0 souhaite intégrer une bibliothèque MIT.

Le projet vérifie :

* la source officielle ;
* la version ;
* le texte de licence ;
* les dépendances transitives ;
* l’obligation de conserver la mention de copyright ;
* l’absence de conflit avec la distribution prévue.

La bibliothèque est ensuite ajoutée à :

* `14_DEPENDANCES_0.md` ;
* `THIRD_PARTY_NOTICES.md` ou `LICENSES.md`.

L’intégration est traçable et les obligations sont conservées.

## Contre-exemple

Un développeur copie du code trouvé dans une réponse de forum et l’intègre au projet.

Il ne vérifie :

* ni l’auteur ;
* ni la licence ;
* ni la source originale ;
* ni les conditions de redistribution.

Le code est ensuite publié sous la licence du projet comme s’il avait été créé entièrement par l’équipe.

Cette intégration est non conforme.

## Cas limites

### Projet privé

Un projet non publié doit malgré tout respecter les licences, notamment lorsque des dépendances sont utilisées, modifiées ou mises à disposition de clients ou partenaires.

### Dépendance utilisée uniquement pendant le développement

Une dépendance de test ou de construction peut tout de même imposer des obligations.

Il faut vérifier si elle est distribuée ou intégrée aux fichiers produits.

### Outil externe non distribué

Un outil utilisé uniquement pour produire un fichier n’est pas nécessairement distribué avec le projet.

La licence du fichier généré et les conditions de l’outil doivent néanmoins être vérifiées.

### Police de caractères

Une police peut autoriser son utilisation mais limiter :

* sa modification ;
* sa redistribution ;
* son intégration dans un document ;
* son intégration dans une application.

### Capture d’écran

Une capture peut contenir :

* une interface protégée ;
* une marque ;
* des données personnelles ;
* une œuvre ;
* une photographie.

### Ancienne dépendance

Une dépendance retirée du code peut rester présente dans :

* les binaires ;
* les archives ;
* les images de conteneur ;
* les fichiers générés ;
* les anciens paquets.

### Licence modifiée selon la version

Une bibliothèque peut changer de licence entre deux versions.

La licence doit être vérifiée pour la version réellement utilisée.

### Plusieurs licences proposées

Lorsqu’un projet tiers propose plusieurs licences, le projet doit documenter celle qu’il utilise.

## Critères d’acceptation

La politique des licences est suffisamment définie lorsque :

* la licence principale est identifiée ;
* les catégories de contenus sont distinguées ;
* les règles d’ajout d’une dépendance sont connues ;
* les licences inconnues sont refusées provisoirement ;
* les dépendances transitives importantes sont examinées ;
* les obligations d’attribution sont prévues ;
* les fichiers `LICENSE`, `NOTICE` et licences tierces sont gérés ;
* les règles de contribution sont définies ;
* les extensions et services externes sont pris en compte ;
* les exceptions sont documentées ;
* la procédure de publication inclut un contrôle des licences ;
* les invariants sont vérifiables.

## Questions de contrôle

1. Quelle est la licence principale du projet ?
2. Le fichier `LICENSE` correspond-il réellement à cette décision ?
3. La documentation suit-elle la même licence ?
4. Les images et médias ont-ils une licence connue ?
5. Les marques sont-elles distinguées des contenus libres ?
6. Chaque dépendance possède-t-elle une source officielle ?
7. La licence de la version utilisée a-t-elle été vérifiée ?
8. Les dépendances transitives importantes ont-elles été examinées ?
9. Les licences sont-elles compatibles avec la distribution prévue ?
10. Les attributions nécessaires sont-elles conservées ?
11. Un fichier `NOTICE` doit-il être inclus ?
12. Les contributions sont-elles autorisées sous la licence du projet ?
13. Du code a-t-il été copié ou adapté depuis une autre source ?
14. Les contenus générés par une IA ont-ils été contrôlés ?
15. Les données peuvent-elles être redistribuées ?
16. Les polices peuvent-elles être intégrées et distribuées ?
17. Une licence a-t-elle changé entre deux versions ?
18. Une exception doit-elle être validée ?
19. Les paquets publiés contiennent-ils les mentions nécessaires ?
20. Un avis spécialisé est-il nécessaire ?

## Références

* `01_CONSTITUTION_0.md`
* `07_EXTENSIONS_ET_PLUGINS_0.md`
* `12_SECURITY_0.md`
* `14_DEPENDANCES_0.md`
* `18_INTERFACES_0.md`
* `19_ARCHITECTURE_DECISIONS_0.md`
* `20_CHARTE_IA_0.md`
* `21_ANTI_PATTERNS.md`
* `22_DECISION_TREE.md`
* `23_CHECKLISTS_0.md`
* `25_PARKING_0.md`
* `32_CHARTE_DONNEES_0.md`
* `LICENSE`
* `NOTICE`
* `LICENSES.md`
* `THIRD_PARTY_NOTICES.md`

<!-- Politique universelle des licences, dépendances, contenus tiers, contributions et distributions du projet. -->
