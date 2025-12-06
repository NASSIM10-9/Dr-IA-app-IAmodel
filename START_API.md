# 🚀 GUIDE DE DÉMARRAGE - API Flask + Ngrok

## ⚠️ PROBLÈME ACTUEL

Le diagnostic montre que :
1. ❌ Ngrok redirige vers le port **80** au lieu de **8000**
2. ❌ L'API Flask ne répond pas (timeout)

## ✅ SOLUTION - Démarrer correctement

### Étape 1: Démarrer l'API Flask

Ouvrez un terminal et exécutez :

```bash
cd api
python main.py
```

Vous devriez voir :
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**⚠️ IMPORTANT**: Gardez ce terminal ouvert !

### Étape 2: Démarrer Ngrok (dans un NOUVEAU terminal)

Ouvrez un **nouveau terminal** (laissez l'API Flask tourner) et exécutez :

```bash
ngrok http 8000
```

**⚠️ IMPORTANT**: 
- Utilisez le port **8000** (pas 80!)
- Gardez ce terminal ouvert aussi

Vous devriez voir :
```
Forwarding  https://xxxx-xxxx-xxxx.ngrok-free.dev -> http://localhost:8000
```

### Étape 3: Mettre à jour le fichier .env

Une fois ngrok démarré, copiez l'URL ngrok (ex: `https://xxxx-xxxx-xxxx.ngrok-free.dev`)

Mettez à jour le fichier `.env` :
```
MEDICAL_CHAT_API_BASE_URL=https://xxxx-xxxx-xxxx.ngrok-free.dev
```

Ou utilisez le script automatique :
```bash
python update_env.py
```

### Étape 4: Vérifier la connexion

Exécutez le diagnostic :
```bash
python diagnose_connection.py
```

Vous devriez voir :
```
✅ Ngrok est actif
   URL publique: https://xxxx-xxxx-xxxx.ngrok-free.dev
   Redirige vers: http://localhost:8000
   ✅ Port correct

   Test: Ngrok (URL publique) (https://xxxx-xxxx-xxxx.ngrok-free.dev)
   ✅ Connexion réussie!
```

### Étape 5: Redémarrer l'application Flutter

```bash
cd Dr.Ai-main/Dr.Ai-main
flutter run
```

## 🔍 Vérifications

### Vérifier que l'API Flask est démarrée

Testez dans un navigateur ou avec curl :
```bash
curl http://localhost:8000/health
```

Vous devriez recevoir :
```json
{"status": "ok"}
```

### Vérifier que ngrok fonctionne

Testez l'URL ngrok :
```bash
curl https://xxxx-xxxx-xxxx.ngrok-free.dev/health
```

Vous devriez recevoir :
```json
{"status": "ok"}
```

## ❌ Erreurs courantes

### "Connection refused"
- L'API Flask n'est pas démarrée → Démarrer avec `python api/main.py`

### "Connection timeout"
- Ngrok redirige vers le mauvais port → Redémarrer avec `ngrok http 8000`
- L'API Flask n'est pas démarrée → Démarrer avec `python api/main.py`

### "Ngrok redirige vers le port 80"
- Arrêter ngrok (Ctrl+C)
- Redémarrer avec `ngrok http 8000` (pas 80!)

## 📝 Ordre de démarrage

1. **D'abord** : Démarrer l'API Flask (`python api/main.py`)
2. **Ensuite** : Démarrer ngrok (`ngrok http 8000`)
3. **Puis** : Mettre à jour le `.env` avec l'URL ngrok
4. **Enfin** : Redémarrer l'application Flutter

## 🎯 Solution rapide

Si vous avez déjà ngrok qui tourne sur le mauvais port :

1. Arrêter ngrok (Ctrl+C dans le terminal ngrok)
2. Redémarrer avec `ngrok http 8000`
3. Exécuter `python update_env.py` pour mettre à jour automatiquement
4. Redémarrer l'application Flutter

