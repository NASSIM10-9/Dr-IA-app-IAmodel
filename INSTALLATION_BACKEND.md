# 📦 INSTALLATION DU BACKEND

## 🚀 Installation rapide

### 1. Installer les dépendances

```bash
cd api
pip install -r requirements.txt
```

### 2. Démarrer l'API

```bash
python main.py
```

L'API sera accessible sur `http://localhost:8000`

## 📋 Dépendances installées

- **FastAPI** - Framework web
- **SQLAlchemy** - ORM pour la base de données
- **Passlib** - Hachage des mots de passe (bcrypt)
- **Python-JOSE** - Tokens JWT
- **Uvicorn** - Serveur ASGI

## 🗄️ Base de données

La base de données SQLite est créée automatiquement dans `database.db` au premier démarrage.

### Tables créées :
- `users` - Utilisateurs
- `doctors` - Médecins (depuis OpenStreetMap)
- `reservations` - Réservations

## 🔧 Configuration

### Variables d'environnement

Créez un fichier `.env` dans le dossier `api/` :

```env
SECRET_KEY=votre-cle-secrete-changez-en-production
GROQ_MODEL=llama-3.1-8b-instant
```

**⚠️ IMPORTANT**: Changez `SECRET_KEY` en production !

## 📚 Documentation API

Une fois l'API démarrée, accédez à la documentation interactive :

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🧪 Test des endpoints

### Test avec curl

#### Signup
```bash
curl -X POST "http://localhost:8000/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123",
    "full_name": "Test User"
  }'
```

#### Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

#### Get Profile (avec token)
```bash
curl -X GET "http://localhost:8000/auth/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

#### Get Nearby Doctors
```bash
curl -X GET "http://localhost:8000/doctors/nearby?lat=48.8566&lon=2.3522&radius=5000"
```

#### Create Reservation (avec token)
```bash
curl -X POST "http://localhost:8000/reservations" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "doctor_id": 1,
    "appointment_date": "2024-12-25",
    "appointment_time": "14:30",
    "reason": "Consultation générale"
  }'
```

## ✅ Vérification

### Vérifier que l'API fonctionne

```bash
curl http://localhost:8000/health
```

Vous devriez recevoir :
```json
{
  "status": "healthy",
  "model_available": true,
  "vectorstore_ready": true,
  "timestamp": 1234567890.123
}
```

## 🐛 Dépannage

### Erreur: "Module not found"

Installez les dépendances :
```bash
pip install -r requirements.txt
```

### Erreur: "Database locked"

Fermez toutes les connexions à la base de données et redémarrez l'API.

### Erreur: "Port already in use"

Changez le port dans `main.py` :
```python
uvicorn.run(app, host="0.0.0.0", port=8001)
```

## 📝 Prochaines étapes

1. ✅ Backend installé et démarré
2. ⏳ Créer les services Flutter pour appeler les endpoints
3. ⏳ Intégrer l'authentification dans l'application Flutter
4. ⏳ Créer l'interface de réservation dans l'application Flutter

