# Idées validées / Todo

Idées retenues qui deviennent des tâches concrètes pour le projet Fondation.

---

## Clarifier le statut de `MODULE_COMPLET_SITE_BD`

**Statut :** à traiter
**Origine :** ADR-0026 — Fondation devient le socle actif officiel
(`docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`).

`MODULE_COMPLET_SITE_BD` a été construit sur `PROJECT_FOUNDATION_COMMON`.
`PROJECT_FOUNDATION_COMMON` devient une source historique, un brouillon V0 et
une matière première : il faut décider du statut de ce module.

Élément nouveau constaté dans ce dépôt : `structure_site_internet/` existe déjà
dans Fondation, avec une volumétrie très proche de celle décrite pour
`MODULE_COMPLET_SITE_BD` (`base_de_donnees/` = 11 sous-dossiers,
`site_internet/` = 37 sous-dossiers). `ROADMAP.md` (Passe 3, « Site internet et
base de données ») note déjà : « Rattacher `MODULE_COMPLET_SITE_BD/02_SITE_INTERNET/`
et `01_BASE_DE_DONNEES/` sans les réinventer » — statut : à décider.

Deux options restent ouvertes :

1. **Rattachement formel** — confirmer que `structure_site_internet/` est bien
   la suite de `MODULE_COMPLET_SITE_BD`, et documenter cette filiation
   explicitement (au lieu de deux structures qui se ressemblent sans lien
   déclaré).
2. **Archivage historique V0** — traiter `MODULE_COMPLET_SITE_BD` comme un
   artefact indépendant lié à `PROJECT_FOUNDATION_COMMON`, sans le rattacher
   formellement à `structure_site_internet/`.

**Décision attendue :**

```text
MODULE_COMPLET_SITE_BD = rattaché formellement à structure_site_internet/
ou
MODULE_COMPLET_SITE_BD = archive historique V0, indépendante
```

---

## Migrer la nomenclature des modules vers M1_MODULE_PRINCIPAL / etc.

**Statut :** ✅ traité — 2026-07-08.
**Origine :** `docs/livre_blanc/LIVRE_BLANC_FONDATION.md` (chapitre 5.3 et 7).

Renommage exécuté avec validation humaine explicite, dans une passe dédiée.
Voir `docs/suivi_projet/rapports/RAPPORT_RENOMMAGE_MODULES.md` pour le détail complet (dossiers renommés,
fichiers modifiés, vérification qu'aucune référence courante n'a été oubliée).

```text
M1_Core/      → M1_MODULE_PRINCIPAL/
M2_Core/      → M2_MODULE_SECONDAIRE/
M3_Core/      → M3_MODULE_COMPLEMENTAIRE/
M4_plugins/   → M4_PLUGINS/
```

`M_poste_de_pilotage/` volontairement non renommé dans cette passe (rôle
prioritaire sur la casse du nom).

**Décision attendue :** *(résolue — conservée ci-dessous pour mémoire)*

```text
Renommage des dossiers réels = validé, exécuté
```

---

## Clarifier la licence de la documentation Fondation (Apache-2.0 vs CC BY-SA 4.0)

**Statut :** ✅ traité — 2026-07-08.
**Origine :** ADR-0027 — Fondation publié sous Apache-2.0
(`docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`).

`13_LICENSE_POLICY_0.md` prévoit CC BY-SA 4.0 pour la documentation officielle
du Core Gesyra (ADR-0020). ADR-0027 place tout le dépôt Fondation, y compris
sa documentation générale (livre blanc, livre technique,
`docs/LEGAL_ET_CONFORMITE/`), sous Apache-2.0, sans trancher explicitement
si une partie de cette documentation devrait plutôt suivre CC BY-SA 4.0.

**Décision clarifiée par ADR-0028** : Apache-2.0 pour Fondation dans son
ensemble ; CC BY-SA 4.0 seulement pour les périmètres explicitement
identifiés (documentation officielle du Core Gesyra historique, via
`13_LICENSE_POLICY_0.md`, qui a reçu une note de clarification). Aucune
mention historique supprimée — seul le périmètre est précisé.

**Décision attendue :** *(résolue — conservée ci-dessous pour mémoire)*

```text
Documentation Fondation = reste sous Apache-2.0 (comme le reste du dépôt)
```
