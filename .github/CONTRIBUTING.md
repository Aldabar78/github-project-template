# Contribuer à Fondation

Merci de vouloir contribuer. Ce guide explique comment le faire proprement.

Fondation est un **template documentaire et technique** : un socle de départ pour
organiser, documenter et publier des projets. Contribuer ici, c'est donc
principalement contribuer à une structure et à une méthode, pas à un logiciel
au sens classique.

## Avant de contribuer

Lire d'abord, dans cet ordre :

1. `README.md` — présentation générale.
2. `ORGANISATION_DU_PROJET.md` — rangement concret et règle documentaire.
3. `STRUCTURE_GENERALE.md` — structure globale et inventaire technique lisible de ce qui existe réellement dans le dépôt.
4. `CLAUDE.md` — règles de travail (valables aussi pour un contributeur humain).
5. `docs/livre_blanc/LIVRE_BLANC_FONDATION.md` — pourquoi le projet existe et
   quels choix de conception le structurent.

Une contribution qui n'a pas lu ces cinq documents risque de recréer quelque
chose qui existe déjà, ou de contredire une règle déjà posée.

## Règles de fond

- **Ne pas créer de doublon documentaire.** Si une règle existe déjà quelque
  part, la référencer plutôt que la répéter ou la réécrire ailleurs.
- **Une responsabilité = un dossier.** Ne pas mélanger plusieurs sujets dans un
  même fichier ou un même dossier.
- **Une autorité = un document.** Chaque règle importante doit avoir une seule
  source qui fait foi ; les autres documents y renvoient, ils ne la dupliquent
  pas.
- **Simplicité d'abord.** Une fonctionnalité, un fichier ou une dépendance ne
  se justifient que s'ils servent un besoin réel, pas parce qu'ils pourraient
  être utiles un jour.
- **Respecter la licence** : Fondation est publié sous Apache-2.0 (voir
  `LICENSE` et `NOTICE`). Si votre contribution crée un nouveau projet dérivé
  de Fondation, vous choisissez la licence de ce projet séparément — voir
  `docs/foundation_docs/GUIDE_LICENCES.md`.
- **Ne jamais ajouter de données sensibles** : secrets, clés, mots de passe,
  données personnelles réelles, exports privés. Voir `SECURITY.md`.

## Types de contribution

Distinguer trois niveaux avant de proposer une modification :

- **Correction mineure** — faute, lien cassé, incohérence de nommage,
  formulation à clarifier. Peut être proposée directement.
- **Proposition d'amélioration** — nouvelle idée, nouveau fichier, nouvelle
  section. À déposer d'abord comme idée (voir `docs/suivi_projet/BOITE_A_IDEES.md`
  si vous travaillez sur ce dépôt en local) avant de l'implémenter.
- **Modification structurante** — changement d'architecture, de règle
  documentaire, de nomenclature, ou toute décision qui engage le projet dans
  la durée. Nécessite une ADR (voir ci-dessous).

## Documenter une modification importante

Toute modification importante doit être compréhensible plusieurs mois plus
tard, par quelqu'un qui n'a pas suivi le travail au jour le jour :

- une modification ponctuelle se documente dans `CHANGELOG.md` ;
- une décision structurante et durable se documente comme une nouvelle entrée
  dans le registre ADR, `docs/foundation_docs/19_ARCHITECTURE_DECISIONS_0.md`
  (registre actif — ne pas créer de second système de décisions).

## Avant de proposer une Pull Request

- Vérifier qu'aucun secret, mot de passe, clé ou donnée personnelle réelle
  n'est inclus.
- Vérifier qu'aucun document existant n'est dupliqué.
- Régénérer les structures concernées avec `update_structures_inventaires.py` si des fichiers ont été ajoutés, déplacés ou supprimés.
- Vérifier que la documentation impactée reste cohérente avec la modification.
- Utiliser le modèle de Pull Request fourni
  (`.github/pull_request_template.md`).
