# Modèle d'exclusions pour un futur dépôt (à adapter)

Ce fichier n'est pas un vrai `.gitignore` définitif : c'est un modèle à adapter au projet réel, le jour où un dépôt Git sera créé.

## Exemples d'exclusions possibles

```
.env
*.log
/private/
prive/
exports/
backups/
secrets/
config.local.*
*.sqlite
*.db
storage/private/
storage/uploads/
```

## Rappels importants

- cette liste devra être adaptée au projet réel avant d'être utilisée ;
- un fichier `.gitignore` n'efface pas un fichier déjà publié : si un secret a déjà été envoyé sur un dépôt public, il doit être considéré comme compromis, changé, puis exclu ;
- les secrets (mots de passe, clés API, tokens) ne doivent jamais être placés dans le dépôt, même temporairement.
