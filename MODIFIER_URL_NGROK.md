# 🔧 MODIFIER L'URL DU TÉLÉPHONE AVEC L'URL NGROK

## 🚀 Méthode automatique (RECOMMANDÉ)

### Étape 1: Vérifier que ngrok est démarré

Assurez-vous que ngrok est démarré avec :
```bash
ngrok http 8000
```

### Étape 2: Mettre à jour automatiquement le fichier .env

Exécutez le script :
```bash
python update_env.py
```

Ce script va :
- ✅ Récupérer automatiquement l'URL ngrok
- ✅ Mettre à jour le fichier `.env`
- ✅ Supprimer les doublons

### Étape 3: Vérifier la mise à jour

Vérifiez le fichier `.env` :
```bash
cd Dr.Ai-main\Dr.Ai-main
type .env
```

Vous devriez voir :
```
MEDICAL_CHAT_API_BASE_URL=https://xxxx-xxxx-xxxx.ngrok-free.dev
```

## 📝 Méthode manuelle

### Étape 1: Trouver l'URL ngrok

1. Ouvrez ngrok dans un terminal
2. Copiez l'URL affichée (ex: `https://shae-irreverent-amee.ngrok-free.dev`)

### Étape 2: Modifier le fichier .env

1. Ouvrez le fichier : `Dr.Ai-main/Dr.Ai-main/.env`

2. Trouvez la ligne :
   ```
   MEDICAL_CHAT_API_BASE_URL=http://localhost:8000
   ```

3. Remplacez par :
   ```
   MEDICAL_CHAT_API_BASE_URL=https://xxxx-xxxx-xxxx.ngrok-free.dev
   ```
   (Remplacez `xxxx-xxxx-xxxx` par votre vraie URL ngrok)

4. Sauvegardez le fichier

### Étape 3: Nettoyer les doublons (si nécessaire)

Si le fichier contient plusieurs lignes `MEDICAL_CHAT_API_BASE_URL`, exécutez :
```bash
python clean_env.py
```

## ✅ Vérification

### Vérifier que l'URL est correcte

Exécutez le diagnostic :
```bash
python diagnose_connection.py
```

Vous devriez voir :
```
✅ URL trouvée dans .env: https://xxxx-xxxx-xxxx.ngrok-free.dev
✅ Connexion réussie!
```

### Redémarrer l'application Flutter

Après avoir modifié le fichier `.env`, redémarrez l'application :
```bash
cd Dr.Ai-main\Dr.Ai-main
flutter run
```

## 🔍 Exemple complet

### 1. Démarrer ngrok
```bash
ngrok http 8000
```
Sortie :
```
Forwarding  https://shae-irreverent-amee.ngrok-free.dev -> http://localhost:8000
```

### 2. Mettre à jour le .env
```bash
python update_env.py
```
Sortie :
```
✅ URL ngrok trouvée: https://shae-irreverent-amee.ngrok-free.dev
✅ Fichier .env mis à jour
```

### 3. Vérifier
```bash
cd Dr.Ai-main\Dr.Ai-main
type .env
```
Sortie :
```
MEDICAL_CHAT_API_BASE_URL=https://shae-irreverent-amee.ngrok-free.dev
```

### 4. Redémarrer l'application
```bash
flutter run
```

## ⚠️ Important

1. **Ngrok doit être démarré** avant de mettre à jour le `.env`
2. **Utilisez le port 8000** : `ngrok http 8000` (pas 80!)
3. **Redémarrez l'application** après avoir modifié le `.env`
4. **Vérifiez la connexion** avec `python diagnose_connection.py`

## 🎯 Scripts disponibles

- `update_env.py` - Met à jour automatiquement le `.env` avec l'URL ngrok
- `clean_env.py` - Nettoie le fichier `.env` des doublons
- `diagnose_connection.py` - Vérifie la connexion et l'URL

## 💡 Astuce

Si vous changez souvent d'URL ngrok, créez un alias :
```bash
# Windows PowerShell
function Update-NgrokUrl { python update_env.py }
```

Ensuite, utilisez simplement :
```bash
Update-NgrokUrl
```

