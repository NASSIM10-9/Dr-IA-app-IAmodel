# 📺 AFFICHER LES LOGS DANS LE TERMINAL

## 🚀 Méthode rapide

### Option 1: Double-cliquer sur le script

Double-cliquez sur :
```
voir_logs_simple.bat
```

Cela va :
- ✅ Ouvrir un terminal
- ✅ Lancer l'application Flutter
- ✅ Afficher tous les logs en temps réel

### Option 2: Voir uniquement les logs API (filtrés)

Double-cliquez sur :
```
voir_logs_filtre.bat
```

Cela affiche uniquement les logs de connexion API (plus facile à lire).

## 💻 Méthode manuelle dans le terminal

### Étape 1: Ouvrir un terminal

- **PowerShell** : Clic droit → "Ouvrir PowerShell ici"
- **CMD** : Clic droit → "Ouvrir l'invite de commandes ici"

### Étape 2: Se placer dans le dossier de l'application

```bash
cd Dr.Ai-main\Dr.Ai-main
```

### Étape 3: Lancer l'application avec logs

```bash
flutter run --verbose
```

Les logs s'affichent en temps réel dans le terminal.

## 🔍 Filtrer les logs importants

### Voir uniquement les logs de connexion API

Dans le terminal, après avoir lancé `flutter run --verbose`, vous pouvez filtrer avec :

**PowerShell:**
```powershell
flutter run --verbose | Select-String -Pattern "API|Connection|Dio|📤|✅|❌|⚠️"
```

**CMD:**
```cmd
flutter run --verbose | findstr /C:"API" /C:"Connection" /C:"Dio" /C:"📤" /C:"✅" /C:"❌" /C:"⚠️"
```

### Utiliser le script filtré

Double-cliquez sur :
```
voir_logs_filtre.bat
```

## 📋 Logs importants à surveiller

### ✅ Connexion réussie
```
✅ API Connection Manager initialized: https://xxxx.ngrok-free.dev
📤 Sending chat message to: https://xxxx.ngrok-free.dev/chat
✅ Chat response received: 200
```

### ❌ Erreur de connexion
```
❌ Dio error: Connection timeout
⚠️ Connection error. Check if backend is running at ...
⚠️ Verify: 1) API is running (python api/main.py)
⚠️ Verify: 2) Ngrok is running (ngrok http 8000)
```

### 🔍 Initialisation
```
✅ MedicalChatApiService initialized
✅ API Connection Manager initialized: ...
```

## 🎯 Utilisation pratique

### Scénario: Vérifier pourquoi la connexion ne fonctionne pas

1. **Ouvrir un terminal** dans le dossier `chatbot2`

2. **Double-cliquer sur** `voir_logs_filtre.bat`
   - OU exécuter manuellement :
   ```bash
   cd Dr.Ai-main\Dr.Ai-main
   flutter run --verbose
   ```

3. **Envoyer un message** dans l'application sur votre téléphone

4. **Observer les logs** dans le terminal :
   - Si vous voyez `📤 Sending chat message to: ...` → La requête est envoyée
   - Si vous voyez `❌ Dio error: Connection timeout` → Problème de connexion
   - Si vous voyez `✅ Chat response received: 200` → Connexion réussie

## 📝 Exemple de sortie dans le terminal

```
========================================
  LOGS FLUTTER - FILTRES API
========================================

Affichage uniquement des logs de connexion API
Appuyez sur Ctrl+C pour arreter.

========================================

✅ API Connection Manager initialized: https://shae-irreverent-amee.ngrok-free.dev
✅ MedicalChatApiService initialized
📤 Sending chat message to: https://shae-irreverent-amee.ngrok-free.dev/chat
📤 Message: Bonjour...
✅ Chat response received: 200
```

## ⚠️ Astuce: Garder le terminal ouvert

- **Ne fermez pas le terminal** pendant que l'application tourne
- Les logs s'affichent en temps réel
- Appuyez sur **Ctrl+C** pour arrêter l'application et fermer les logs

## 🔧 Dépannage

### Les logs ne s'affichent pas

1. Vérifier que l'application est connectée :
   ```bash
   flutter devices
   ```

2. Vérifier que le téléphone est connecté (USB ou Wi-Fi)

3. Redémarrer l'application :
   ```bash
   flutter run --verbose
   ```

### Les logs sont trop nombreux

Utilisez le script filtré :
```
voir_logs_filtre.bat
```

Ou filtrez manuellement dans le terminal.

## 🎯 Résumé

**Pour afficher les logs dans le terminal :**

1. **Méthode simple** : Double-cliquez sur `voir_logs_simple.bat`
2. **Méthode filtrée** : Double-cliquez sur `voir_logs_filtre.bat`
3. **Méthode manuelle** : 
   ```bash
   cd Dr.Ai-main\Dr.Ai-main
   flutter run --verbose
   ```

Les logs s'affichent en temps réel pendant que vous utilisez l'application !

