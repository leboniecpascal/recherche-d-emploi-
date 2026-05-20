# /commit

> Sauvegarde l'état actuel du workspace dans Git.

---

## Mission

Quand je lance `/commit`, exécute la séquence suivante :

### Étape 1 : Vérifier que Git est initialisé

Vérifie si un dépôt Git existe déjà (présence d'un dossier `.git` à la racine).

- Si non : initialise le dépôt avec `git init`, puis continue.
- Si oui : continue directement.

### Étape 2 : Vérifier le statut

Lance `git status` pour voir les fichiers modifiés, ajoutés ou supprimés.

- Si rien à commiter : informe-moi et arrête là.
- Si des changements existent : continue.

### Étape 3 : Construire le message de commit

Analyse les fichiers modifiés et génère automatiquement un message de commit clair et descriptif en français.

Format du message :
```
[type] résumé court des changements

- détail 1
- détail 2
```

Types possibles : `ajout`, `mise à jour`, `suppression`, `config`, `contenu`, `fix`

Exemples :
- `ajout : structure livrables/ et gestion des secrets`
- `contenu : script TikTok InkRéaliste semaine 21`
- `mise à jour : CONTEXT.md suite à nouvelle mission freelance`

### Étape 4 : Confirmer avant de commiter

Présente-moi :
1. La liste des fichiers qui seront inclus dans le commit
2. Le message de commit proposé

Demande ma confirmation avant de procéder. Je peux valider, modifier le message, ou annuler.

### Étape 5 : Commiter

Une fois confirmé :
1. `git add` sur les fichiers concernés (jamais `git add .` sans vérification du `.gitignore`)
2. `git commit -m "message"` avec le message validé

Confirme le succès avec le hash court du commit.

---

## Règles importantes

- Ne jamais inclure `.env` ou tout fichier listé dans `.gitignore`
- Si `.gitignore` est absent, le signaler avant de commiter
- Toujours demander confirmation avant le commit final
- Si un fichier sensible risque d'être inclus, alerter immédiatement
