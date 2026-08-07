# 26_GLOSSAIRE

> Statut : modèle universel à adapter · Source d’autorité : **vocabulaire officiel du projet**

## Objectif

Fixer le sens des mots importants utilisés dans le projet afin que les personnes,
les équipes, les partenaires et les outils parlent de la même chose.

Un glossaire utile évite :

- qu’un même mot désigne plusieurs réalités ;
- que plusieurs mots désignent la même réalité sans raison ;
- que des décisions reposent sur des interprétations différentes ;
- que les documents se contredisent à cause du vocabulaire ;
- que les nouveaux participants doivent deviner le sens des termes ;
- que les outils automatisés ou les intelligences artificielles interprètent mal
  les contenus.

Le glossaire ne remplace pas les documents spécialisés. Il donne une définition
courte et commune, puis renvoie vers la source d’autorité lorsque davantage de
précisions sont nécessaires.

---

## 1. Règles d’utilisation

### 1.1 Un terme, un sens principal

Chaque terme important reçoit une définition principale valable dans l’ensemble
du projet.

Lorsqu’un même mot possède plusieurs sens légitimes, ils doivent être distingués
explicitement, par exemple :

- **version documentaire** ;
- **version logicielle** ;
- **version contractuelle**.

### 1.2 Une définition n’est pas une décision cachée

Le glossaire explique ce qu’un mot signifie. Il ne doit pas servir à introduire
silencieusement une nouvelle règle, une obligation ou un choix d’architecture.

Toute décision structurante doit être enregistrée dans le document approprié,
notamment `19_ARCHITECTURE_DECISIONS_0.md`.

### 1.3 Les termes officiels priment

Lorsqu’un terme est défini dans une loi, un contrat, une norme, une licence ou un
référentiel externe applicable, la définition officielle doit être citée ou
résumée fidèlement.

En cas de conflit, le texte juridiquement ou contractuellement applicable prime
sur le présent glossaire.

### 1.4 Les synonymes sont contrôlés

Un synonyme peut être accepté pour faciliter la lecture, mais le terme officiel
doit être indiqué.

Exemple :

> **Utilisateur final** — terme officiel. « Usager » peut être utilisé dans les
> textes destinés au public lorsqu’il est plus naturel.

### 1.5 Les termes obsolètes restent traçables

Lorsqu’un terme est remplacé :

- il ne doit plus être employé dans les nouveaux documents ;
- son ancienne définition peut être conservée avec le statut **obsolète** ;
- le nouveau terme doit être indiqué ;
- la date ou la décision de remplacement doit être référencée si utile.

---

## 2. Statuts possibles d’un terme

| Statut | Signification |
|---|---|
| Proposé | Définition en cours de discussion |
| Officiel | Définition validée et applicable |
| Spécialisé | Terme valable uniquement dans un domaine ou composant précis |
| Externe | Définition imposée par une source externe |
| Toléré | Synonyme accepté mais non privilégié |
| Ambigu | Terme à éviter tant que son sens n’est pas précisé |
| Obsolète | Ancien terme conservé pour comprendre l’historique |
| Interdit | Terme à ne plus utiliser car trompeur, discriminant ou juridiquement risqué |

---

## 3. Vocabulaire fondamental du projet

### Besoin

Écart constaté entre une situation actuelle et une situation souhaitée, justifiant
une action ou un projet.

### Problème

Difficulté concrète, observable ou démontrable que le projet cherche à résoudre.
Un problème n’est pas nécessairement identique au besoin : plusieurs problèmes
peuvent contribuer au même besoin.

### Opportunité

Possibilité d’obtenir un bénéfice, d’améliorer une situation ou de créer une
nouvelle valeur, même en l’absence de problème immédiat.

### Finalité

Raison profonde pour laquelle le projet existe. Elle répond à la question :
« Pourquoi ce projet mérite-t-il d’être réalisé ? »

### Vision

Description claire et mobilisatrice de la situation souhaitée à long terme.

### Objectif

Résultat précis recherché. Un objectif doit pouvoir être compris, suivi et, dans
la mesure du possible, vérifié.

### Résultat attendu

État, effet ou livrable que le projet doit produire. Il est décrit dans
`03_RESULTAT_ATTENDU_0.md`.

### Périmètre

Ensemble de ce qui est inclus dans le projet.

### Hors périmètre

Éléments explicitement exclus du projet ou d’une étape donnée.

### Contrainte

Condition imposée au projet et difficilement négociable : droit applicable,
budget maximal, délai, technologie obligatoire, accessibilité, sécurité,
ressource disponible ou engagement contractuel.

### Hypothèse

Élément considéré comme vrai pour avancer, mais qui n’est pas encore totalement
confirmé.

### Préférence

Choix souhaité mais non obligatoire, susceptible d’être remplacé si une solution
plus adaptée apparaît.

### Principe

Règle générale guidant les choix et les comportements du projet.

### Invariant

Propriété qui doit rester vraie quelles que soient les évolutions du projet.

### Critère

Condition utilisée pour évaluer, comparer, accepter ou refuser une option, un
livrable ou une étape.

### Indicateur

Information quantitative ou qualitative utilisée pour suivre une évolution ou
éclairer une décision.

### Valeur

Bénéfice réel créé pour une personne, une organisation, un territoire, un public
ou un écosystème.

---

## 4. Personnes, rôles et responsabilités

### Partie prenante

Personne, groupe ou organisation qui influence le projet, en subit les effets ou
possède un intérêt légitime dans son résultat.

### Porteur du projet

Personne ou organisation qui soutient la finalité du projet et assume sa
responsabilité générale.

### Responsable

Personne chargée de faire réaliser une action ou de garantir qu’un résultat est
obtenu.

### Réalisateur

Personne ou équipe qui exécute concrètement une tâche.

### Décideur

Personne ou instance disposant de l’autorité nécessaire pour trancher une
question déterminée.

### Validateur

Personne ou instance autorisée à confirmer qu’un élément respecte les critères
attendus.

### Contributeur

Personne qui apporte du contenu, du travail, une expertise, une ressource ou une
amélioration au projet.

### Mainteneur

Personne ou équipe responsable de la continuité, des corrections et des
évolutions d’un produit ou d’une ressource après sa création.

### Utilisateur

Personne qui emploie le produit, le service, le document ou le système produit
par le projet.

### Utilisateur final

Personne qui bénéficie directement du résultat dans sa situation réelle, sans
nécessairement participer à sa conception ou à son administration.

### Bénéficiaire

Personne, groupe, organisation ou territoire auquel le projet apporte une valeur
ou un effet positif attendu.

### Personne concernée

Personne dont les droits, les données, les conditions de vie, le travail ou les
intérêts peuvent être affectés par le projet.

### Référent

Personne identifiée comme point de contact ou source de compétence pour un sujet
précis.

### Administrateur

Personne disposant de droits étendus de configuration, de gestion ou de contrôle
d’un système ou d’un service.

### Fournisseur

Organisation ou personne externe fournissant un produit, un service, une
infrastructure, une donnée ou une compétence.

### Partenaire

Organisation ou personne externe collaborant à la réalisation d’un objectif
commun, au-delà d’une simple relation client-fournisseur.

### Autorité

Personne ou organisme possédant un pouvoir légal, contractuel, hiérarchique ou
organisationnel sur une question déterminée.

### Redevabilité

Obligation d’expliquer, de justifier et d’assumer les conséquences d’une action
ou d’une décision.

---

## 5. Décisions et gouvernance

### Gouvernance

Ensemble des règles, rôles et mécanismes permettant de décider, contrôler,
orienter et rendre des comptes dans le projet.

### Décision

Choix explicite entre plusieurs possibilités, pris par une personne ou une
instance compétente.

### Décision structurante

Décision ayant des conséquences durables sur l’organisation, l’architecture, le
budget, les droits, les données, les dépendances ou la trajectoire du projet.
Elle doit généralement être enregistrée dans une ADR.

### ADR

**Architecture Decision Record** ou **enregistrement d’une décision
structurante**. Document court qui conserve le contexte, les options, la décision,
les raisons et les conséquences.

### Arbitrage

Décision prise lorsqu’au moins deux objectifs, contraintes ou intérêts sont en
tension.

### Consensus

Accord suffisamment partagé pour avancer, sans exiger nécessairement une
adhésion parfaite de toutes les personnes.

### Consultation

Processus par lequel l’avis de personnes concernées est demandé avant une
décision. Consulter ne signifie pas automatiquement déléguer la décision.

### Validation

Acte formel confirmant qu’un élément respecte les critères et peut passer à
l’étape suivante.

### Approbation

Accord explicite donné par une autorité compétente. Selon le contexte, elle peut
être distincte de la validation technique ou qualité.

### Dérogation

Autorisation explicite et limitée de ne pas respecter temporairement une règle
normalement applicable.

### Réserve

Condition, doute ou correction restant à traiter malgré une acceptation
provisoire ou partielle.

### Escalade

Transmission d’une question à un niveau d’autorité ou d’expertise supérieur
lorsque le niveau actuel ne peut pas décider correctement.

### Droit de veto

Pouvoir explicite de bloquer une décision dans un domaine précis. Il doit être
limité, documenté et associé à une responsabilité claire.

### Conflit d’intérêts

Situation dans laquelle un intérêt personnel, financier, professionnel ou
relationnel peut influencer ou sembler influencer une décision.

### Traçabilité décisionnelle

Capacité à retrouver qui a décidé quoi, quand, sur quelle base et avec quelles
conséquences.

---

## 6. Planification et réalisation

### Roadmap

Représentation de la trajectoire prévue du projet : étapes, résultats,
dépendances, priorités et critères de passage. Voir `24_ROADMAP_0.md`.

### Phase

Grande période cohérente du projet regroupant plusieurs activités ou résultats.

### Étape

Partie identifiable d’une phase ou du projet, avec un début, une fin ou un
critère de passage.

### Jalon

Point de contrôle significatif marquant un événement, une décision ou
l’achèvement d’un résultat important.

### Tâche

Action concrète à réaliser, assignable et vérifiable.

### Action

Intervention précise décidée pour produire un effet. Une action peut être plus
courte ou moins formalisée qu’une tâche planifiée.

### Lot de travail

Ensemble cohérent de tâches confiées à une personne ou une équipe.

### Priorité

Niveau relatif d’importance ou d’urgence attribué à un élément.

### Urgence

Nécessité d’agir dans un délai court pour éviter un préjudice ou saisir une
opportunité.

### Importance

Valeur ou conséquence réelle d’un élément, indépendamment de son urgence.

### Dépendance

Élément nécessaire à la réalisation d’un autre élément.

### Blocage

Obstacle empêchant réellement la poursuite d’une tâche ou d’une étape.

### Capacité

Quantité réaliste de travail qu’une personne, une équipe ou un système peut
absorber pendant une période donnée.

### Charge

Volume de travail demandé ou prévu.

### Ressource

Moyen nécessaire au projet : temps, compétence, argent, outil, donnée, matériel,
lieu, énergie ou disponibilité humaine.

### Livrable

Résultat concret remis, publié ou mis à disposition : document, service, produit,
jeu de données, événement, logiciel, décision, prototype ou formation.

### Prototype

Réalisation limitée destinée à apprendre, tester ou démontrer une idée avant un
engagement complet.

### Preuve de concept

Expérimentation visant à vérifier qu’un principe ou une solution est réalisable,
sans constituer nécessairement un produit utilisable.

### MVP

**Minimum Viable Product** : version minimale permettant de vérifier une
hypothèse de valeur auprès d’utilisateurs réels. Un MVP n’est ni une excuse pour
livrer un produit dangereux, ni la version finale du projet.

### Version cible

État complet ou souhaité vers lequel le projet tend, indépendamment des versions
intermédiaires.

### Itération

Cycle court de réalisation, observation, apprentissage et amélioration.

### Expérimentation

Action limitée et encadrée destinée à réduire une incertitude.

### Parking

Espace temporaire contenant des idées ou questions différées qui méritent une
réévaluation. Voir `25_PARKING_0.md`.

### Dette

Coût futur créé par une simplification, un report ou une solution imparfaite.
Elle peut être technique, documentaire, organisationnelle, juridique ou humaine.

---

## 7. Documentation et information

### Document

Contenu structuré conservant une information, une instruction, une décision ou
une preuve, quel que soit son format.

### Documentation

Ensemble organisé des documents nécessaires pour comprendre, réaliser, utiliser,
maintenir ou contrôler le projet.

### Source d’autorité

Document, système ou personne reconnu comme référence officielle pour une
information déterminée.

### Source originale

Contenu dans sa forme d’origine, avant adaptation, résumé, conversion ou
interprétation.

### Source secondaire

Contenu fondé sur une ou plusieurs sources originales, mais qui les résume, les
analyse ou les reformule.

### Fait

Information vérifiable présentée sans la confondre avec une hypothèse, une
préférence ou une interprétation.

### Observation

Élément constaté à un moment donné selon une méthode identifiable.

### Interprétation

Sens attribué à un fait, une observation ou un ensemble d’informations.

### Proposition

Option soumise à discussion ou validation, qui ne constitue pas encore une
décision.

### Brouillon

Version de travail non validée et susceptible d’être modifiée.

### Modèle

Document ou structure réutilisable contenant des sections, exemples ou règles à
adapter à un projet concret.

### Exemple

Cas concret illustrant l’utilisation d’une méthode ou d’un modèle. Un exemple ne
fait pas automatiquement autorité pour tous les projets.

### Inventaire

Liste de ce qui existe réellement dans un périmètre déterminé.

### Structure

Organisation logique ou physique des éléments d’un projet.

### Index

Point d’entrée permettant de localiser rapidement les contenus et leurs liens.

### Registre

Liste structurée et tenue à jour d’éléments nécessitant un suivi : décisions,
risques, incidents, changements, traitements, fournisseurs ou validations.

### Métadonnée

Information décrivant une autre information : titre, auteur, date, statut,
version, format, propriétaire ou classification.

### Version documentaire

État identifié d’un document à un moment donné.

### Statut documentaire

Niveau de maturité ou de validation d’un document : brouillon, à vérifier,
validé, publié, obsolète ou archivé.

### Historique

Ensemble des états, changements et événements passés conservés pour comprendre
l’évolution du projet.

### Archive

Contenu conservé pour mémoire, preuve ou obligation, mais qui n’est plus actif.

### Changelog

Journal synthétique des changements significatifs apportés à un produit, une
version ou un ensemble documentaire.

### Journal ou log

Suite chronologique d’événements enregistrés automatiquement ou manuellement.

### Timeline

Représentation chronologique des événements importants du projet.

### Information sensible

Information dont la divulgation, l’altération ou la perte pourrait causer un
préjudice à une personne, une organisation ou au projet.

### Information confidentielle

Information dont l’accès est limité par une règle, un accord, un contrat ou une
obligation légale.

---

## 8. Architecture, interfaces et technique

### Architecture

Organisation globale des composants, responsabilités, flux, dépendances et
frontières d’un projet ou d’un système.

### Composant

Partie identifiable du projet possédant une responsabilité ou une fonction
précise.

### Module

Composant relativement autonome regroupant des fonctions liées.

### Extension

Élément optionnel ajoutant une capacité sans modifier la responsabilité centrale
du système.

### Plugin

Extension technique conçue pour être ajoutée ou retirée selon une interface
définie.

### Interface

Frontière ou moyen d’échange entre deux personnes, équipes, documents, systèmes,
services, composants ou organisations. Voir `18_INTERFACES_0.md`.

### API

Interface permettant à des logiciels ou services d’échanger selon des règles
définies.

### Entrée

Information, ressource ou événement reçu par un processus ou un composant.

### Sortie

Information, résultat ou événement produit par un processus ou un composant.

### Flux

Circulation d’informations, de décisions, de ressources ou de matières entre
des étapes ou composants.

### Contrat d’interface

Description explicite de ce qu’une interface accepte, produit et garantit,
ainsi que des erreurs possibles.

### Compatibilité

Capacité de plusieurs versions, systèmes ou composants à fonctionner ensemble.

### Interopérabilité

Capacité de systèmes ou organisations différents à échanger et utiliser
correctement des informations ou services.

### Dépendance technique

Logiciel, service, bibliothèque, infrastructure ou matériel nécessaire au
fonctionnement d’un composant.

### Environnement

Contexte matériel, logiciel, organisationnel ou opérationnel dans lequel un
élément fonctionne.

### Configuration

Ensemble des paramètres modifiant le comportement d’un système sans modifier son
code ou sa structure fondamentale.

### Migration

Passage organisé d’un état, système, format ou fournisseur vers un autre.

### Réversibilité

Capacité à revenir à un état antérieur ou à quitter une solution sans perte
inacceptable.

### Portabilité

Capacité d’un contenu ou système à être déplacé vers un autre environnement avec
un effort raisonnable.

### Dette technique

Coût futur résultant d’un choix technique incomplet, temporaire ou difficile à
maintenir.

### Code source

Instructions lisibles et modifiables permettant de produire ou faire fonctionner
un logiciel.

### Code généré

Code produit automatiquement par un outil, un modèle, un générateur ou une IA.
Il reste soumis aux mêmes contrôles que le code écrit manuellement.

---

## 9. Données

### Donnée

Représentation d’un fait, d’une mesure, d’un événement, d’une caractéristique ou
d’une information exploitable.

### Jeu de données

Ensemble structuré de données regroupées pour un usage déterminé.

### Donnée personnelle

Information se rapportant à une personne physique identifiée ou identifiable,
selon le droit applicable.

### Donnée sensible

Donnée exigeant une protection renforcée en raison de sa nature, de son contexte
ou des conséquences possibles de son utilisation.

### Donnée publique

Donnée légalement et effectivement accessible au public. « Accessible » ne
signifie pas automatiquement « librement réutilisable ».

### Donnée interne

Donnée destinée à l’usage d’une organisation ou d’une équipe sans publication
publique.

### Donnée dérivée

Donnée calculée, transformée ou inférée à partir d’autres données.

### Donnée synthétique

Donnée créée artificiellement pour reproduire certaines propriétés d’un jeu de
données sans correspondre directement à une observation réelle.

### Propriétaire de donnée

Rôle organisationnel responsable des règles d’usage, de qualité et d’accès d’un
ensemble de données. Ce terme ne préjuge pas d’un droit de propriété juridique.

### Responsable de traitement

Notion juridique désignant l’entité qui détermine les finalités et les moyens
d’un traitement de données personnelles.

### Sous-traitant

Notion juridique désignant l’entité qui traite des données personnelles pour le
compte du responsable de traitement.

### Traitement

Toute opération réalisée sur des données : collecte, consultation, stockage,
modification, transmission, analyse, suppression ou archivage.

### Finalité du traitement

But déterminé, explicite et légitime pour lequel des données sont utilisées.

### Minimisation

Principe consistant à ne collecter et conserver que les données nécessaires à
la finalité définie.

### Base légale

Fondement juridique autorisant un traitement ou une action réglementée.

### Consentement

Manifestation libre, spécifique, éclairée et univoque de l’accord d’une personne,
lorsqu’il constitue une base légale valable.

### Conservation

Durée et conditions pendant lesquelles une donnée est gardée.

### Suppression

Action rendant une donnée indisponible selon les exigences définies. Une simple
mise à la corbeille ou désactivation ne constitue pas toujours une suppression
effective.

### Anonymisation

Transformation irréversible empêchant raisonnablement d’identifier une personne.

### Pseudonymisation

Remplacement des identifiants directs par d’autres valeurs, sans supprimer toute
possibilité de réidentification.

### Qualité des données

Degré auquel les données sont exactes, complètes, cohérentes, actuelles,
traçables et adaptées à leur usage.

### Provenance

Origine d’une donnée et historique des transformations qu’elle a subies.

### Intégrité

Garantie qu’une donnée ou un contenu n’a pas été modifié de manière non autorisée
ou accidentelle.

---

## 10. Qualité, validation et tests

### Qualité

Capacité d’un résultat à répondre durablement aux besoins, critères et
obligations applicables.

### Assurance qualité

Organisation des méthodes, responsabilités et contrôles destinés à prévenir les
défauts et à démontrer la qualité.

### Contrôle qualité

Vérification concrète d’un résultat par rapport à des critères définis.

### Quality gate ou porte qualité

Point de passage formel exigeant que des critères soient satisfaits avant de
poursuivre. Voir `16_QUALITY_GATE_0.md`.

### Critère d’acceptation

Condition observable permettant de confirmer qu’un résultat est acceptable.

### Définition de terminé

Ensemble minimal de conditions permettant de considérer une tâche, une étape ou
un livrable comme réellement terminé.

### Test

Action organisée visant à vérifier un comportement, une propriété, une
hypothèse ou un résultat.

### Cas de test

Situation précise, avec conditions initiales, action, résultat attendu et
résultat observé.

### Test de non-régression

Test destiné à vérifier qu’une modification n’a pas réintroduit un défaut déjà
corrigé ou cassé un comportement existant.

### Test utilisateur

Évaluation d’un produit, service ou contenu par des personnes représentatives de
ses utilisateurs réels.

### Recette

Processus formel par lequel un commanditaire ou un utilisateur autorisé vérifie
et accepte un livrable.

### Preuve

Élément vérifiable démontrant qu’une action a été réalisée ou qu’un critère est
respecté.

### Conformité

Respect d’une règle, norme, obligation, décision ou exigence applicable.

### Non-conformité

Écart constaté entre un résultat et une exigence applicable.

### Anomalie

Comportement ou résultat inattendu qui mérite une analyse.

### Défaut

Écart confirmé empêchant ou dégradant le fonctionnement ou la qualité attendue.

### Incident

Événement ayant perturbé ou pouvant perturber le fonctionnement, la sécurité,
les droits ou la qualité du projet.

### Problème racine

Cause profonde expliquant un ou plusieurs incidents ou défauts.

### Correction

Modification destinée à supprimer un défaut identifié.

### Action corrective

Action supprimant la cause d’une non-conformité constatée.

### Action préventive

Action réduisant la probabilité qu’un problème anticipé se produise.

---

## 11. Risques, sécurité et continuité

### Risque

Effet possible de l’incertitude sur les objectifs du projet, positif ou négatif.
Dans l’usage courant du projet, le terme désigne surtout une conséquence négative
possible.

### Menace

Cause potentielle d’un incident ou d’un dommage.

### Vulnérabilité

Faiblesse susceptible d’être exploitée par une menace ou de provoquer un défaut.

### Probabilité

Estimation de la chance qu’un événement se produise.

### Impact

Importance des conséquences si l’événement se produit.

### Criticité

Niveau résultant de la combinaison de la probabilité, de l’impact et parfois de
la détectabilité ou de l’exposition.

### Mesure de réduction

Action destinée à diminuer la probabilité ou l’impact d’un risque.

### Risque résiduel

Part du risque qui reste après application des mesures de réduction.

### Acceptation du risque

Décision explicite de poursuivre malgré un risque identifié et compris.

### Sécurité

Protection des personnes, informations, systèmes, biens et activités contre les
dommages, accès ou modifications non autorisés.

### Confidentialité

Garantie que seules les personnes autorisées peuvent accéder à une information.

### Disponibilité

Capacité d’un service, d’une ressource ou d’une information à être accessible
lorsqu’elle est nécessaire.

### Authentification

Processus vérifiant l’identité déclarée d’une personne ou d’un système.

### Autorisation

Décision déterminant ce qu’une identité authentifiée a le droit de faire.

### Moindre privilège

Principe consistant à n’accorder que les droits strictement nécessaires, pour la
durée nécessaire.

### Sauvegarde

Copie destinée à restaurer des données ou un système après une perte ou une
altération.

### Restauration

Action de remettre des données, un service ou un système dans un état utilisable
à partir d’une sauvegarde ou d’un mécanisme de récupération.

### Continuité

Capacité à maintenir les activités essentielles pendant une perturbation.

### Reprise

Capacité à rétablir les activités après une interruption.

### Plan de repli

Solution alternative prévue lorsque la solution principale échoue ou devient
indisponible.

### Plan de cessation

Organisation de l’arrêt d’un service, d’une activité ou d’un projet en protégeant
les personnes, données, droits et obligations. Voir `39_PLAN_DE_CESSATION_0.md`.

### Action irréversible

Action qui ne peut pas être annulée ou dont l’annulation entraînerait un coût ou
un risque disproportionné.

---

## 12. Droit, éthique et droits des personnes

### Droit applicable

Ensemble des règles juridiques réellement applicables au projet selon le pays,
le secteur, les personnes concernées et les activités réalisées.

### Obligation légale

Exigence imposée par une loi, un règlement ou une décision d’autorité.

### Obligation contractuelle

Engagement résultant d’un contrat ou d’un accord valable.

### Licence

Autorisation définissant les conditions d’utilisation, de modification, de
reproduction ou de diffusion d’un contenu, logiciel, jeu de données ou œuvre.

### Propriété intellectuelle

Ensemble de droits portant notamment sur les œuvres, logiciels, marques,
brevets, dessins, modèles et bases de données.

### Attribution

Mention de l’auteur, de la source ou du titulaire requise par une licence, une
règle ou une pratique éthique.

### Transparence

Capacité à comprendre les objectifs, règles, acteurs, décisions et conséquences
d’un projet dans une mesure adaptée au contexte.

### Loyauté

Principe consistant à ne pas tromper, manipuler ou exploiter indûment les
personnes concernées.

### Équité

Recherche d’un traitement juste tenant compte des situations et des effets réels,
qui ne signifie pas toujours appliquer exactement la même règle à tous.

### Inclusion

Démarche visant à permettre la participation et l’accès effectifs de personnes
aux situations, capacités et besoins différents.

### Accessibilité

Capacité d’un environnement, contenu, produit ou service à être utilisé par le
plus grand nombre, notamment par les personnes en situation de handicap.

### Discrimination

Traitement défavorable fondé directement ou indirectement sur un critère protégé
ou injustifié.

### Préjudice

Dommage matériel, financier, physique, moral, social, environnemental ou
professionnel subi par une personne ou une organisation.

### Réclamation

Expression formelle d’une insatisfaction ou demande de correction par une
personne concernée.

### Recours

Moyen permettant de contester une décision ou d’obtenir un réexamen, une
correction ou une réparation.

### Modération

Application de règles destinées à gérer les contenus, comportements ou échanges
dans un espace. Voir `36_MODERATION_0.md`.

### Contenu sensible

Contenu pouvant causer un préjudice, nécessiter une protection particulière ou
exiger une contextualisation. Voir `37_CONTENUS_SENSIBLES_0.md`.

---

## 13. Intelligence artificielle et automatisation

### Intelligence artificielle

Système capable de produire des résultats tels que prédictions, recommandations,
classements, analyses, décisions assistées ou contenus à partir de données et de
modèles.

### IA générative

Système produisant du texte, des images, du son, du code ou d’autres contenus à
partir d’instructions et de données apprises.

### Modèle

Dans le contexte de l’IA, système mathématique entraîné pour produire des sorties
à partir d’entrées. Ne pas confondre avec un modèle documentaire.

### Prompt

Instruction ou ensemble d’informations fourni à un système d’IA pour orienter sa
réponse.

### Sortie IA

Contenu, analyse, recommandation ou action produit par un système d’IA.

### Hallucination

Résultat produit avec assurance apparente mais faux, inventé, incohérent ou non
fondé sur les sources disponibles.

### Biais

Tendance systématique d’un système, d’une méthode ou d’un jeu de données à
favoriser certaines erreurs, perspectives ou populations.

### Supervision humaine

Intervention humaine organisée permettant de contrôler, corriger, refuser ou
arrêter l’usage d’un système automatisé.

### Validation humaine

Confirmation explicite par une personne compétente qu’un résultat assisté par IA
peut être utilisé ou publié.

### Agent IA

Système capable d’enchaîner des actions, d’utiliser des outils ou de poursuivre
un objectif avec un certain degré d’autonomie.

### Automatisation

Exécution d’une action ou d’un processus par un système sans intervention humaine
à chaque occurrence.

### Décision automatisée

Décision prise principalement ou entièrement par un système automatique. Elle
peut être soumise à des obligations juridiques renforcées.

### Aide à la décision

Outil fournissant des informations, simulations ou recommandations sans retirer
la responsabilité au décideur humain.

### Traçabilité IA

Capacité à retrouver l’outil, la version, l’usage, les données ou instructions
pertinentes, la sortie produite et la validation humaine associée.

### Donnée d’entraînement

Donnée utilisée pour apprendre ou ajuster le comportement d’un modèle.

### RAG

**Retrieval-Augmented Generation** : méthode dans laquelle une IA utilise des
sources retrouvées au moment de répondre afin d’améliorer l’ancrage factuel.

### Human in the loop

Organisation dans laquelle une intervention humaine est intégrée à une étape
critique d’un processus automatisé.

### Human on the loop

Organisation dans laquelle une personne supervise un système automatisé et peut
intervenir ou l’arrêter.

### Usage à haut risque

Usage d’IA susceptible d’avoir des conséquences importantes sur les droits, la
sécurité, les ressources ou les opportunités d’une personne. La qualification
juridique exacte dépend du droit applicable.

---

## 14. Publication, exploitation et fin de vie

### Publication

Mise à disposition d’un contenu ou résultat auprès d’un public déterminé ou du
public général.

### Diffusion

Transmission organisée d’une information ou d’un contenu à des destinataires.

### Mise en service

Passage d’un produit, service ou système à un usage réel.

### Déploiement

Installation ou mise à disposition d’une version dans un environnement donné.

### Exploitation

Période pendant laquelle un résultat est utilisé, maintenu et surveillé en
conditions réelles.

### Maintenance

Actions destinées à corriger, préserver ou améliorer un produit, service,
document ou système après sa mise en service.

### Support

Assistance fournie aux utilisateurs ou exploitants pour comprendre, utiliser ou
résoudre des problèmes.

### Niveau de service

Engagement ou objectif concernant la disponibilité, les délais, la qualité ou la
prise en charge d’un service.

### Obsolescence

État d’un élément devenu inadapté, non maintenu, incompatible ou remplacé.

### Dépréciation

Annonce qu’un élément reste temporairement utilisable mais ne doit plus être
choisi pour de nouveaux usages et sera retiré ultérieurement.

### Retrait

Suppression organisée d’une fonction, d’un contenu, d’un produit ou d’un service.

### Fin de vie

Moment à partir duquel un produit, une version ou un service n’est plus maintenu
ou exploité.

### Clôture

Acte formel marquant la fin d’un projet ou d’une phase après vérification des
livrables, responsabilités, archives, obligations et enseignements.

### Retour d’expérience

Analyse structurée de ce qui a fonctionné, échoué ou été appris afin d’améliorer
les actions futures.

---

## 15. Termes à définir localement

Chaque projet doit compléter le glossaire avec son propre vocabulaire métier.

| Terme | Définition officielle | Statut | Source d’autorité | Synonymes tolérés | Termes à éviter |
|---|---|---|---|---|---|
| À compléter |  | Proposé |  |  |  |

Les catégories suivantes méritent une attention particulière :

- nom officiel du projet ;
- noms des produits, services et versions ;
- rôles et instances internes ;
- vocabulaire métier ;
- publics et bénéficiaires ;
- statuts de dossiers, tâches ou demandes ;
- niveaux de priorité et de risque ;
- catégories de données ;
- noms des environnements et systèmes ;
- abréviations ;
- termes imposés par le droit ou les contrats ;
- anciens noms encore présents dans les archives.

---

## 16. Fiche type d’un terme

```markdown
### [TERME OFFICIEL]

- Statut : [proposé / officiel / spécialisé / externe / obsolète]
- Domaine : [métier / juridique / technique / documentaire / autre]
- Définition : [définition courte et non circulaire]
- Ce que le terme inclut : [éléments inclus]
- Ce que le terme n’inclut pas : [limites]
- Synonymes tolérés : [liste]
- Termes à éviter : [liste]
- Exemple : [exemple concret]
- Source d’autorité : [document, norme, loi ou décision]
- Date de validation : [AAAA-MM-JJ]
- Responsable : [rôle ou personne]
```

---

## 17. Registre des modifications du vocabulaire

| Date | Terme | Modification | Motif | Décision ou source | Responsable |
|---|---|---|---|---|---|
| À compléter |  |  |  |  |  |

Une modification importante de vocabulaire doit être répercutée dans les
documents actifs, interfaces, formulaires, bases de données et communications
concernés.

---

## 18. Contrôle du glossaire

Avant de valider une nouvelle définition, vérifier que :

- [ ] le terme est réellement utile au projet ;
- [ ] la définition n’est pas circulaire ;
- [ ] le sens est compréhensible par les personnes concernées ;
- [ ] les limites du terme sont claires ;
- [ ] le terme ne duplique pas inutilement un terme existant ;
- [ ] les synonymes et anciens noms sont signalés ;
- [ ] la définition respecte les sources légales, normatives et contractuelles ;
- [ ] aucune décision structurante n’est cachée dans la définition ;
- [ ] la source d’autorité est indiquée lorsqu’elle existe ;
- [ ] les documents concernés seront mis à jour ;
- [ ] le terme est accessible et non discriminant ;
- [ ] les abréviations sont développées à leur première occurrence.

---

## 19. Sources d’autorité associées

Le présent glossaire doit rester cohérent avec notamment :

- `01_CONSTITUTION_0.md` pour les principes fondamentaux ;
- `03_RESULTAT_ATTENDU_0.md` pour les résultats et critères ;
- `04_ARCHITECTURE_0.md` pour les composants et responsabilités ;
- `05_MODELES_DE_DONNEES_0.md` pour les données ;
- `06_REGISTRE_0.md` pour les registres ;
- `16_QUALITY_GATE_0.md` pour les portes qualité ;
- `18_INTERFACES_0.md` pour les échanges et frontières ;
- `19_ARCHITECTURE_DECISIONS_0.md` pour les décisions structurantes ;
- `20_CHARTE_IA_0.md` pour le vocabulaire lié à l’IA ;
- `24_ROADMAP_0.md` pour la trajectoire ;
- `25_PARKING_0.md` pour les éléments différés ;
- les textes légaux, contrats, normes et licences applicables.

---

## Principe final

> Un mot mal défini crée des décisions différentes sous une apparence d’accord.

Le glossaire n’a pas pour but de compliquer le langage. Il sert à rendre les
échanges plus simples, les responsabilités plus claires et les décisions plus
fiables.
