# Configuration Ngrok pour Accès Multi-Réseau

## ✅ Votre Configuration Actuelle

Vous avez ngrok configuré avec l'URL :
```
https://shae-irreverent-amee.ngrok-free.dev -> http://localhost:80
```

## ⚠️ Problème Détecté

Votre ngrok redirige vers le **port 80**, mais votre API FastAPI tourne sur le **port 8000**.

## 🔧 Solution : Corriger la Redirection Ngrok

### Option 1 : Redémarrer ngrok avec le bon port (Recommandé)

Arrêtez ngrok (Ctrl+C) et redémarrez-le avec le port 8000 :

```bash
ngrok http 8000
```

Vous obtiendrez une nouvelle URL, par exemple :
```
Forwarding    https://nouvelle-url.ngrok-free.dev -> http://localhost:8000
```

### Option 2 : Utiliser votre URL actuelle (si vous changez le port de l'API)

Si vous voulez garder votre URL actuelle, modifiez `api/main.py` :

```python
# À la fin du fichier, changer :
uvicorn.run(app, host="0.0.0.0", port=80)  # Au lieu de 8000
```

⚠️ **Note :** Le port 80 nécessite souvent des droits administrateur.

## 📝 Configuration dans l'Application Flutter

Une fois que vous avez la bonne URL ngrok, mettez-la dans votre fichier `.env` :

### 1. Créer/Modifier le fichier `.env`

Dans `Dr.Ai-main/Dr.Ai-main/.env` :

```env
MEDICAL_CHAT_API_BASE_URL=https://shae-irreverent-amee.ngrok-free.dev
```

**OU** si vous avez redémarré ngrok avec le port 8000 :

```env
MEDICAL_CHAT_API_BASE_URL=https://votre-nouvelle-url.ngrok-free.dev
```

### 2. Redémarrer l'Application Flutter

```bash
flutter run
```

## 🚀 Utilisation

### Démarrer le Serveur

**Terminal 1 - API Backend :**
```bash
cd api
python main.py
```

**Terminal 2 - Ngrok :**
```bash
ngrok http 8000
```

### Tester la Connexion

1. **Vérifier que l'API fonctionne localement :**
   ```bash
   curl http://localhost:8000/health
   ```

2. **Vérifier que ngrok fonctionne :**
   ```bash
   curl https://votre-url.ngrok-free.dev/health
   ```

3. **Tester depuis votre téléphone :**
   - Ouvrez l'application Flutter
   - Le système détectera automatiquement l'URL ngrok
   - Testez le chat

## 🔒 Sécurité avec Ngrok Free

Avec le plan gratuit de ngrok, vous devrez peut-être :
- Cliquer sur "Visit Site" la première fois (page d'avertissement ngrok)
- Ou utiliser l'header `ngrok-skip-browser-warning` dans les requêtes

Si vous rencontrez des problèmes, ajoutez ce header dans `api/main.py` :

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*", "ngrok-skip-browser-warning"],  # Ajouter ce header
)
```

## 📱 Avantages de Ngrok

✅ **Fonctionne depuis n'importe quel réseau** (Wi-Fi, 4G, etc.)  
✅ **URL stable** (tant que ngrok tourne)  
✅ **HTTPS automatique**  
✅ **Pas besoin de configurer le firewall**  
✅ **Idéal pour le développement et les tests**

## ⚠️ Limitations du Plan Gratuit

- URL change à chaque redémarrage de ngrok
- Limite de connexions
- Page d'avertissement possible

## 💡 Alternative : Plan Payant Ngrok

Avec un plan payant, vous pouvez :
- Avoir une URL fixe (domaine personnalisé)
- Pas de limite de connexions
- Pas de page d'avertissement

## 🎯 Résultat Final

Une fois configuré, votre application Flutter pourra se connecter à votre API depuis :
- ✅ N'importe quel Wi-Fi
- ✅ Données mobiles (4G/5G)
- ✅ N'importe où dans le monde
- ✅ Sans reconfiguration

Plus besoin de changer l'IP à chaque changement de réseau ! 🚀

