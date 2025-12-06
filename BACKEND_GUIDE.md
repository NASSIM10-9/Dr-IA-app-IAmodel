# 🚀 GUIDE BACKEND - Authentification et Réservation

## ✅ Fonctionnalités implémentées

### 1. Authentification
- ✅ **Signup** (`POST /auth/signup`) - Créer un nouveau compte
- ✅ **Login** (`POST /auth/login`) - Se connecter
- ✅ **Get Profile** (`GET /auth/me`) - Récupérer le profil de l'utilisateur connecté
- ✅ **Update Profile** (`PUT /auth/profile`) - Modifier le profil

### 2. Réservation de médecins
- ✅ **Get Nearby Doctors** (`GET /doctors/nearby`) - Trouver les médecins proches (OpenStreetMap)
- ✅ **Create Reservation** (`POST /reservations`) - Créer une réservation
- ✅ **Get My Reservations** (`GET /reservations`) - Récupérer toutes les réservations
- ✅ **Cancel Reservation** (`PUT /reservations/{id}/cancel`) - Annuler une réservation

## 📋 Base de données

La base de données SQLite est créée automatiquement dans `database.db` avec les tables :
- `users` - Utilisateurs
- `doctors` - Médecins (depuis OpenStreetMap)
- `reservations` - Réservations

## 🔧 Installation

### 1. Installer les dépendances

```bash
cd api
pip install -r requirements.txt
```

### 2. Initialiser la base de données

La base de données est initialisée automatiquement au démarrage de l'API.

### 3. Démarrer l'API

```bash
python main.py
```

## 📝 Endpoints détaillés

### Authentification

#### POST /auth/signup
Créer un nouveau compte utilisateur.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe"
}
```

**Response:**
```json
{
  "message": "Compte créé avec succès",
  "user_id": 1,
  "email": "user@example.com",
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

#### POST /auth/login
Se connecter avec email et mot de passe.

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "full_name": "John Doe",
    "phone": null,
    "date_of_birth": null,
    "address": null
  }
}
```

#### GET /auth/me
Récupérer les informations de l'utilisateur connecté.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "full_name": "John Doe",
  "phone": "+33123456789",
  "date_of_birth": "1990-01-01",
  "address": "123 Rue Example, Paris",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

#### PUT /auth/profile
Mettre à jour le profil de l'utilisateur.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "full_name": "John Doe Updated",
  "phone": "+33123456789",
  "date_of_birth": "1990-01-01",
  "address": "123 Rue Example, Paris"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "full_name": "John Doe Updated",
  "phone": "+33123456789",
  "date_of_birth": "1990-01-01",
  "address": "123 Rue Example, Paris",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T12:00:00"
}
```

### Réservations

#### GET /doctors/nearby
Trouver les médecins proches depuis OpenStreetMap.

**Query Parameters:**
- `lat` (float) - Latitude de l'utilisateur
- `lon` (float) - Longitude de l'utilisateur
- `radius` (int, optional) - Rayon de recherche en mètres (défaut: 5000)

**Response:**
```json
[
  {
    "id": 1,
    "name": "Dr. Smith",
    "specialty": "General Practitioner",
    "address": "123 Rue Example, Paris",
    "latitude": 48.8566,
    "longitude": 2.3522,
    "phone": "+33123456789",
    "website": "https://example.com",
    "distance": 1.5
  }
]
```

#### POST /reservations
Créer une nouvelle réservation.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request:**
```json
{
  "doctor_id": 1,
  "appointment_date": "2024-12-25",
  "appointment_time": "14:30",
  "reason": "Consultation générale"
}
```

**Response:**
```json
{
  "id": 1,
  "user_id": 1,
  "doctor_id": 1,
  "doctor_name": "Dr. Smith",
  "doctor_specialty": "General Practitioner",
  "doctor_address": "123 Rue Example, Paris",
  "appointment_date": "2024-12-25T14:30:00",
  "appointment_time": "14:30",
  "reason": "Consultation générale",
  "status": "pending",
  "created_at": "2024-01-01T00:00:00"
}
```

#### GET /reservations
Récupérer toutes les réservations de l'utilisateur.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "doctor_id": 1,
    "doctor_name": "Dr. Smith",
    "doctor_specialty": "General Practitioner",
    "doctor_address": "123 Rue Example, Paris",
    "appointment_date": "2024-12-25T14:30:00",
    "appointment_time": "14:30",
    "reason": "Consultation générale",
    "status": "pending",
    "created_at": "2024-01-01T00:00:00"
  }
]
```

#### PUT /reservations/{reservation_id}/cancel
Annuler une réservation.

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:**
```json
{
  "message": "Réservation annulée avec succès"
}
```

## 🔐 Sécurité

- Les mots de passe sont hashés avec bcrypt
- Les tokens JWT sont utilisés pour l'authentification
- Les tokens expirent après 30 jours
- Tous les endpoints de réservation nécessitent une authentification

## 🗺️ Intégration OpenStreetMap

Les médecins sont récupérés depuis OpenStreetMap via l'API Overpass et stockés dans la base de données pour éviter les requêtes répétées.

## 📱 Prochaines étapes

1. Créer les services Flutter pour appeler ces endpoints
2. Intégrer l'authentification dans l'application Flutter
3. Créer l'interface de réservation dans l'application Flutter
4. Ajouter la gestion des réservations dans l'écran des médecins

## 🧪 Test des endpoints

Vous pouvez tester les endpoints avec :
- **Postman**
- **curl**
- **Thunder Client** (VS Code)
- **Swagger UI** (disponible à `http://localhost:8000/docs`)

## 📚 Documentation API

La documentation interactive est disponible à :
```
http://localhost:8000/docs
```

