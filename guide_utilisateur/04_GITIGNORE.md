# `.gitignore`

> Pourquoi certaines règles sont commentées, lesquelles doivent être activées, et comment protéger les fichiers sensibles.

---

## Le principe retenu par Fondation

Fondation publie volontairement une **structure complète**.

Certains dossiers doivent rester visibles dans le modèle publié afin qu’un visiteur comprenne l’organisation prévue du projet. C’est le cas, par exemple, des dossiers documentaires, des emplacements prévus pour les logs, ou des zones réservées aux fichiers non publics.

Cependant, cela ne signifie pas que leur contenu réel doit être publié.

Dans un projet réel, les dossiers contenant des logs, des accès, des mots de passe, des fichiers privés, des exports techniques ou des données sensibles doivent être exclus du dépôt Git.

Le principe est donc le suivant :

* le **modèle Fondation** montre la structure ;
* le **projet réel** active les exclusions nécessaires ;
* les contenus sensibles ne doivent jamais être envoyés sur GitHub.

---

## Pourquoi certaines règles sont commentées

Dans le `.gitignore` de Fondation, certaines règles sont commentées afin de ne pas casser la visibilité du modèle.

Dans un fichier `.gitignore`, une ligne qui commence par `#` est un commentaire. Git l’ignore complètement.

Exemple :

```gitignore
# logs/
# private/
# cache/
# tmp/
# *.log
```

Tant que ces lignes restent commentées, Git n’exclut rien. Cela permet au modèle Fondation de rester lisible et complet.

---

## Règles à activer dans un projet réel

Dès que le modèle Fondation est utilisé pour un vrai projet, les règles de protection doivent être activées.

En pratique, retirez le `#` devant les lignes concernées :

```gitignore
logs/
private/
cache/
tmp/
*.log
```

À partir de ce moment, Git n’ajoutera plus ces fichiers ou dossiers aux prochains commits.

---

## Logs à exclure

Les répertoires de logs doivent être exclus dans un projet réel.

Cela concerne notamment :

```gitignore
logs/
**/logs/
**/08_LOGS_ET_ERREURS/
*.log
```

Les logs peuvent contenir des erreurs techniques, des chemins internes, des adresses IP, des identifiants, des traces d’accès ou d’autres informations qui ne doivent pas être publiées.

---

## Répertoires internet privés à exclure

Les dossiers privés liés au site internet doivent également être exclus lorsqu’ils contiennent des informations réelles.

Cela concerne notamment les emplacements pouvant contenir :

* des accès ;
* des mots de passe ;
* des clés API ;
* des fichiers `.env` ;
* des informations de base de données ;
* des exports privés ;
* des notes internes non publiques ;
* des documents de configuration sensibles.

Exemples de règles à activer ou adapter :

```gitignore
structure_site_internet/**/13_PRIVE_NON_PUBLIC/
structure_site_internet/**/private/
structure_site_internet/**/acces/
structure_site_internet/**/access/
structure_site_internet/**/credentials/
structure_site_internet/**/secrets/
```

Ces règles doivent être adaptées à la structure exacte du projet réel.

---

## Point d’attention : `12_SECURITE/`

Le dossier `12_SECURITE/` ne doit pas être ignoré automatiquement en entier.

Il peut contenir de la documentation utile à publier, par exemple :

* des checklists de sécurité ;
* des modèles de bonnes pratiques ;
* des procédures de vérification ;
* des notes générales de conformité.

En revanche, si ce dossier contient de vrais secrets, des accès, des clés ou des mots de passe, il faut exclure précisément ces fichiers sensibles plutôt que tout le dossier.

Exemples :

```gitignore
structure_site_internet/**/12_SECURITE/*.key
structure_site_internet/**/12_SECURITE/*.pem
structure_site_internet/**/12_SECURITE/*.env
structure_site_internet/**/12_SECURITE/secrets.*
structure_site_internet/**/12_SECURITE/credentials.*
```

---

## Pour de vrais secrets

Les secrets ne doivent jamais être publiés dans Git.

Ajoutez des règles précises pour exclure les fichiers sensibles :

```gitignore
*.key
*.pem
*.cert
*.env
.env
.env.*
secrets.*
credentials.*
config.local.*
database.local.*
```

Attention : un `.gitignore` ne protège que les fichiers qui ne sont pas encore suivis par Git.

Si un secret a déjà été envoyé dans un commit, il doit être considéré comme compromis. Il faut alors :

1. changer le secret ;
2. supprimer le secret de l’historique si nécessaire ;
3. ajouter la règle d’exclusion correcte ;
4. vérifier qu’il ne revient plus dans les commits suivants.

---

## Rappels utiles

* Le fichier doit s’appeler exactement `.gitignore`, avec le point au début.
* `.#gitignore`, `gitignore.txt` ou `.gitignore.txt` ne fonctionnent pas comme attendu.
* Un `.gitignore` n’efface pas un fichier déjà publié.
* Les règles de Fondation sont un point de départ.
* Chaque projet réel doit adapter ses exclusions selon ses propres dossiers, fichiers et risques.

---

## Résumé

Fondation publie la structure pour montrer comment organiser un projet.

Mais dans un projet réel :

* les logs doivent être exclus ;
* les dossiers privés doivent être exclus ;
* les accès, mots de passe, clés et secrets ne doivent jamais être publiés ;
* les règles commentées du `.gitignore` doivent être activées dès que le projet contient de vraies données.

Voir aussi `structure_site_internet/MODELE_GITIGNORE_A_ADAPTER.md` pour un modèle plus détaillé propre au module site internet + base de données.
