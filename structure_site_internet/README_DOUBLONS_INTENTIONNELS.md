# Doublons intentionnels — module autonome site_internet

## Contexte

Le sous-répertoire `structure_site_internet/site_internet/docs_module/` contient des copies de fichiers présents également à la racine de `structure_site_internet/`.

**C'est intentionnel.**

## Raison

Le module `site_internet/` est conçu pour être **copiable et autonome**. Un utilisateur peut copier le dossier complet `structure_site_internet/site_internet/` dans son projet sans avoir besoin des fichiers parents.

Pour cela, tous les documents nécessaires doivent être présents localement dans `docs_module/`.

## Source d'autorité

Pour chaque fichier en doublon:
- **Fichier parent** (`structure_site_internet/`) = Source d'autorité primaire
- **Fichier copie** (`structure_site_internet/site_internet/docs_module/`) = Copie autonome

## Règle de synchronisation

Si un fichier dupliqué doit être modifié:

1. **Modifier d'abord le fichier parent** (`structure_site_internet/`)
2. **Puis propager la modification** à `structure_site_internet/site_internet/docs_module/`
3. **Documenter le changement** dans le CHANGELOG du module

## Fichiers en doublon

| Fichier | Parent | Copie | Type |
|---|---|---|---|
| `CHECKLIST_AVANT_MISE_EN_LIGNE.md` | ✓ | ✓ | Template avant lancement |
| `GLOSSAIRE_SIMPLE.md` | ✓ | ✓ | Vocabulaire spécifique site |
| `DECISIONS_A_PRENDRE_PLUS_TARD.md` | ✓ | ✓ | Parking de décisions |
| `MODELE_GITIGNORE_A_ADAPTER.md` | ✓ | ✓ | Template Git |
| `REGLES_GENERALES_LOGS_ERREURS.md` | ✓ | ✓ | Règles de logging |
| `REGLES_GENERALES_RGPD.md` | ✓ | ✓ | Conformité RGPD |
| `REGLES_GENERALES_SECURITE.md` | ✓ | ✓ | Principes de sécurité |
| `SYNTHESE_MODULE_SITE_BD.md` | ✓ | ✓ | Synthèse architecture site+DB |
| `GUIDE_DEMARRAGE_DEBUTANT.md` | ✓ | ✓ | Onboarding utilisateur |

## Notes

- Cette stratégie de doublons est **limite acceptable** pour ce module spécifique.
- Pour les autres modules (M1, M2, M3, M4), une stratégie similaire peut être appliquée si ils sont destinés à être autonomes.
- Toute nouvelle modification d'un fichier dupliqué doit respecter la règle source → copie.
