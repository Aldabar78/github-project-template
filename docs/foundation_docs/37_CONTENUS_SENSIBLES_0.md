# 37_CONTENUS_SENSIBLES

> Statut : V0 pré-rempli — à adapter puis valider · Source d’autorité : **classification, protection et traitement des contenus sensibles**
>
> Ce document est un modèle générique. Il ne remplace pas un avis juridique,
> médical, social, éthique ou de sécurité. Il doit être adapté au projet, à ses
> publics, à ses activités, à sa juridiction et aux risques réellement rencontrés.

## Objectif

Définir comment `« NOM_DU_PROJET »` repère, classe, protège, utilise, partage,
publie, conserve et retire les contenus sensibles.

Un contenu sensible n’est pas nécessairement faux, illégal ou inutile. Il exige
une prudence renforcée parce que son exposition, son détournement ou son mauvais
contexte peut porter atteinte :

- à une personne ou à un groupe ;
- à un mineur ou à une personne vulnérable ;
- à la vie privée ou à la réputation ;
- à la sécurité physique ou numérique ;
- à un secret professionnel, commercial ou stratégique ;
- à des droits intellectuels ou contractuels ;
- à une enquête, une recherche ou une procédure en cours ;
- au fonctionnement ou à la continuité du projet.

## Périmètre

Ce document couvre les contenus :

- écrits, visuels, sonores ou audiovisuels ;
- structurés ou non structurés ;
- publics, internes, confidentiels ou restreints ;
- produits par le projet, reçus d’un tiers ou collectés ailleurs ;
- stockés dans un document, une base de données, un courriel, un journal, une
  sauvegarde, un outil collaboratif ou un service externe ;
- générés ou transformés avec une intelligence artificielle.

Il ne décide pas seul :

- du parcours de modération : voir `36_MODERATION` ;
- des demandes des personnes : voir `38_DROITS_DES_PERSONNES` ;
- des obligations RGPD et mentions légales : voir `33_RGPD_ET_MENTIONS_LEGALES` ;
- des rôles et validations : voir `35_GOUVERNANCE` ;
- des mesures de sécurité technique : voir `12_SECURITY` ;
- des durées de conservation et de fin de vie : voir `39_PLAN_DE_CESSATION`.

---

## 1. Principes directeurs

1. Une information exacte peut être non publiable.
2. Une information publique ailleurs peut rester inappropriée à republier ici.
3. Le contexte peut rendre sensible une donnée apparemment ordinaire.
4. Plusieurs données banales, combinées, peuvent réidentifier ou exposer une personne.
5. Le doute sérieux entraîne une limitation provisoire, pas une publication automatique.
6. La visibilité est indépendante de la véracité.
7. La nécessité doit être démontrée avant l’exposition.
8. La protection doit être proportionnée au risque.
9. Les mineurs et personnes vulnérables bénéficient d’une protection renforcée.
10. Le consentement, lorsqu’il est pertinent, doit être libre, explicite,
    compréhensible, traçable et révocable.
11. L’intérêt documentaire, commercial ou technique ne justifie pas à lui seul
    l’exposition d’une personne ou d’un secret.
12. La curiosité, la facilité et l’habitude ne constituent pas une justification.
13. Une restriction d’accès n’autorise pas pour autant une collecte excessive.
14. L’anonymisation doit être réelle et testée ; retirer un nom ne suffit pas toujours.
15. Toute exception importante doit être motivée, validée et réexaminable.

---

## 2. Vocabulaire

### 2.1 Contenu

Toute information ou représentation manipulée par le projet : texte, fichier,
image, voix, vidéo, carte, métadonnée, code, donnée structurée, commentaire,
message, journal, sauvegarde ou résultat d’analyse.

### 2.2 Sensibilité

Niveau de prudence requis compte tenu des dommages possibles, de la probabilité
d’exposition, de la vulnérabilité des personnes concernées et du contexte.

### 2.3 Visibilité

Public auquel le contenu est accessible : public, partagé, interne, restreint,
strictement restreint ou inaccessible.

### 2.4 Besoin d’en connaître

Principe selon lequel une personne n’accède qu’aux informations nécessaires à sa
mission réelle.

### 2.5 Anonymisation

Transformation rendant raisonnablement impossible l’identification d’une personne,
directement ou indirectement, avec les moyens susceptibles d’être utilisés.

### 2.6 Pseudonymisation

Remplacement d’identifiants par un code ou pseudonyme. La personne peut encore
être réidentifiée au moyen d’informations séparées : ce n’est donc pas une
anonymisation.

### 2.7 Agrégation

Regroupement de données pour réduire le niveau de détail individuel. Une
agrégation trop fine peut toutefois rester réidentifiante.

### 2.8 Embargo

Restriction temporaire empêchant la diffusion avant une date, un événement ou
une validation déterminée.

---

## 3. Niveaux de sensibilité

Le projet utilise par défaut les niveaux suivants. Ils peuvent être renommés, mais
leur signification doit rester explicite.

### 3.1 `normal`

Contenu ordinaire présentant un risque faible et ne révélant pas d’information
personnelle, confidentielle ou dangereuse significative.

Exemples :

- documentation publique ;
- description générale d’un produit ou service ;
- information institutionnelle confirmée ;
- donnée agrégée suffisamment large ;
- image sans personne identifiable ni contexte sensible ;
- historique non personnel déjà destiné à la publication.

Mesure par défaut : publication possible après les contrôles habituels.

### 3.2 `personal`

Contenu relatif à une personne identifiable, même s’il n’est ni intime ni secret.

Exemples :

- nom, pseudonyme ou photographie identifiable ;
- adresse électronique ou numéro de téléphone ;
- rôle, fonction ou contribution ;
- historique lié à un compte ;
- voix, signature ou identifiant ;
- relation avec un lieu, une organisation ou un événement.

Mesure par défaut : limiter à ce qui est nécessaire, documenter la finalité et la
base de traitement, informer la personne lorsque requis.

### 3.3 `sensitive`

Contenu susceptible de causer un préjudice, une stigmatisation, une pression,
une perte financière, une atteinte à la réputation ou une violation de droits.

Exemples :

- conflit, plainte ou accusation ;
- situation familiale, financière, administrative ou professionnelle ;
- adresse privée précise ;
- document regroupant plusieurs données personnelles ;
- information interne non publique ;
- négociation commerciale ou contractuelle ;
- vulnérabilité technique non critique ;
- photographie ou témoignage dans un contexte délicat ;
- résultat de recherche encore non publié ;
- information soumise à embargo.

Mesure par défaut : accès limité ; publication seulement après décision motivée.

### 3.4 `highly_sensitive`

Contenu à risque élevé pour une personne, un droit fondamental, une sécurité, une
activité ou la continuité du projet.

Exemples :

- mineur identifiable dans un contexte privé ;
- données de santé, sexualité, biométrie, origine, convictions ou vulnérabilité ;
- violence, menace, harcèlement ou danger immédiat ;
- filiation, adoption ou situation sociale intime ;
- identifiants d’authentification, clés, mots de passe ou secrets ;
- localisation privée à risque ;
- accusation grave non définitivement établie ;
- secret professionnel, juridique, commercial ou stratégique ;
- plan de sécurité, vulnérabilité exploitable ou infrastructure critique ;
- contenu pouvant faciliter une atteinte à une personne ou à un système.

Mesure par défaut : accès strictement restreint ; publication publique normalement
exclue sauf justification forte, proportionnée, validée et juridiquement sûre.

### 3.5 `prohibited`

Contenu que le projet ne doit pas collecter, conserver, traiter ou publier dans le
contexte considéré.

Peut notamment relever de cette catégorie :

- contenu obtenu illégalement ;
- information dont la conservation est interdite ;
- secret ou donnée reçue sans droit ni nécessité ;
- contenu présentant un danger disproportionné sans finalité légitime ;
- donnée explicitement exclue par la politique du projet ;
- contenu dont le retrait est imposé par une décision valide.

Mesure par défaut : ne pas intégrer ; isoler si nécessaire pour preuve ou incident,
puis traiter selon la procédure applicable.

---

## 4. Matrice de traitement par défaut

| Niveau | Visibilité initiale | Examen requis | Publication publique | Conservation |
|---|---|---|---|---|
| `normal` | brouillon ou interne | contrôle ordinaire | possible | selon utilité |
| `personal` | interne ou limité | nécessité + base + droits | seulement si proportionnée | limitée et documentée |
| `sensitive` | restreinte | décision motivée | exceptionnelle ou partielle | réexamen périodique |
| `highly_sensitive` | strictement restreinte | validation renforcée | normalement exclue | durée minimale |
| `prohibited` | isolée ou refusée | traitement d’incident | interdite | suppression ou gel légal |

Cette matrice est un minimum. Le projet peut appliquer des règles plus strictes.

---

## 5. Critères de classification

La classification doit tenir compte de plusieurs facteurs, et pas uniquement du
type de donnée.

### 5.1 Personnes concernées

- personne identifiable ou non ;
- personne vivante ou décédée ;
- mineur ;
- personne vulnérable ;
- groupe exposé ;
- personne publique ou privée ;
- personne ayant une relation de dépendance avec le projet.

### 5.2 Nature du contenu

- donnée personnelle ;
- opinion ou témoignage ;
- accusation ;
- secret ;
- information financière ;
- donnée de sécurité ;
- élément contractuel ;
- contenu protégé par le droit d’auteur ;
- information scientifique, journalistique ou historique.

### 5.3 Contexte

- public visé ;
- combinaison avec d’autres sources ;
- moment de publication ;
- territoire ;
- situation politique, sociale ou professionnelle ;
- possibilité de copie ou de diffusion secondaire ;
- caractère durable ou temporaire de l’exposition.

### 5.4 Dommages possibles

- atteinte à la vie privée ;
- discrimination ou stigmatisation ;
- risque physique ;
- fraude ou usurpation ;
- perte financière ;
- atteinte à la réputation ;
- violation contractuelle ;
- perte d’avantage concurrentiel ;
- interruption de service ;
- préjudice émotionnel ou traumatique.

### 5.5 Réversibilité

Un contenu publié peut être copié, indexé, archivé ou rediffusé. Une suppression
ultérieure ne garantit donc jamais l’effacement complet.

---

## 6. Données personnelles

Avant de traiter une donnée personnelle, vérifier :

- qui est la personne concernée ;
- si la donnée est réellement nécessaire ;
- la finalité précise ;
- la base de traitement applicable ;
- les personnes autorisées à y accéder ;
- la durée de conservation ;
- la possibilité d’anonymiser ou d’agréger ;
- l’information due à la personne ;
- les droits et voies de recours ;
- le risque de réidentification.

Le traitement doit rester cohérent avec `33_RGPD_ET_MENTIONS_LEGALES` et
`38_DROITS_DES_PERSONNES`.

---

## 7. Personnes vivantes, personnes décédées et mémoire collective

### 7.1 Personnes vivantes

Règles par défaut :

- éviter les informations privées non nécessaires ;
- distinguer faits publics, données privées, témoignages et opinions ;
- ne pas présenter une accusation comme un fait établi ;
- limiter les coordonnées personnelles ;
- permettre une contestation ;
- restreindre provisoirement en cas de doute sérieux.

### 7.2 Personnes décédées

Les règles RGPD ne s’appliquent pas toujours de la même manière, mais d’autres
protections peuvent subsister : dignité, secret, droits des proches, propriété
intellectuelle, archives, obligations professionnelles ou règles nationales.

### 7.3 Mémoire historique

L’intérêt historique ou documentaire doit être mis en balance avec :

- la précision des sources ;
- le risque d’erreur ou de décontextualisation ;
- la dignité des personnes ;
- la nécessité de citer des identités ;
- le niveau de détail réellement utile.

---

## 8. Mineurs et personnes vulnérables

Tout contenu permettant d’identifier un mineur ou une personne vulnérable dans un
contexte privé est classé au minimum `highly_sensitive`.

Sont normalement exclus de la publication publique :

- nom complet associé à une situation privée ;
- photographie identifiable sans cadre clair ;
- adresse, école, trajet ou localisation régulière ;
- information familiale, médicale, sociale ou judiciaire ;
- témoignage révélant une vulnérabilité ;
- information pouvant faciliter un contact non souhaité.

La protection renforcée reste applicable même si l’information a été fournie par
un parent, un proche ou un tiers de bonne foi.

---

## 9. Adresses, lieux et géolocalisation

Une adresse, carte, photographie, coordonnée ou information de déplacement peut
exposer :

- un domicile ;
- un lieu de refuge ;
- une personne menacée ;
- une infrastructure sensible ;
- un stock, un équipement ou une ressource ;
- une habitude de déplacement.

Mesures possibles :

- approximation géographique ;
- retrait des coordonnées exactes ;
- floutage ;
- publication différée ;
- suppression des métadonnées ;
- accès réservé ;
- regroupement par zone.

---

## 10. Accusations, conflits et réputation

Toute accusation ou information préjudiciable exige un examen renforcé.

Règles :

- distinguer fait, source, opinion, témoignage, hypothèse et accusation ;
- indiquer clairement ce qui est contesté ou non vérifié ;
- ne pas transformer un témoignage en fait établi ;
- limiter l’identification lorsqu’elle n’est pas nécessaire ;
- offrir une possibilité raisonnable de réponse ou de contestation ;
- documenter les motifs de publication ou de restriction ;
- consulter un professionnel lorsque le risque juridique est significatif.

---

## 11. Santé, violence et contenus potentiellement traumatisants

Les contenus relatifs à la santé, à la violence, au décès, aux abus, aux accidents
ou aux traumatismes exigent :

- une finalité claire ;
- un niveau de détail proportionné ;
- un avertissement de contenu lorsque pertinent ;
- une attention particulière aux images et descriptions explicites ;
- la protection des victimes et proches ;
- une limitation de l’accès lorsque nécessaire ;
- l’absence de sensationnalisme.

Le projet doit éviter de confondre information utile et exposition inutile.

---

## 12. Informations financières, commerciales et contractuelles

Peuvent être sensibles :

- prix négociés ;
- marges ;
- comptes, coordonnées bancaires ou factures ;
- offres non publiques ;
- contrats ;
- secrets de fabrication ;
- listes de clients ou fournisseurs ;
- stratégie commerciale ;
- données de solvabilité ;
- informations concernant un appel d’offres.

Avant tout partage, vérifier :

- les clauses de confidentialité ;
- les personnes autorisées ;
- la finalité ;
- la durée de sensibilité ;
- la possibilité de masquer certaines parties ;
- l’existence d’un embargo ou d’une obligation de transparence.

---

## 13. Recherche, enquêtes et procédures en cours

Les données de recherche, d’enquête, d’audit, de contrôle ou de procédure peuvent
être sensibles même lorsqu’elles seront publiées plus tard.

Mesures possibles :

- embargo ;
- anonymisation ;
- séparation entre données brutes et résultats ;
- accès limité à l’équipe autorisée ;
- version publique expurgée ;
- gel des modifications ;
- traçabilité renforcée.

La publication ne doit pas compromettre une enquête, une défense, un droit de
réponse, une analyse ou la sécurité des participants.

---

## 14. Images, sons, vidéos et documents scannés

Avant diffusion, vérifier :

- les personnes visibles ou audibles ;
- les mineurs ;
- les plaques, badges, signatures ou identifiants ;
- les adresses et écrans en arrière-plan ;
- les métadonnées techniques ;
- le contexte de captation ;
- les droits d’auteur et droits à l’image ;
- les informations révélées involontairement ;
- la possibilité d’inférer un lieu, une date ou une situation.

Mesures possibles :

- recadrer ;
- flouter ;
- modifier ou couper le son ;
- retirer les métadonnées ;
- publier une transcription partielle ;
- limiter la résolution ;
- conserver uniquement en interne.

---

## 15. Informations techniques et sécurité

Sont notamment sensibles :

- mots de passe, jetons, clés et secrets ;
- configurations privées ;
- chemins internes ;
- sauvegardes ;
- journaux contenant des données personnelles ;
- vulnérabilités non corrigées ;
- architecture de sécurité ;
- procédures d’accès ;
- plans d’infrastructure ;
- informations facilitant une attaque.

Mesures immédiates en cas d’exposition :

1. limiter ou retirer l’accès ;
2. préserver les éléments nécessaires à l’analyse ;
3. révoquer ou remplacer les secrets concernés ;
4. évaluer les personnes et systèmes touchés ;
5. documenter l’incident selon `12_SECURITY` ;
6. informer les acteurs compétents lorsque requis.

---

## 16. Propriété intellectuelle et droits de réutilisation

Avant de reproduire, modifier, entraîner un outil, publier ou redistribuer un
contenu, vérifier :

- l’auteur ou titulaire ;
- la source ;
- la licence ;
- l’autorisation obtenue ;
- le périmètre de réutilisation ;
- les obligations d’attribution ;
- les restrictions territoriales ou temporelles ;
- les droits à l’image et droits voisins ;
- la preuve disponible.

En cas de doute, le contenu reste non publié ou n’est utilisé que sous une forme
minimale légalement permise.

---

## 17. Intelligence artificielle

L’usage d’une IA peut créer ou amplifier des risques de sensibilité.

Avant d’envoyer un contenu à une IA, vérifier :

- si le fournisseur peut conserver ou réutiliser les données ;
- si des données personnelles ou secrets sont présents ;
- si une version anonymisée suffit ;
- si l’outil est autorisé pour ce niveau de sensibilité ;
- si le résultat peut révéler ou reconstruire une information sensible ;
- si une validation humaine est prévue.

Règles :

- ne jamais envoyer de secrets ou données hautement sensibles à un outil non
  explicitement autorisé ;
- ne pas considérer la reformulation automatique comme une anonymisation ;
- vérifier les hallucinations et fausses accusations ;
- signaler l’usage de l’IA lorsque cela est nécessaire ;
- appliquer `20_CHARTE_IA`.

---

## 18. Combinaison et réidentification

Un contenu peut devenir sensible lorsqu’il est rapproché d’autres informations.

Exemples :

- âge + commune + profession ;
- photographie + horaire + lieu ;
- pseudonyme + historique de connexion ;
- donnée agrégée sur un groupe très réduit ;
- carte + habitudes de déplacement ;
- plusieurs extraits anonymisés concernant la même personne.

Avant publication ou export, tester non seulement chaque champ séparément, mais
également leur combinaison.

---

## 19. Mesures de protection disponibles

Selon le risque, le projet peut appliquer :

- refus de collecte ou de publication ;
- limitation de visibilité ;
- séparation des données ;
- contrôle par rôle ;
- besoin d’en connaître ;
- anonymisation ;
- pseudonymisation ;
- agrégation ;
- floutage ou expurgation ;
- retrait des métadonnées ;
- résumé sans détail identifiant ;
- chiffrement ;
- publication différée ou embargo ;
- demande de consentement ;
- double validation ;
- avis juridique, médical, éthique ou sécurité ;
- suppression ;
- gel légal ;
- journalisation renforcée ;
- notification aux personnes concernées.

La mesure choisie doit être nécessaire, proportionnée, documentée et réexaminable.

---

## 20. Accès et partage

Pour les contenus `sensitive` ou `highly_sensitive`, préciser :

- le propriétaire ou responsable ;
- les personnes autorisées ;
- la justification de l’accès ;
- le canal autorisé ;
- la date de fin ou de réexamen ;
- les possibilités de téléchargement, copie ou transfert ;
- les obligations du destinataire ;
- le retrait des accès au départ d’une personne.

Un lien difficile à deviner n’est pas une mesure de sécurité suffisante.

---

## 21. Conservation et destruction

Pour chaque catégorie sensible, définir :

- la durée utile ;
- le point de départ du délai ;
- les obligations légales ;
- les éventuels gels ;
- le mode d’archivage ;
- le mode de destruction ;
- le traitement des copies, sauvegardes et exports ;
- la preuve de suppression lorsque nécessaire.

Les contenus sensibles ne doivent pas être conservés « au cas où » sans motif
explicite.

---

## 22. Réexamen

Un contenu sensible doit être réévalué lorsque :

- une personne concernée conteste ;
- de nouvelles informations apparaissent ;
- le contexte ou le public change ;
- un contenu devient plus exposant que prévu ;
- la base juridique change ;
- la durée de conservation arrive à échéance ;
- un fournisseur ou outil change ses conditions ;
- une fuite ou un incident survient ;
- le projet change de périmètre ;
- le contenu n’est plus nécessaire.

---

## 23. Procédure de traitement

### Étape 1 — Repérer

Identifier le contenu potentiellement sensible au moment de la collecte, de la
création, de l’importation ou avant la publication.

### Étape 2 — Classer

Attribuer un niveau provisoire selon la nature, le contexte, le public et les
dommages possibles.

### Étape 3 — Limiter

Appliquer immédiatement la visibilité la plus prudente compatible avec le besoin.

### Étape 4 — Examiner

Vérifier nécessité, base, droits, risques, mesures possibles et responsables.

### Étape 5 — Décider

Choisir entre : utiliser, restreindre, anonymiser, différer, refuser, supprimer ou
escalader.

### Étape 6 — Tracer

Conserver la décision, les motifs, la date, les validations et la prochaine revue.

### Étape 7 — Réexaminer

Revoir le contenu lorsque le contexte, la finalité, le public ou le risque évolue.

---

## 24. Fiche de classification

```markdown
# FICHE_CONTENU_SENSIBLE

- Identifiant :
- Titre ou description :
- Responsable :
- Source :
- Date de collecte ou création :
- Personnes ou intérêts concernés :
- Finalité :
- Niveau proposé : normal / personal / sensitive / highly_sensitive / prohibited
- Visibilité actuelle :
- Risques identifiés :
- Base ou justification :
- Mesures appliquées :
- Destinataires autorisés :
- Durée de conservation :
- Décision :
- Validateur :
- Date de décision :
- Date de réexamen :
- Référence vers preuve ou dossier :
```

---

## 25. Registre des contenus sensibles

| ID | Contenu | Niveau | Responsable | Visibilité | Mesure principale | Revue | Statut |
|---|---|---|---|---|---|---|---|
| CS-001 | … | `sensitive` | … | restreinte | expurgation | AAAA-MM-JJ | actif |

Le registre peut référencer les contenus sans recopier leur substance sensible.

---

## 26. Exemple correct

Un document utile contient une adresse privée et une signature.

Traitement :

1. classer au minimum `personal`, voire `sensitive` selon le contexte ;
2. maintenir le document non public pendant l’examen ;
3. retirer l’adresse et la signature si elles ne sont pas nécessaires ;
4. vérifier les métadonnées ;
5. publier seulement la partie utile ;
6. consigner la décision et la durée de conservation de l’original.

## 27. Contre-exemple

Publier le document complet parce qu’il est « déjà disponible dans des archives ».

Pourquoi c’est insuffisant :

- l’accessibilité d’une source ne crée pas automatiquement un droit de republication ;
- une nouvelle indexation peut accroître fortement l’exposition ;
- le contexte initial peut être différent ;
- des données devenues inutiles peuvent rester préjudiciables.

---

## 28. Check-list avant collecte

- [ ] La finalité est-elle claire ?
- [ ] Le contenu est-il réellement nécessaire ?
- [ ] Le niveau probable de sensibilité a-t-il été évalué ?
- [ ] Une version moins détaillée suffit-elle ?
- [ ] Les droits et obligations sont-ils connus ?
- [ ] Le stockage prévu est-il adapté ?
- [ ] La durée de conservation est-elle définie ?

## 29. Check-list avant partage interne

- [ ] Les destinataires ont-ils un besoin réel d’en connaître ?
- [ ] Le canal est-il autorisé ?
- [ ] Les accès sont-ils limités ?
- [ ] Les secrets ou données inutiles ont-ils été masqués ?
- [ ] Le transfert est-il journalisé si nécessaire ?
- [ ] La date de fin d’accès est-elle prévue ?

## 30. Check-list avant publication

- [ ] Le contenu a-t-il été correctement classé ?
- [ ] Les personnes, lieux et identifiants ont-ils été vérifiés ?
- [ ] Les métadonnées ont-elles été contrôlées ?
- [ ] Les droits de publication sont-ils établis ?
- [ ] Les affirmations sensibles sont-elles sourcées et contextualisées ?
- [ ] Une anonymisation ou réduction du détail est-elle possible ?
- [ ] Les dommages possibles ont-ils été évalués ?
- [ ] La validation requise a-t-elle été obtenue ?
- [ ] Une procédure de contestation ou retrait existe-t-elle ?

## 31. Check-list de réexamen

- [ ] Le contenu est-il toujours nécessaire ?
- [ ] Le niveau de sensibilité reste-t-il correct ?
- [ ] Le public ou le contexte a-t-il changé ?
- [ ] Les accès sont-ils toujours justifiés ?
- [ ] La durée de conservation est-elle dépassée ?
- [ ] Une demande ou un incident est-il intervenu ?
- [ ] Les mesures de protection restent-elles efficaces ?

---

## 32. Critères d’acceptation

Ce document peut passer en V1 lorsque :

- les niveaux de sensibilité réellement utilisés sont validés ;
- les rôles de classification, décision et recours sont attribués ;
- les règles de visibilité sont cohérentes avec `36_MODERATION` ;
- les droits des personnes renvoient à `38_DROITS_DES_PERSONNES` ;
- les secrets techniques renvoient à `12_SECURITY` ;
- les durées et suppressions sont cohérentes avec `39_PLAN_DE_CESSATION` ;
- les outils et fournisseurs acceptés sont compatibles avec `20_CHARTE_IA` et
  `32_CHARTE_CONFIANCE_PLUGINS` ;
- les modèles inutiles ont été retirés ou adaptés ;
- aucun nom propre ni choix hérité d’un projet exemple ne subsiste.

---

## 33. Références internes

- `01_CONSTITUTION`
- `05_MODELES_DE_DONNEES`
- `12_SECURITY`
- `20_CHARTE_IA`
- `32_CHARTE_CONFIANCE_PLUGINS`
- `33_RGPD_ET_MENTIONS_LEGALES`
- `35_GOUVERNANCE`
- `36_MODERATION`
- `38_DROITS_DES_PERSONNES`
- `39_PLAN_DE_CESSATION`

<!-- Contenus sensibles : repérer, classer, limiter, protéger, tracer, réexaminer. -->
