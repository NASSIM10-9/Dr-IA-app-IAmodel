# 📱 GUIDE - Consulter les logs de l'application Flutter

## 🖥️ Méthode 1: Logs dans le terminal (RECOMMANDÉ)

### Pendant l'exécution de l'application

Si vous avez lancé l'application avec `flutter run`, les logs s'affichent directement dans le terminal.

### Voir tous les logs (mode verbose)

```bash
cd Dr.Ai-main/Dr.Ai-main
flutter run --verbose
```

Cela affichera **tous** les logs, y compris :
- ✅ Logs de connexion API
- ✅ Erreurs de réseau
- ✅ Messages de débogage
- ✅ Logs Firebase

### Filtrer les logs importants

Dans le terminal, cherchez ces messages :
- `📤 Sending chat message to: ...` - Requête envoyée
- `✅ Chat response received: ...` - Réponse reçue
- `❌ Dio error` - Erreur de connexion
- `⚠️ Connection error` - Problème de connexion
- `✅ API Connection Manager initialized: ...` - URL utilisée

## 📱 Méthode 2: Logs Android (ADB)

### Installer ADB

ADB (Android Debug Bridge) est inclus avec Android Studio ou peut être installé séparément.

### Voir les logs en temps réel

```bash
adb logcat
```

### Filtrer les logs de votre application

```bash
adb logcat | grep -i "dr_ai\|flutter"
```

### Voir uniquement les erreurs

```bash
adb logcat *:E
```

### Voir les logs avec un filtre spécifique

```bash
adb logcat -s flutter:V dr_ai:V
```

### Sauvegarder les logs dans un fichier

```bash
adb logcat > logs.txt
```

## 🔍 Méthode 3: Logs dans l'application (Développement)

### Activer le mode développeur

1. Ouvrir l'application
2. Aller dans les paramètres
3. Activer le mode développeur (si disponible)

### Voir les logs dans l'application

Certaines applications Flutter ont un écran de logs intégré. Si ce n'est pas le cas, vous pouvez :
- Utiliser `flutter run` avec `--verbose`
- Utiliser ADB logcat
- Ajouter un écran de logs dans l'application (voir ci-dessous)

## 🛠️ Méthode 4: Ajouter un écran de logs dans l'application

Je peux créer un écran de logs intégré dans l'application pour voir les logs directement sur le téléphone.

## 📋 Logs importants à surveiller

### Connexion API

```
✅ API Connection Manager initialized: https://xxxx.ngrok-free.dev
📤 Sending chat message to: https://xxxx.ngrok-free.dev/chat
✅ Chat response received: 200
```

### Erreurs de connexion

```
❌ Dio error: Connection refused
⚠️ Connection error. Check if backend is running at ...
❌ Failed to rediscover API URL: ...
```

### Initialisation

```
✅ MedicalChatApiService initialized
✅ API Connection Manager initialized: ...
```

## 🎯 Solution rapide

### Pour voir les logs en temps réel

1. **Ouvrir un terminal**
2. **Se placer dans le dossier de l'application** :
   ```bash
   cd Dr.Ai-main/Dr.Ai-main
   ```
3. **Lancer l'application avec logs** :
   ```bash
   flutter run --verbose
   ```

### Pour voir uniquement les logs de connexion

Dans le terminal, cherchez les lignes contenant :
- `📤` - Requêtes envoyées
- `✅` - Succès
- `❌` - Erreurs
- `⚠️` - Avertissements

## 💡 Astuce: Filtrer les logs dans le terminal

### Windows PowerShell

```powershell
flutter run --verbose | Select-String -Pattern "📤|✅|❌|⚠️|API|Connection|Dio"
```

### Linux/Mac

```bash
flutter run --verbose | grep -E "📤|✅|❌|⚠️|API|Connection|Dio"
```

## 🔧 Dépannage

### Les logs ne s'affichent pas

1. Vérifier que l'application est connectée :
   ```bash
   flutter devices
   ```

2. Vérifier que ADB fonctionne (Android) :
   ```bash
   adb devices
   ```

3. Redémarrer l'application :
   ```bash
   flutter run
   ```

### Les logs sont trop nombreux

Utilisez des filtres :
```bash
flutter run --verbose 2>&1 | findstr /C:"API" /C:"Connection" /C:"Dio"
```

## 📝 Exemple de logs typiques

### Connexion réussie

```
✅ API Connection Manager initialized: https://shae-irreverent-amee.ngrok-free.dev
📤 Sending chat message to: https://shae-irreverent-amee.ngrok-free.dev/chat
📤 Message: Bonjour...
✅ Chat response received: 200
```

### Erreur de connexion

```
❌ Dio error: Connection timeout
⚠️ Connection error. Check if backend is running at https://shae-irreverent-amee.ngrok-free.dev
⚠️ Verify: 1) API is running (python api/main.py)
⚠️ Verify: 2) Ngrok is running (ngrok http 8000)
⚠️ Verify: 3) URL in .env matches ngrok URL
```

