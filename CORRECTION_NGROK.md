# ⚠️ Correction Requise : Port Ngrok

## Problème Détecté

Votre ngrok redirige vers le **port 80** :
```
Forwarding    https://shae-irreverent-amee.ngrok-free.dev -> http://localhost:80
```

Mais votre API FastAPI tourne sur le **port 8000** !

## ✅ Solution Rapide

### Étape 1 : Arrêter ngrok
Appuyez sur `Ctrl+C` dans le terminal où ngrok tourne.

### Étape 2 : Redémarrer ngrok avec le bon port
```bash
ngrok http 8000
```

Vous obtiendrez une nouvelle URL, par exemple :
```
Forwarding    https://nouvelle-url.ngrok-free.dev -> http://localhost:8000
```

### Étape 3 : Mettre à jour le fichier .env

Créez ou modifiez `Dr.Ai-main/Dr.Ai-main/.env` :

```env
MEDICAL_CHAT_API_BASE_URL=https://votre-nouvelle-url.ngrok-free.dev
```

Remplacez `votre-nouvelle-url.ngrok-free.dev` par l'URL que ngrok vous donne.

### Étape 4 : Redémarrer l'application Flutter

```bash
cd Dr.Ai-main/Dr.Ai-main
flutter run
```

## 🎯 Résultat

Une fois corrigé, votre application pourra se connecter à votre API depuis **n'importe quel réseau** (Wi-Fi, 4G, etc.) sans reconfiguration !

## 📝 Note Importante

**Avec le plan gratuit de ngrok :**
- L'URL change à chaque redémarrage de ngrok
- Vous devrez mettre à jour le `.env` à chaque fois
- Ou utilisez le système de détection automatique (il trouvera la nouvelle URL)

**Avec un plan payant :**
- Vous pouvez avoir une URL fixe (domaine personnalisé)
- Plus besoin de mettre à jour le `.env`

## 🔍 Vérification

Pour vérifier que tout fonctionne :

1. **Démarrer l'API :**
   ```bash
   cd api
   python main.py
   ```

2. **Démarrer ngrok (dans un autre terminal) :**
   ```bash
   ngrok http 8000
   ```

3. **Tester l'URL ngrok :**
   ```bash
   curl https://votre-url.ngrok-free.dev/health
   ```

4. **Ouvrir l'application Flutter** - elle devrait se connecter automatiquement !

