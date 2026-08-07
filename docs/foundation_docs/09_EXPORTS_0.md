# 09_EXPORTS

> **Statut** : V0 — Document prérempli, à adapter et à valider pour votre contexte.


> **Statut :** rempli — v1
> **Source d’autorité :** règles générales des exports du projet

## Objectif

Définir les exports produits par le projet, leur contenu, leur format, leur destination et leurs règles de génération.

Ce document doit permettre de savoir :

* quelles données ou ressources peuvent être exportées ;
* pour quel destinataire ;
* dans quel format ;
* avec quelles transformations ;
* avec quelles exclusions ;
* selon quelles règles de confidentialité, de traçabilité et de reproductibilité.

Les exports spécialisés peuvent être décrits dans des documents complémentaires lorsque le projet en a besoin.

## Périmètre

Ce document décrit :

* les types d’exports ;
* leur contenu ;
* leurs destinataires ;
* leurs formats ;
* leurs règles communes ;
* les données incluses et exclues ;
* les exigences de sécurité ;
* les règles de nommage ;
* les conditions de validation.

Il ne décrit pas nécessairement :

* l’implémentation technique complète ;
* les fonctions ou commandes précises ;
* les détails d’interface ;
* les règles métier internes ;
* les procédures d’import ;
* les spécifications propres à un export complexe.

## Principe général

Un export produit une représentation, une copie ou un paquet destiné à un usage défini.

Un export ne doit pas :

* modifier les données ou sources d’origine ;
* devenir implicitement la nouvelle source d’autorité ;
* exposer des données non prévues ;
* masquer les transformations appliquées ;
* présenter un résultat partiel comme complet ;
* introduire silencieusement une interprétation ou une décision.

Lorsqu’un export transforme les données, cette transformation doit être documentée.


## Flux d'export — Représentation visuelle

```mermaid
flowchart LR
    A["Source<br/>(données)"]
    B["Sélection<br/>(périmètre)"]
    C["Filtrage<br/>(règles)"]
    D["Transformation<br/>(format)"]
    E["Contrôle<br/>(validation)"]
    F["Export<br/>(production)"]
    G["Destination<br/>(livraison)"]
    
    A --> B --> C --> D --> E --> F --> G
    
    style A fill:#e1f5ff
    style G fill:#fff3e0
```


## Applicabilité

Ce document est applicable lorsque le projet produit notamment :

* des fichiers téléchargeables ;
* des archives ;
* des rapports ;
* des sauvegardes ;
* des exports de données ;
* des paquets de livraison ;
* des publications ;
* des exports destinés à une autre application ;
* des exports destinés à une intelligence artificielle ;
* des contenus imprimables ;
* des copies destinées à l’archivage.

Un projet ne produisant aucun export peut marquer ce document :

```text
Statut : non applicable
```

## Cibles d’export

| Cible                     | Finalité                          | Exemple                              |
| ------------------------- | --------------------------------- | ------------------------------------ |
| Humain                    | lecture, consultation, impression | PDF, HTML, Markdown                  |
| Technique                 | traitement par un autre système   | JSON, XML, CSV                       |
| Développeur               | versionnement, débogage, reprise  | dépôt Git, archive source            |
| Sauvegarde                | restauration ou conservation      | ZIP, archive chiffrée                |
| Publication               | diffusion publique                | site statique, PDF public            |
| Migration                 | transfert vers un autre outil     | CSV, JSON, paquet de migration       |
| Intelligence artificielle | analyse ou assistance             | paquet documentaire, texte structuré |
| Réglementaire             | preuve ou conformité              | rapport, journal, export signé       |

Toutes les cibles ne sont pas obligatoires.

## Catalogue des exports

| Export     | Destinataire | Format   | Contenu principal | Statut                       |
| ---------- | ------------ | -------- | ----------------- | ---------------------------- |
| [Export 1] | [Public]     | [Format] | [Contenu]         | Actif / prévu / expérimental |
| [Export 2] | [Public]     | [Format] | [Contenu]         | Actif / prévu / expérimental |

## Fiche d’export

Chaque export important doit être décrit selon le modèle suivant.

### `[Nom de l’export]`

* **Identifiant :** `[identifiant stable]`
* **Finalité :** [raison de l’export]
* **Destinataire :** [utilisateur, système ou organisation]
* **Format :** [ZIP, PDF, JSON, CSV, autre]
* **Déclenchement :** [manuel, automatique, planifié, API]
* **Source d’autorité :** [données ou documents utilisés]
* **Caractère :** [complet / partiel / synthétique / technique]
* **Confidentialité :** [publique / interne / confidentielle / sensible]

### Contenu inclus

* [élément]
* [élément]

### Contenu exclu

* [élément]
* [élément]

### Transformations appliquées

* [normalisation]
* [conversion]
* [anonymisation]
* [compression]
* [tri]
* [mise en forme]

### Conditions de réussite

* [condition]
* [condition]

## Source d’autorité

Un export est généralement une copie ou une représentation dérivée.

Il ne fait pas autorité sauf décision explicite.

### Exemple

```text
Base de données active = source d’autorité
Export CSV              = copie destinée à la consultation ou à la migration
```

Si un export doit devenir une source d’autorité, cette responsabilité doit être définie clairement dans l’architecture et les modèles de données.

## Contenu inclus et exclu

Tout export doit préciser explicitement ce qu’il contient.

### Éléments potentiellement inclus

* données métier ;
* documents ;
* fichiers ;
* métadonnées ;
* historique ;
* configuration ;
* journaux ;
* pièces jointes ;
* images ;
* décisions ;
* documentation ;
* sources ;
* rapports.

### Éléments potentiellement exclus

* secrets ;
* mots de passe ;
* clés d’API ;
* jetons ;
* fichiers temporaires ;
* caches ;
* données personnelles non nécessaires ;
* journaux techniques sensibles ;
* données d’un autre utilisateur ;
* fichiers internes ;
* brouillons non validés.

## Transformations

Un export peut appliquer des transformations.

Exemples :

* conversion de format ;
* anonymisation ;
* pseudonymisation ;
* suppression de champs ;
* agrégation ;
* normalisation ;
* tri ;
* compression ;
* changement d’encodage ;
* génération d’un résumé ;
* adaptation linguistique.

Toute transformation importante doit être visible dans la spécification de l’export.

Une transformation ne doit pas être présentée comme une copie fidèle lorsqu’elle modifie le contenu.

## Formats

Le format doit être choisi selon :

* le destinataire ;
* la lisibilité ;
* la portabilité ;
* l’interopérabilité ;
* la pérennité ;
* la taille ;
* la sécurité ;
* la possibilité de réimporter ;
* les outils disponibles.

### Formats courants

| Format   | Usage principal                   | Limite fréquente               |
| -------- | --------------------------------- | ------------------------------ |
| CSV      | données tabulaires simples        | relations et types limités     |
| JSON     | échange structuré                 | moins lisible manuellement     |
| XML      | échange structuré et normé        | plus verbeux                   |
| PDF      | lecture et archivage              | difficile à réimporter         |
| Markdown | documentation lisible             | structure limitée              |
| HTML     | consultation web                  | dépendances éventuelles        |
| ZIP      | regroupement de fichiers          | contenu à documenter           |
| SQL      | sauvegarde ou migration           | dépendance au moteur           |
| YAML     | configuration ou données lisibles | ambiguïtés de typage possibles |

## Nommage

Les noms d’exports doivent être :

* explicites ;
* stables ;
* sans ambiguïté ;
* compatibles avec les systèmes ciblés ;
* cohérents avec la version ou la date lorsqu’elles sont utiles.

### Exemple

```text
nom-du-projet_export-utilisateurs_2026-07-11.csv
```

ou :

```text
nom-du-projet_v1.2.0_archive-complete.zip
```

Éviter :

```text
export_final_v2_bon.zip
```

## Versionnement

Un export structuré doit porter une version de format lorsqu’il peut être relu automatiquement.

### Exemple

```json
{
  "format_version": 1
}
```

La version doit être modifiée lors d’un changement incompatible.

Le changement de version du projet et le changement de version du format d’export ne sont pas nécessairement identiques.

## Reproductibilité

Certains exports doivent être reproductibles.

Cela signifie qu’une même source, une même configuration et une même version du générateur produisent un résultat équivalent.

Selon le besoin, la reproductibilité peut être :

* logique : mêmes données et même structure ;
* textuelle : même contenu texte ;
* octet par octet : fichier strictement identique.

### Éléments pouvant casser la reproductibilité

* horodatage courant ;
* ordre non stable ;
* identifiant aléatoire ;
* compression variable ;
* métadonnée système ;
* contenu externe ;
* modèle d’intelligence artificielle ;
* locale ;
* fuseau horaire.

Le niveau de reproductibilité attendu doit être décidé explicitement.

## Archives

Une archive doit préciser :

* les fichiers inclus ;
* la structure interne ;
* le format de compression ;
* le nommage ;
* les données exclues ;
* la présence d’un manifeste ;
* les règles d’intégrité ;
* le chiffrement éventuel ;
* le mot de passe ou la gestion de clé ;
* la procédure de restauration.

### Structure recommandée

```text
export/
├── README.md
├── MANIFEST.md
├── data/
├── documents/
└── metadata/
```

Cette structure reste facultative.

## Manifeste

Un export complexe peut contenir un manifeste.

Le manifeste peut indiquer :

* la version du format ;
* le nom du projet ;
* la version du projet ;
* la liste des fichiers ;
* les tailles ;
* les empreintes ;
* les dépendances ;
* les transformations ;
* les exclusions ;
* les avertissements.

Le manifeste ne doit pas contenir de secret.

## Intégrité

Selon la criticité, l’export peut utiliser :

* empreinte de fichier ;
* signature ;
* somme de contrôle ;
* manifeste ;
* contrôle de taille ;
* vérification après génération.

L’intégrité ne garantit pas à elle seule l’authenticité.

## Confidentialité

Avant génération, l’export doit être classé.

### Niveaux possibles

* public ;
* interne ;
* confidentiel ;
* sensible ;
* réglementé.

### Règles

* un export public ne doit contenir aucune donnée confidentielle ;
* les données personnelles doivent être minimisées ;
* les secrets doivent toujours être exclus ;
* les destinataires doivent être connus ;
* les transferts doivent respecter la politique de données ;
* un export sensible peut nécessiter chiffrement, journalisation ou expiration.

## Export de données personnelles

Lorsqu’un export répond à une demande d’accès ou de portabilité, il doit préciser :

* l’identité de la personne concernée ;
* les catégories de données incluses ;
* le format ;
* les données d’autres personnes exclues ;
* la méthode de transmission ;
* la durée de disponibilité ;
* les contrôles effectués.

Les obligations précises doivent être vérifiées selon le contexte juridique applicable.

## Export destiné à une intelligence artificielle

Un export destiné à une IA doit préciser :

* les données envoyées ;
* le fournisseur ;
* la destination ;
* la finalité ;
* le niveau de confidentialité ;
* les données exclues ;
* les transformations ;
* la durée de conservation connue ;
* la validation humaine attendue.

Une spécialisation peut être décrite dans un document distinct, par exemple `10_EXPORT_IA_0.md`, lorsque le projet utilise réellement cette fonction.

## Export Git

Un export destiné à Git doit privilégier :

* les formats texte ;
* l’ordre stable ;
* les différences lisibles ;
* l’absence de données sensibles ;
* l’absence de fichiers générés inutilement ;
* les règles de `.gitignore` ;
* les fins de ligne cohérentes.

Git ne doit pas être utilisé comme dépôt de secrets ou comme sauvegarde unique.

## Export de sauvegarde

Une sauvegarde n’est pas nécessairement un export utilisateur.

Elle doit préciser :

* le contenu sauvegardé ;
* la fréquence ;
* la rétention ;
* le chiffrement ;
* l’emplacement ;
* la restauration ;
* le test de restauration ;
* la responsabilité.

Un fichier de sauvegarde inutilisable ou jamais testé ne constitue pas une garantie de restauration.

## Export de migration

Un export de migration doit permettre autant que possible :

* d’identifier les données ;
* de préserver les relations ;
* de conserver les encodages ;
* de documenter les transformations ;
* de signaler les pertes ;
* de vérifier les volumes ;
* de tester le réimport.

Les données impossibles à migrer doivent être signalées avant l’opération.

## Gestion des erreurs

Un export peut produire :

* une réussite complète ;
* une réussite avec avertissements ;
* une réussite partielle ;
* un échec.

Ces états doivent être distingués.

### Une erreur doit indiquer

* l’export concerné ;
* l’étape ;
* les éléments affectés ;
* le caractère bloquant ;
* la cause connue ;
* la possibilité de recommencer ;
* le nettoyage effectué.

Un export partiel ne doit pas être présenté comme complet.

## Fichiers temporaires

Les fichiers temporaires doivent être :

* placés dans un emplacement prévu ;
* supprimés après réussite ou échec ;
* protégés selon la sensibilité des données ;
* exclus des sorties finales ;
* surveillés en cas d’interruption.

## Performance

Les exports volumineux peuvent nécessiter :

* traitement par lots ;
* streaming ;
* pagination ;
* compression ;
* limitation de mémoire ;
* reprise après interruption ;
* affichage de progression.

Les optimisations doivent rester proportionnées au besoin réel.

## Autorisations

Le projet doit préciser qui peut :

* générer un export ;
* consulter un export ;
* le télécharger ;
* le transmettre ;
* le supprimer ;
* générer un export contenant des données sensibles.

Une simple connaissance de l’URL ne doit pas constituer une autorisation suffisante pour un export confidentiel.

## Conservation

Les exports ne doivent pas être conservés indéfiniment sans nécessité.

| Type d’export | Durée   | Suppression automatique | Justification |
| ------------- | ------- | ----------------------: | ------------- |
| [Export]      | [Durée] |               Oui / Non | [Raison]      |

Un export contenant des données sensibles doit avoir une durée de vie limitée lorsque cela est possible.

## Traçabilité

Selon le contexte, le projet peut enregistrer :

* qui a généré l’export ;
* quand ;
* quel type ;
* quelles données ;
* quel destinataire ;
* quel résultat ;
* quelle version ;
* quelle empreinte.

La journalisation ne doit pas elle-même exposer le contenu sensible.

## Invariants

### X1 — Sources intactes

Un export ne modifie pas les données ou documents d’origine.

### X2 — Contenu défini

Chaque export possède une liste identifiable d’éléments inclus et exclus.

### X3 — Secrets exclus

Aucun secret ne doit apparaître dans un export non spécifiquement conçu et protégé pour cela.

### X4 — Transformations visibles

Toute transformation importante est documentée.

### X5 — Résultat partiel signalé

Un export incomplet ne doit pas être présenté comme une réussite complète.

### X6 — Format identifiable

Le format et, si nécessaire, sa version sont connus.

### X7 — Confidentialité respectée

Le contenu, le destinataire et le mode de transmission respectent la classification de l’export.

### X8 — Source d’autorité préservée

L’export ne devient pas implicitement la source principale.

### X9 — Erreurs visibles

Une erreur d’export ne doit pas être masquée.

### X10 — Reproductibilité déclarée

Le projet ne promet pas un niveau de reproductibilité supérieur à celui réellement garanti.

### X11 — Fichiers temporaires maîtrisés

Les fichiers temporaires ne doivent pas rester accessibles ou exposés sans nécessité.

### X12 — Export lisible sans dépendance inutile

Lorsque cela est prévu, le destinataire doit pouvoir lire l’export sans outil propriétaire imposé.

## Exemple

Un projet propose un export CSV des utilisateurs.

L’export contient :

* l’identifiant public ;
* le nom ;
* l’adresse électronique ;
* le statut ;
* la date de création.

Il exclut :

* le mot de passe ;
* les jetons ;
* les journaux ;
* les notes internes ;
* les données d’autres modules.

Le fichier utilise UTF-8, une ligne d’en-tête stable et un nom explicite.

L’export est une copie destinée à l’administration. La base de données reste la source d’autorité.

## Contre-exemple

Un bouton « Télécharger mes données » produit une archive contenant :

* la base complète ;
* les données d’autres utilisateurs ;
* les mots de passe hachés ;
* les clés d’API ;
* des journaux internes ;
* des fichiers temporaires.

Aucune documentation n’indique le contenu de l’archive.

Cet export viole notamment les invariants X2, X3 et X7.

## Cas limites

### Aucune donnée

Un export vide peut être valide s’il contient :

* la structure attendue ;
* les en-têtes nécessaires ;
* une indication explicite d’absence de données.

### Donnée supprimée pendant l’export

Le projet doit définir s’il :

* travaille sur un instantané ;
* verrouille les données ;
* accepte une cohérence partielle ;
* recommence l’opération.

### Export trop volumineux

Le projet peut :

* fractionner ;
* compresser ;
* traiter en arrière-plan dans son propre système ;
* fournir plusieurs fichiers ;
* appliquer une limite documentée.

### Format non pris en charge

L’export doit être refusé clairement plutôt que produit dans un format approximatif non annoncé.

### Interruption

Le projet doit éviter de laisser un fichier final présenté comme valide lorsqu’il est incomplet.

### Données mixtes

Un export contenant des données publiques et sensibles doit appliquer le niveau de protection le plus élevé ou séparer les contenus.

## Critères d’acceptation

Le système d’export est suffisamment défini lorsque :

* les exports utiles sont identifiés ;
* leur finalité est connue ;
* leurs destinataires sont définis ;
* les formats sont choisis ;
* les données incluses et exclues sont documentées ;
* les transformations sont visibles ;
* la confidentialité est évaluée ;
* les erreurs et résultats partiels sont distingués ;
* les règles de nommage sont définies ;
* la version de format est prévue si nécessaire ;
* le niveau de reproductibilité est connu ;
* les fichiers temporaires sont maîtrisés ;
* les critères de validation sont vérifiables.

## Questions de contrôle

1. Pourquoi cet export existe-t-il ?
2. Qui en est le destinataire ?
3. Quelles données contient-il ?
4. Quelles données exclut-il ?
5. Quelle est sa source d’autorité ?
6. Quelles transformations sont appliquées ?
7. Le résultat est-il complet ou partiel ?
8. Quel format est utilisé ?
9. Ce format est-il ouvert et pérenne ?
10. Une version de format est-elle nécessaire ?
11. L’export contient-il des données personnelles ?
12. Peut-il contenir un secret ?
13. Comment est-il transmis ?
14. Combien de temps est-il conservé ?
15. Qui peut le générer ?
16. Qui peut le consulter ?
17. Que se passe-t-il en cas d’erreur ?
18. Les fichiers temporaires sont-ils supprimés ?
19. Le niveau de reproductibilité est-il clairement défini ?
20. Le destinataire peut-il réellement utiliser le résultat ?

## Références

* `01_CONSTITUTION_0.md`
* `03_RESULTAT_ATTENDU_0.md`
* `04_ARCHITECTURE_0.md`
* `05_MODELES_DE_DONNEES_0.md`
* `10_EXPORT_IA_0.md`
* `12_SECURITY_0.md`
* `15_TESTS_0.md`
* `16_QUALITY_GATE_0.md`
* `18_INTERFACES_0.md`
* `21_ANTI_PATTERNS.md`
* `25_PARKING_0.md`
* `32_CHARTE_DONNEES_0.md`

<!-- Règles universelles des exports, archives, sauvegardes et paquets produits par le projet. -->
