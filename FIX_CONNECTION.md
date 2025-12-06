# 🔧 GUIDE DE RÉSOLUTION - Connexion Téléphone ↔ API

## ❌ Problème identifié

Le fichier `.env` contient `http://localhost:8000`, ce qui **ne fonctionne pas depuis un téléphone**.

`localhost` fait référence à l'appareil lui-même. Depuis un téléphone, `localhost` = le téléphone, pas votre PC.

## ✅ Solutions

### Option 1: Utiliser Ngrok (RECOMMANDÉ - fonctionne partout)

1. **Démarrer l'API Flask** (si pas déjà fait):
   ```bash
   cd api
   python main.py
   ```

2. **Démarrer ngrok** (dans un nouveau terminal):
   ```bash
   ngrok http 8000
   ```

3. **Copier l'URL ngrok** (ex: `https://xxxx-xxxx-xxxx.ngrok-free.dev`)

4. **Mettre à jour le fichier `.env`**:
   ```
   MEDICAL_CHAT_API_BASE_URL=https://xxxx-xxxx-xxxx.ngrok-free.dev
   ```
   ⚠️ **IMPORTANT**: Remplacez `xxxx-xxxx-xxxx` par votre vraie URL ngrok!

5. **Redémarrer l'application Flutter**:
   ```bash
   flutter run
   ```

### Option 2: Utiliser l'IP locale (même réseau Wi-Fi uniquement)

1. **Trouver l'IP locale de votre PC**:
   - Windows: Ouvrir PowerShell et taper `ipconfig`
   - Chercher "IPv4 Address" (ex: `192.168.1.25`)

2. **Mettre à jour le fichier `.env`**:
   ```
   MEDICAL_CHAT_API_BASE_URL=http://192.168.1.25:8000
   ```
   ⚠️ Remplacez `192.168.1.25` par votre vraie IP!

3. **Vérifier que le téléphone et le PC sont sur le même Wi-Fi**

4. **Redémarrer l'application Flutter**

## 🧪 Vérification

Exécutez le script de diagnostic:
```bash
python diagnose_connection.py
```

Ce script va:
- ✅ Vérifier si ngrok est actif
- ✅ Tester les connexions
- ✅ Mettre à jour automatiquement le `.env` si possible

## 📱 Test depuis le téléphone

1. Ouvrir l'application Flutter
2. Aller dans le chat
3. Envoyer un message
4. Vérifier les logs dans la console Flutter

Si ça ne marche toujours pas, vérifiez les logs:
```bash
flutter run --verbose
```

## 🔍 Logs à vérifier

Dans les logs Flutter, cherchez:
- `📤 Sending chat message to: ...` - L'URL utilisée
- `✅ Chat response received` - Succès
- `❌ Dio error` - Erreur de connexion

## ⚠️ Erreurs courantes

### "Connection refused"
- L'API Flask n'est pas démarrée → `python api/main.py`

### "Connection timeout"
- Mauvaise URL dans `.env` → Vérifier l'URL ngrok ou l'IP
- Firewall bloque la connexion → Désactiver temporairement

### "Ngrok warning page"
- Normal avec le plan gratuit
- L'application envoie déjà le header `ngrok-skip-browser-warning: true`

## 🚀 Solution rapide (automatique)

Le script `diagnose_connection.py` peut mettre à jour automatiquement le `.env`:

```bash
python diagnose_connection.py
```

Il détectera ngrok ou l'IP locale et mettra à jour le fichier.

