# 32_CHARTE_DONNEES

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut** : Template — à adapter au projet
> **Source d'autorité** : Charte de traitement et classification des données
> **Lien parent** : `05_MODELES_DE_DONNEES_0.md`, `12_SECURITY_0.md`, `33_RGPD_ET_MENTIONS_LEGALES_0.md`

## Objectif

Définir la manière dont sont traitées, classées et protégées toutes les données du projet.

Ce document complète :
- `05_MODELES_DE_DONNEES_0.md` (structure et modèles)
- `12_SECURITY_0.md` (sécurité générique)
- `33_RGPD_ET_MENTIONS_LEGALES_0.md` (conformité légale)
- `37_CONTENUS_SENSIBLES_0.md` (données sensibles)
- `38_DROITS_DES_PERSONNES_0.md` (droits individuels)

Il se concentre spécifiquement sur :
- classification des données ;
- règles de traitement par classe ;
- durée de conservation ;
- conditions d'exportation et synchronisation ;
- responsabilités de chaque acteur.

## Principes transversaux

### Classification

Les données doivent être classées selon leur sensibilité et usage :

| Classe | Exemple | Accès | Audit | Chiffrement |
|---|---|---|---|---|
| **Publique** | Documentation publique | Sans restriction | Optionnel | Non |
| **Interne** | Procédures de travail | Équipe uniquement | Recommandé | Non |
| **Confidentielle** | Contrats, finances | Responsables approuvés | Obligatoire | Recommandé |
| **Personnelle** | Identifiants, emails | Titulaire + minimal | Obligatoire | Obligatoire |
| **Sensible (RGPD)** | Données de santé, origines | Strictement nécessaire | Obligatoire | Obligatoire |

### Traitement minimal

- Collecter uniquement les données réellement nécessaires au fonctionnement du projet.
- Nettoyer régulièrement les données devenues inutiles, selon les durées définies.
- Limiter l'accès au strict besoin professionnel ou fonctionnel.

### Durée de rétention

À adapter au contexte légal et métier. **Les durées ci-dessous sont des exemples et doivent être ajustées à votre contexte réel :**

| Classe | Exemple de durée | Fondement typique |
|---|---|---|
| Publique | Selon pertinence projet | Pas de limitation légale standard |
| Interne | Exemple: 2 ans après clôture d'usage | Besoins opérationnels et audit interne |
| Confidentielle | Durée du contrat + délai légal (ex: 3 ans) | Obligation légale/contractuelle |
| Personnelle | Minimum nécessaire + délai légal (ex: RGPD) | RGPD articles 5 et 17 |
| Sensible | Strictement minimum + délai légal | Sécurité, RGPD, secteur réglementé |

### Exportation et synchronisation

**Données exportables** : Identifier les données qui peuvent être exportées, puis exporter uniquement le minimum nécessaire.  
**Conditions recommandées** :
- Tracer les exports (qui, quand, vers où, pourquoi)
- Chiffrer les données personnelle/sensible en transit
- Documenter la base légale, contractuelle ou organisationnelle justifiant chaque export
- Valider les destinations autorisées auprès du responsable compétent

**Synchronisation** : Si données synchronisées entre systèmes :
- Source d'autorité clairement établie
- Processus de sync documenté
- Fréquence et latence définies
- Mécanisme de conflits résolu

## Questions à adapter au projet

1. **Quel est le contexte légal** (secteur, géographie, clients) ?
   - Quelles obligations légales spéciales (santé, finance, etc.) ?

2. **Quelles données avons-nous** ?
   - Personnelles ? Sensibles ? Financières ? Techniques ?

3. **Où sont-elles stockées** ?
   - Serveurs internes ? Cloud ? Tiers ?

4. **Qui y accède** ?
   - Équipe interne ? Clients ? Partenaires ? Prestataires ?

5. **Comment les protégeons-nous** ?
   - Chiffrement ? Authentification ? Logs ?

6. **Quand les supprimons-nous** ?
   - Délais par classe de donnée ?

7. **Comment les exportons-nous** ?
   - Formats autorisés ? Chiffrement ? Audit ?

8. **Comment synchronisons-nous** ?
   - Entre systèmes ? Fréquence ? Conflit ?

## Références

* `05_MODELES_DE_DONNEES_0.md` — Structure des données
* `12_SECURITY_0.md` — Sécurité générique
* `33_RGPD_ET_MENTIONS_LEGALES_0.md` — Conformité légale RGPD
* `37_CONTENUS_SENSIBLES_0.md` — Données sensibles (santé, criminel, etc.)
* `38_DROITS_DES_PERSONNES_0.md` — Droits RGPD (accès, suppression, portabilité)
* `28_LOG_SPEC_0.md` — Audit et traçabilité

---

**Note importante** : Ce document est un template universel. Chaque projet doit l'adapter à son contexte réel, ses données réelles, et ses obligations légales réelles.

Le traitement des données peut reposer sur plusieurs fondements légaux : consentement, obligation contractuelle, obligation légale, intérêt légitime, mission d'intérêt public, ou intérêts vitaux. Le choix dépend du contexte de votre projet et de votre juridiction.

**Les modèles doivent toujours être relus et adaptés avant utilisation.** Une personne compétente (responsable métier, juriste, responsable données) doit valider cette charte selon le contexte réel, notamment pour tout traitement de données sensibles (santé, criminel, biométriques), de données personnelles en contexte réglementé, ou impliquant des tiers.
