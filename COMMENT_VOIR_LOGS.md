# 📱 COMMENT CONSULTER LES LOGS SUR TÉLÉPHONE

## 🚀 Méthode la plus simple (RECOMMANDÉ)

### Option 1: Utiliser le script automatique

Double-cliquez sur le fichier :
```
voir_logs_simple.bat
```

Cela va :
- ✅ Lancer l'application Flutter
- ✅ Afficher tous les logs en temps réel
- ✅ Vous permettre de voir les erreurs directement

### Option 2: Voir uniquement les logs de connexion API

Double-cliquez sur :
```
voir_logs_api.bat
```

Cela affiche uniquement les logs liés à la connexion API :
- 📤 Requêtes envoyées
- ✅ Réponses reçues
- ❌ Erreurs de connexion
- ⚠️ Avertissements

### Option 3: Voir les logs Android (ADB)

Double-cliquez sur :
```
voir_logs_android.bat
```

Cela affiche les logs Android en temps réel.

## 💻 Méthode manuelle

### Dans le terminal

1. **Ouvrir un terminal** (PowerShell ou CMD)

2. **Se placer dans le dossier de l'application** :
   ```bash
   cd Dr.Ai-main\Dr.Ai-main
   ```

3. **Lancer l'application avec logs** :
   ```bash
   flutter run --verbose
   ```

### Filtrer les logs importants

Dans le terminal, cherchez ces messages :

#### ✅ Connexion réussie
```
✅ API Connection Manager initialized: https://xxxx.ngrok-free.dev
📤 Sending chat message to: https://xxxx.ngrok-free.dev/chat
✅ Chat response received: 200
```

#### ❌ Erreur de connexion
```
❌ Dio error: Connection timeout
⚠️ Connection error. Check if backend is running at ...
⚠️ Verify: 1) API is running (python api/main.py)
⚠️ Verify: 2) Ngrok is running (ngrok http 8000)
```

#### 🔍 Initialisation
```
✅ MedicalChatApiService initialized
✅ API Connection Manager initialized: ...
```

## 📋 Logs importants à surveiller

### Messages de succès (✅)
- `✅ API Connection Manager initialized: ...` - URL utilisée
- `✅ MedicalChatApiService initialized` - Service initialisé
- `✅ Chat response received: 200` - Réponse reçue

### Messages d'erreur (❌)
- `❌ Dio error: ...` - Erreur de connexion
- `❌ Failed to rediscover API URL: ...` - Échec de détection
- `❌ Chat API error: ...` - Erreur API

### Messages d'avertissement (⚠️)
- `⚠️ Connection error` - Problème de connexion
- `⚠️ Connection timeout` - Timeout
- `⚠️ No working URL found` - Aucune URL fonctionnelle

### Messages de requête (📤)
- `📤 Sending chat message to: ...` - Requête envoyée
- `📤 Message: ...` - Contenu du message

## 🎯 Astuce: Filtrer les logs dans le terminal

### Windows PowerShell

Pour voir uniquement les logs de connexion :
```powershell
flutter run --verbose | Select-String -Pattern "API|Connection|Dio|📤|✅|❌|⚠️"
```

Pour voir uniquement les erreurs :
```powershell
flutter run --verbose | Select-String -Pattern "❌|ERROR|Exception|Failed"
```

### Windows CMD

Pour voir uniquement les logs de connexion :
```cmd
flutter run --verbose | findstr /C:"API" /C:"Connection" /C:"Dio" /C:"📤" /C:"✅" /C:"❌" /C:"⚠️"
```

## 📱 Voir les logs directement sur le téléphone

### Option 1: Utiliser ADB (Android)

1. **Connecter le téléphone** via USB
2. **Activer le débogage USB** dans les paramètres développeur
3. **Ouvrir un terminal** et exécuter :
   ```bash
   adb logcat | findstr /C:"flutter" /C:"dr_ai"
   ```

### Option 2: Utiliser le script automatique

Double-cliquez sur :
```
voir_logs_android.bat
```

## 🔧 Dépannage

### Les logs ne s'affichent pas

1. **Vérifier que l'application est connectée** :
   ```bash
   flutter devices
   ```

2. **Vérifier que ADB fonctionne** (Android) :
   ```bash
   adb devices
   ```

3. **Redémarrer l'application** :
   ```bash
   flutter run
   ```

### Les logs sont trop nombreux

Utilisez les scripts de filtrage :
- `voir_logs_api.bat` - Logs API uniquement
- `voir_logs_android.bat` - Logs Android uniquement

## 📝 Exemple pratique

### Scénario: Vérifier pourquoi la connexion ne fonctionne pas

1. **Lancer le script** :
   ```
   voir_logs_api.bat
   ```

2. **Envoyer un message** dans l'application

3. **Observer les logs** :
   - Si vous voyez `📤 Sending chat message to: ...` → La requête est envoyée
   - Si vous voyez `❌ Dio error: Connection timeout` → Problème de connexion
   - Si vous voyez `✅ Chat response received: 200` → Connexion réussie

4. **Analyser l'erreur** :
   - `Connection timeout` → L'API ne répond pas
   - `Connection refused` → L'API n'est pas démarrée
   - `Bad response` → L'API répond mais avec une erreur

## 🎯 Résumé rapide

**Pour voir les logs rapidement :**
1. Double-cliquez sur `voir_logs_simple.bat`
2. Observez les logs dans le terminal
3. Cherchez les messages avec 📤, ✅, ❌, ⚠️

**Pour voir uniquement les logs de connexion :**
1. Double-cliquez sur `voir_logs_api.bat`
2. Envoyez un message dans l'application
3. Observez les logs de connexion

