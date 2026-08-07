# FAQ

> Questions fréquentes d'un nouvel utilisateur de Fondation.

---

## Est-ce que je dois tout garder ?

Non. Fondation prévoit une structure complète, mais un dossier non utilisé
par votre projet peut rester vide, ou être retiré si vous préférez. Voir
`02_ADAPTER_FONDATION_A_MON_PROJET.md`.

## Est-ce que je peux supprimer les rapports ?

Oui, si vous partez d'une copie personnelle pour un nouveau projet. Les
rapports de `archives/fondation/rapports/` documentent la construction de
Fondation lui-même, pas de votre projet. Si vous contribuez directement à
Fondation, en revanche, ne les supprimez pas sans validation — ce sont des
traces de traçabilité utiles à ce dépôt précis.

## Est-ce que je dois garder les ADR ?

Cela dépend de votre usage. Si vous gardez Fondation comme référence, oui.
Si vous démarrez un nouveau projet, vous pouvez ne pas en avoir besoin au
début — mais l'idée d'un registre de décisions (une ADR par choix
structurant important) reste une bonne pratique à reprendre pour votre
propre projet, même en repartant d'un registre vide.

## Pourquoi certains `.gitignore` sont commentés ?

Parce que Fondation publie volontairement une structure complète : les
dossiers comme `logs/` doivent rester visibles dans le modèle. Voir
`04_GITIGNORE.md` pour le détail et comment activer ces règles dans un vrai
projet.

## Est-ce que Fondation est un logiciel ou une structure documentaire ?

Une structure documentaire et méthodologique — un ensemble de dossiers, de
fichiers de repère et de règles, pas un programme qui s'exécute. Voir
`docs/livre_blanc/LIVRE_BLANC_FONDATION.md` pour le détail.

## Puis-je utiliser Fondation avec un projet privé ?

Oui. Rien n'impose que le projet dérivé soit public.

## Puis-je utiliser Fondation avec Claude, ChatGPT ou une IA locale ?

Oui, voir `06_UTILISER_AVEC_CLAUDE_OU_IA.md` pour un prompt de démarrage
prêt à copier.

## Que dois-je remplacer avant publication ?

Voir `03_FICHIERS_A_COMPLETER.md` pour la liste par priorité, et
`07_CHECKLIST_AVANT_PREMIER_COMMIT.md` pour la vérification finale.

## Quelle différence entre la version complète et une version starter ?

Aujourd'hui, Fondation n'existe qu'en version complète : toute la
structure, tout l'historique. Une version allégée, appelée pour l'instant
`Fondation_starter`, est une **idée à l'étude**, pas encore réalisée.
Objectif envisagé :

- une version allégée pour démarrer plus vite ;
- moins d'historique conservé ;
- moins de rapports ;
- uniquement les fichiers utiles au démarrage d'un nouveau projet.

Tant que cette version n'existe pas, `02_ADAPTER_FONDATION_A_MON_PROJET.md`
explique comment simplifier vous-même votre copie de Fondation pour
obtenir un résultat comparable.
