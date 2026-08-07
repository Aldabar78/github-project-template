# Rapport de vérification — Fichiers légaux

Date : 2026-07-08

## 1. Fichiers légaux inspectés

- Les 53 fichiers `.md` de `docs/LEGAL_ET_CONFORMITE/` (18 dans
  `01_DOCUMENTS_PUBLICS/`, 19 dans `02_CONFORMITE_INTERNE/`, 6 à la racine du
  module).
- Recherche élargie, hors `docs/LEGAL_ET_CONFORMITE/`, de tout fichier lié à
  mentions légales, RGPD, confidentialité, CGU, cookies, sécurité ou
  conformité : identifiés notamment les fichiers `REGLES_GENERALES_RGPD.md`,
  `REGLES_GENERALES_SECURITE.md`, `REGLES_GENERALES_LOGS_ERREURS.md` et
  `CHECKLIST_AVANT_MISE_EN_LIGNE.md` de `structure_site_internet/` (présents
  en double : une copie à la racine du module, une copie dans
  `site_internet/docs_module/`).
- `SECURITY.md` (racine, créé lors d'une passe précédente) inspecté : contient
  déjà une clause propre adaptée à sa nature (« chaque projet dérivé de
  Fondation doit adapter cette section à son contexte réel »), non modifiée.

## 2. Fichiers contenant déjà une clause de non-responsabilité

**49 fichiers** sur les 53 de `docs/LEGAL_ET_CONFORMITE/` avaient déjà la
clause complète, sous un titre identique dans les 49 cas
(« **Avertissement important** »), avec un wording strictement homogène. Le
contenu de cette clause existante couvre déjà l'intégralité des exigences
demandées :

- document fourni comme modèle de départ ;
- ne constitue pas un conseil juridique, fiscal, comptable, technique ou
  professionnel ;
- auteur de Fondation non responsable d'un usage incorrect ;
- utilisateur seul responsable d'adapter selon son projet, son pays, son
  activité, son statut juridique, les données réellement traitées et la
  législation en vigueur ;
- recommandation de validation par une personne compétente avant publication.

Aucune reformulation nécessaire : le wording existant satisfait déjà la
clause minimale demandée, avec plus de détail (mention explicite du pays, du
statut juridique et des données réellement traitées).

## 3. Fichiers corrigés

### 3.1 Clause ajoutée (absente alors que le contenu est substantiellement légal/RGPD/sécurité)

- `structure_site_internet/REGLES_GENERALES_RGPD.md`
- `structure_site_internet/REGLES_GENERALES_SECURITE.md`
- `structure_site_internet/REGLES_GENERALES_LOGS_ERREURS.md`
- `structure_site_internet/CHECKLIST_AVANT_MISE_EN_LIGNE.md`

Ces quatre fichiers existent aussi en copie dans
`structure_site_internet/site_internet/docs_module/`, où la clause était déjà
présente : incohérence entre les deux copies, corrigée en reprenant
exactement le même wording que la copie déjà correcte (aucune nouvelle
formulation inventée).

### 3.2 Nom de dossier obsolète corrigé (trouvé en marge de cette vérification)

En relisant `docs/LEGAL_ET_CONFORMITE/` document par document, une erreur
factuelle distincte a été repérée : plusieurs fichiers couramment consultés
désignaient encore le module par son ancien nom `10_LEGAL_ET_CONFORMITE/`
(numéroté), alors que le dossier réel est `docs/LEGAL_ET_CONFORMITE/` (sans
préfixe numérique) depuis la réorganisation en modules M1-M4. Corrigé dans :

- `docs/LEGAL_ET_CONFORMITE/README.md` (titre du document)
- `docs/LEGAL_ET_CONFORMITE/STRUCTURE.md` (schéma d'arborescence)
- `docs/LEGAL_ET_CONFORMITE/DOCUMENT_REFERENCE_COMPLET.md` (texte + schéma)
- `01_DOCUMENTS_PUBLICS/STRUCTURE_DOCUMENTS_PUBLICS.md` (renvoi croisé)
- `02_CONFORMITE_INTERNE/STRUCTURE_CONFORMITE_INTERNE.md` (renvoi croisé)

Cette correction n'était pas demandée explicitement dans la consigne de
vérification des clauses légales, mais a été traitée dans la foulée car
trouvée en marge du même travail d'inspection, et documentée séparément dans
le changelog pour rester traçable.

## 4. Fichiers restant à contrôler par l'utilisateur

Sans exception : **tous** les documents de `docs/LEGAL_ET_CONFORMITE/` et les
`REGLES_GENERALES_*.md` de `structure_site_internet/` restent des modèles à
compléter, adapter et faire valider avant tout usage réel — c'est précisément
l'objet de la clause présente dans chacun d'eux. Aucun de ces documents n'a
été « validé » par cette passe : la clause elle-même exclut explicitement
cette lecture.

## 5. Fichiers volontairement non modifiés

- **Mentions historiques du nom de dossier obsolète** : `ROADMAP.md`
  (section « Historique des passes antérieures », Passe 4 — référence au nom
  du fichier ZIP source d'origine), `CHANGELOG.md` (entrée déjà existante
  décrivant la réorganisation passée), et
  `docs/LEGAL_ET_CONFORMITE/02_CONFORMITE_INTERNE/JOURNAL_DE_CONFORMITE_RGPD.md`
  (entrée de journal datée du 2026-07-03, décrivant un fait à ce moment-là).
  Non réécrites, conformément au principe déjà établi dans ce dépôt (ADR-0023)
  de ne pas réécrire rétroactivement des mentions historiques datées.
- **Fichiers `STRUCTURE_*.md` internes de `structure_site_internet/`**
  (ex. `STRUCTURE_DONNEES_PERSONNELLES.md`, `STRUCTURE_SECURITE.md`) : non
  modifiés. Ce sont des règles d'organisation de dossier (« quoi mettre, quoi
  éviter »), pas du contenu légal en soi — ils renvoient déjà explicitement
  vers les documents `REGLES_GENERALES_*.md` qui, eux, portent la clause.
  Ajouter la clause à ces fichiers organisationnels aurait été redondant.
- **Fichiers de méta-navigation sans contenu légal propre**
  (`INVENTAIRE_DOCUMENTS_PUBLICS.md`, `STRUCTURE_DOCUMENTS_PUBLICS.md`,
  `INVENTAIRE_CONFORMITE_INTERNE.md`, `STRUCTURE_CONFORMITE_INTERNE.md`) :
  non modifiés. Ils renvoient déjà explicitement, dans leur texte, vers
  « l'avertissement présent dans chaque document » — dupliquer la clause
  complète dans un fichier d'inventaire n'aurait apporté aucune protection
  supplémentaire et serait allé à l'encontre du principe « une autorité = un
  document » déjà appliqué dans ce dépôt.
- **`DECISIONS_A_PRENDRE_PLUS_TARD.md`, `SYNTHESE_MODULE_SITE_BD.md`,
  `GLOSSAIRE_SIMPLE.md`, `GUIDE_DEMARRAGE_DEBUTANT.md`,
  `MODELE_GITIGNORE_A_ADAPTER.md`** : non modifiés. Contenu technique ou
  pédagogique, pas du contenu légal en soi (`DECISIONS_A_PRENDRE_PLUS_TARD.md`
  mentionne le RGPD une fois comme point à trancher, sans donner de conseil
  juridique).

## 6. Risques détectés

- **Incohérence entre copies** (section 3.1) : quatre documents à contenu
  RGPD/sécurité réel existaient en double, avec la clause présente sur une
  copie et absente sur l'autre. Risque réel si la copie sans clause avait été
  utilisée isolément (par exemple si un projet dérivé copie uniquement
  `structure_site_internet/` sans passer par `docs_module/`). Corrigé.
- **Aucune affirmation de conformité non vérifiée détectée** : recherche
  ciblée (« conforme au RGPD », « respecte la loi », etc.) négative sur
  l'ensemble de `docs/LEGAL_ET_CONFORMITE/`.
- **Aucune coordonnée réelle codée en dur détectée** : recherche de motifs
  d'e-mail hors placeholders `{{VARIABLE}}`, négative.
- **Un champ précédemment corrigé reste cohérent** : le champ
  « Nom du projet » de `MENTIONS_LEGALES_0.md` (corrigé lors d'une passe
  précédente de « Gesyra » codé en dur vers « À compléter ») a été revérifié
  et reste correct.

## 7. Points ouverts (rappel, inchangés par cette passe)

- `LICENSE` = à compléter.
- `MODULE_COMPLET_SITE_BD` = statut à décider.
- `M_poste_de_pilotage/` = nom conservé pour l'instant.
- 12 documents narratifs de `01_DOCUMENTS_PUBLICS/` mentionnant « Gesyra »
  dans leur prose (signalé lors d'une passe précédente) — non concerné par
  cette vérification, qui porte sur la présence de la clause, pas sur
  l'identité du projet nommé dans le texte.
