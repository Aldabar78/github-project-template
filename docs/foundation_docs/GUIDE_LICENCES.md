# GUIDE_LICENCES

> Statut : rempli (v1) · Rôle : **guide pédagogique de choix et de vérification des licences**

## Avertissement

Ce document fournit des repères généraux. Il ne constitue pas un avis juridique et doit être vérifié, adapté et validé selon le pays, le projet, les titulaires de droits, les contrats et les ressources réellement utilisées.

## Objectif

Aider un porteur de projet à :

- comprendre pourquoi une licence est nécessaire ;
- distinguer code, documentation, données, images et autres contenus ;
- choisir une famille de licence cohérente avec son objectif ;
- vérifier les obligations héritées de Fondation et des ressources tierces ;
- documenter clairement les droits accordés et les restrictions.

Ce guide complète `13_LICENSE_POLICY_0.md` :

- `13_LICENSE_POLICY_0.md` définit la politique interne de vérification et d’acceptation des licences ;
- le présent guide aide à choisir la licence du projet ou de ses différentes parties.

## Règle fondamentale

Un contenu visible publiquement n’est pas automatiquement librement réutilisable.

En l’absence de licence ou d’autorisation explicite, le droit d’auteur et les autres droits applicables restent réservés à leurs titulaires.

## Licence de Fondation

Fondation est fourni sous la licence indiquée par les fichiers `LICENSE` et, lorsqu’il existe, `NOTICE` à la racine du dépôt.

Un projet créé à partir de Fondation peut choisir sa propre licence, à condition de :

- respecter les obligations de la licence de Fondation pour les éléments repris ;
- conserver les mentions obligatoires ;
- respecter les licences des dépendances et ressources tierces ;
- ne pas présenter comme original un contenu provenant d’un tiers ;
- vérifier les incompatibilités éventuelles.

## Avant de choisir

Identifier séparément :

| Élément | Exemples | Titulaire ou source | Licence actuelle | Licence souhaitée |
|---|---|---|---|---|
| Code | application, scripts |  |  |  |
| Documentation | guides, modèles |  |  |  |
| Données | catalogues, jeux de données |  |  |  |
| Images et médias | photos, logos, vidéos |  |  |  |
| Polices | fontes embarquées |  |  |  |
| Modèles | fichiers, gabarits |  |  |  |
| Contenus de tiers | citations, cartes, ressources |  |  |  |

Un même projet peut utiliser plusieurs licences lorsque les périmètres sont clairement séparés.

## Grandes familles pour le code

### MIT

- Licence permissive et courte.
- Autorise largement l’usage, la modification et la redistribution, y compris commerciale.
- Impose principalement de conserver l’avis de droit d’auteur et la licence.
- Ne contient pas la même clause explicite de brevet qu’Apache-2.0.

### BSD-2-Clause et BSD-3-Clause

- Licences permissives proches de MIT.
- BSD-3-Clause ajoute une clause interdisant d’utiliser le nom des contributeurs pour promouvoir un dérivé sans autorisation.

### Apache-2.0

- Licence permissive.
- Autorise l’usage, la modification et la redistribution, y compris commerciale.
- Prévoit des obligations de conservation des mentions et, lorsqu’il s’applique, du fichier `NOTICE`.
- Comprend une concession explicite de brevet et des dispositions associées.
- Souvent adaptée aux projets souhaitant une réutilisation large avec un cadre plus détaillé que MIT.

### GPL

- Licence à copyleft fort pour les distributions de logiciels dérivés.
- Exige généralement que le code dérivé distribué soit fourni sous GPL avec son code source, selon les conditions de la version concernée.
- Peut être incompatible avec certaines licences ou stratégies de distribution fermée.

### AGPL

- Copyleft fort incluant l’usage du logiciel à travers un réseau.
- Peut obliger à proposer le code source modifié aux utilisateurs d’un service en ligne.
- À examiner avec attention pour les projets SaaS ou les organisations ayant des politiques restrictives.

### LGPL

- Copyleft principalement centré sur une bibliothèque.
- Permet sous conditions son utilisation par des logiciels sous d’autres licences.
- Les modifications de la bibliothèque elle-même doivent généralement rester sous LGPL.
- Les conditions dépendent de la version et de la manière dont la bibliothèque est intégrée.

### MPL-2.0

- Copyleft au niveau des fichiers concernés.
- Permet de combiner des fichiers MPL avec d’autres fichiers sous des licences différentes, sous réserve de respecter les obligations sur les fichiers MPL.
- Offre un compromis entre partage obligatoire des modifications et flexibilité d’intégration.

## Licences pour documentation, images et contenus

### CC0

- Outil destiné à placer autant que possible une œuvre dans le domaine public ou à renoncer aux droits correspondants.
- À vérifier selon les droits auxquels il est juridiquement possible de renoncer.

### CC BY

- Autorise la réutilisation et l’adaptation, y compris commerciale, avec attribution.

### CC BY-SA

- Autorise la réutilisation et l’adaptation avec attribution.
- Les adaptations doivent être partagées sous la même licence ou une licence compatible prévue.

### CC BY-NC

- Interdit les usages commerciaux selon la définition de la licence.
- La notion de commercial peut être plus large ou plus ambiguë que prévu ; elle peut limiter fortement la réutilisation.

### CC BY-ND

- Autorise la redistribution sous conditions mais interdit la diffusion d’adaptations.
- Peu adaptée aux contenus destinés à être traduits, corrigés ou personnalisés.

### Creative Commons et code

Les licences Creative Commons ne sont généralement pas recommandées pour le code logiciel. Utiliser une licence logicielle conçue pour gérer le code source, la distribution, les contributions et, si nécessaire, les brevets.

## Données et bases de données

Les données peuvent être protégées par plusieurs régimes : droit d’auteur, droit sui generis des bases de données, secret, contrat, confidentialité ou règles sectorielles.

Selon le projet, examiner notamment :

- CC0 ;
- licences Open Data Commons ;
- licences publiques nationales ou institutionnelles ;
- conditions spécifiques du fournisseur de données.

La présence de données personnelles ne peut pas être réglée uniquement par une licence ouverte : le RGPD, les droits des personnes et les finalités du traitement restent applicables.

## Propriétaire ou tous droits réservés

Un projet peut rester propriétaire et n’accorder que les droits prévus par un contrat ou des conditions d’utilisation.

Cette option peut convenir lorsque le code ou le contenu ne doit pas être réutilisé librement, mais elle doit rester compatible avec les licences des éléments intégrés.

## Double licence et licence commerciale

Un titulaire peut proposer le même contenu sous plusieurs licences, par exemple :

- une licence libre pour certains usages ;
- une licence commerciale pour d’autres usages ou garanties.

Cette stratégie nécessite de maîtriser les droits sur toutes les contributions. Une contribution acceptée sans accord approprié peut empêcher de relicencier l’ensemble.

## Contributions

Avant d’accepter des contributions externes, préciser :

- la licence des contributions ;
- si le contributeur conserve ses droits ;
- les permissions accordées au projet ;
- l’usage éventuel d’un DCO ou d’un CLA ;
- les règles concernant les contenus générés ou assistés par IA ;
- la manière de retirer ou corriger une contribution.

## Compatibilité des licences

Deux licences peuvent être individuellement valides mais incompatibles dans une combinaison donnée.

Avant intégration, vérifier :

- le type de lien ou de combinaison ;
- la distribution ou non du résultat ;
- les obligations de mise à disposition du code source ;
- les restrictions d’usage ;
- les clauses de brevet ;
- l’attribution ;
- les obligations de partage à l’identique ;
- les conditions propres à chaque version de licence.

Ne pas conclure uniquement à partir du nom abrégé d’une licence.

## Ressources sans licence claire

Ne pas intégrer automatiquement un élément parce qu’il est accessible sur Internet.

Lorsque la licence est absente ou ambiguë :

1. rechercher les conditions officielles ;
2. identifier le titulaire ;
3. demander une autorisation si nécessaire ;
4. choisir une ressource alternative ;
5. documenter la décision.

## Marques, noms et logos

Une licence de code ou de contenu n’accorde pas nécessairement le droit d’utiliser :

- une marque ;
- un logo ;
- un nom commercial ;
- l’identité visuelle ;
- le nom d’une personne ;
- une présentation laissant croire à une approbation officielle.

Ces droits doivent être vérifiés séparément.

## Intelligence artificielle

Pour un contenu produit avec une IA, vérifier :

- les conditions du fournisseur ;
- les droits sur les entrées ;
- la possibilité de protéger ou licencier la sortie ;
- les risques de reproduction de contenus tiers ;
- les obligations de transparence ;
- la présence de données personnelles ou confidentielles.

Une sortie IA ne devient pas automatiquement libre de droits ni juridiquement sûre.

## Documentation minimale du projet

Avant publication, prévoir selon les besoins :

- `LICENSE` — texte complet de la licence principale ;
- `NOTICE` — attributions et mentions requises ;
- une section licences dans le `README` ;
- un inventaire des ressources tierces ;
- les licences propres aux sous-dossiers lorsque les périmètres diffèrent ;
- une politique de contributions ;
- les conditions d’utilisation pour un service ;
- les mentions légales et informations de conformité.

## Modèle de décision

```markdown
# Choix de licence

- Projet ou composant :
- Titulaire(s) des droits :
- Type de contenu : code / documentation / données / média / autre
- Objectif de diffusion :
- Usages commerciaux autorisés : oui / non / sous conditions
- Modifications autorisées :
- Partage à l’identique souhaité :
- Brevets à prendre en compte :
- Dépendances et licences tierces :
- Licence retenue :
- Raisons :
- Obligations à respecter :
- Validé par :
- Date :
- Révision prévue :
```

## Check-list avant publication

- [ ] Les titulaires des droits sont identifiés.
- [ ] Chaque catégorie de contenu possède une licence ou une autorisation claire.
- [ ] Les ressources tierces et leurs versions sont inventoriées.
- [ ] Les compatibilités ont été vérifiées.
- [ ] Les attributions et mentions obligatoires sont conservées.
- [ ] Les marques et logos sont traités séparément.
- [ ] Les contributions externes sont encadrées.
- [ ] Les données personnelles ne sont pas confondues avec des données librement licenciables.
- [ ] Le fichier `LICENSE` correspond réellement au choix annoncé.
- [ ] Le fichier `NOTICE`, s’il est requis, est à jour.
- [ ] Le choix a été validé par une personne compétente lorsque l’enjeu le justifie.

## Références internes

- `13_LICENSE_POLICY_0.md`
- `14_DEPENDANCES_0.md`
- `19_ARCHITECTURE_DECISIONS_0.md`
- `20_CHARTE_IA_0.md`
- `23_CHECKLISTS_0.md`
- `33_RGPD_ET_MENTIONS_LEGALES_0.md`
