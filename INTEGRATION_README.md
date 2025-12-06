# 🏥 Intégration Chatbot Médical dans Flutter Dr.Ai

Ce document décrit l'intégration complète de votre chatbot médical Python dans l'application Flutter Dr.Ai.

## 📋 Vue d'ensemble

L'intégration transforme votre application Streamlit en une API FastAPI qui communique avec l'application Flutter, ajoutant des fonctionnalités avancées de :

- **Chat médical avec RAG** (Retrieval Augmented Generation)
- **Analyse d'images de lésions cutanées** (classification ML)
- **Recherche de lieux médicaux** (pharmacies, hôpitaux, cliniques)
- **Géolocalisation automatique**

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Flutter App   │◄──►│   FastAPI       │◄──►│   ML Models     │
│   (Dr.Ai)       │    │   (Python)      │    │   (TensorFlow)  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Hive DB       │    │   ChromaDB      │    │   OpenStreetMap │
│   (Local)       │    │   (Vector)      │    │   (Places)      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🚀 Installation et Configuration

### 1. Prérequis

- Python 3.9+
- Flutter 3.2.1+
- Docker (optionnel)
- Clé API Groq
- Clé API Google Maps

### 2. Configuration de l'API Python

```bash
# Naviguer vers le dossier API
cd api/

# Installer les dépendances
pip install -r requirements.txt

# Configurer les variables d'environnement
cp .env.example .env
# Éditer .env avec vos clés API

# Démarrer l'API
python start_api.py
```

### 3. Configuration de l'application Flutter

```bash
# Naviguer vers l'application Flutter
cd Dr.Ai-main/Dr.Ai-main/

# Installer les dépendances
flutter pub get

# Configurer les variables d'environnement
# Copier .env.example vers .env et configurer

# Générer les adaptateurs Hive
flutter packages pub run build_runner build

# Lancer l'application
flutter run
```

## 📁 Structure des Fichiers

### API Python (`api/`)
```
api/
├── main.py                 # API FastAPI principale
├── config.py              # Configuration
├── requirements.txt       # Dépendances Python
├── Dockerfile            # Containerisation
├── start_api.py          # Script de démarrage
└── test_api.py           # Tests de l'API
```

### Application Flutter (`Dr.Ai-main/Dr.Ai-main/`)
```
lib/
├── data/source/remote/
│   └── medical_chat_api_service.dart  # Service API
├── data/source/local/
│   ├── medical_place_model.dart       # Modèle lieux médicaux
│   └── image_analysis_model.dart      # Modèle analyse d'images
├── controller/chat/
│   └── chat_cubit.dart               # Contrôleur étendu
└── view/screen/chat/
    ├── image_analysis_screen.dart    # Écran analyse d'images
    └── medical_places_screen.dart    # Écran lieux médicaux
```

## 🔧 Fonctionnalités Intégrées

### 1. Chat Médical avec RAG
- **Endpoint**: `POST /chat`
- **Fonctionnalité**: Chat intelligent avec base de connaissances médicales
- **Intégration**: `ChatCubit.sendMedicalMessage()`

### 2. Analyse d'Images de Lésions Cutanées
- **Endpoint**: `POST /analyze-image`
- **Fonctionnalité**: Classification de 7 types de lésions cutanées
- **Intégration**: `ChatCubit.analyzeImage()`

### 3. Recherche de Lieux Médicaux
- **Endpoint**: `POST /find-medical-places`
- **Fonctionnalité**: Recherche de pharmacies, hôpitaux, cliniques
- **Intégration**: `ChatCubit.findMedicalPlaces()`

### 4. Géolocalisation
- **Endpoint**: `GET /location/ip`
- **Fonctionnalité**: Détection automatique de la localisation
- **Intégration**: `ChatCubit.updateUserLocation()`

## 🎯 Utilisation

### Dans l'Application Flutter

1. **Chat Médical**:
   - Ouvrir l'écran de chat
   - Basculer vers l'API médicale (icône dans l'AppBar)
   - Poser des questions médicales

2. **Analyse d'Images**:
   - Cliquer sur l'icône caméra dans le chat
   - Ou naviguer vers l'écran d'analyse d'images
   - Prendre une photo ou sélectionner depuis la galerie

3. **Recherche de Lieux**:
   - Cliquer sur l'icône hôpital dans l'AppBar
   - Ajuster le rayon de recherche
   - Sélectionner les types de lieux
   - Lancer la recherche

## 🧪 Tests

### Tests de l'API Python
```bash
cd api/
python test_api.py
```

### Tests Flutter
```bash
cd Dr.Ai-main/Dr.Ai-main/
flutter test test/integration_test.dart
```

## 🐳 Déploiement avec Docker

### API Python
```bash
cd api/
docker build -t medical-chat-api .
docker run -p 8000:8000 medical-chat-api
```

### Application Flutter
```bash
cd Dr.Ai-main/Dr.Ai-main/
flutter build apk --release
# Ou pour iOS
flutter build ios --release
```

## 🔒 Sécurité

- **CORS**: Configuré pour les domaines autorisés
- **Validation**: Validation des données avec Pydantic
- **Rate Limiting**: À implémenter pour la production
- **HTTPS**: Recommandé pour la production

## 📊 Monitoring

- **Health Check**: `GET /health`
- **Logs**: Configuration via `LOG_LEVEL`
- **Métriques**: À implémenter avec Prometheus/Grafana

## 🚨 Dépannage

### Problèmes Courants

1. **API non accessible**:
   - Vérifier que l'API est démarrée
   - Vérifier l'URL dans `MEDICAL_CHAT_API_BASE_URL`

2. **Modèle ML non trouvé**:
   - Vérifier le chemin du modèle dans `KERAS_MODEL_PATH`
   - S'assurer que le modèle est présent

3. **Base vectorielle vide**:
   - Exécuter `python src/ingest.py`
   - Vérifier le répertoire `new_chroma_db`

4. **Erreurs de géolocalisation**:
   - Vérifier les permissions de localisation
   - Tester avec la localisation par IP

## 🔄 Mise à Jour

### API Python
```bash
cd api/
git pull
pip install -r requirements.txt
python start_api.py
```

### Application Flutter
```bash
cd Dr.Ai-main/Dr.Ai-main/
git pull
flutter pub get
flutter packages pub run build_runner build
flutter run
```

## 📞 Support

Pour toute question ou problème :
1. Vérifier les logs de l'API
2. Consulter la documentation FastAPI : `http://localhost:8000/docs`
3. Tester les endpoints individuellement
4. Vérifier la configuration des variables d'environnement

## 🎉 Conclusion

L'intégration est maintenant complète ! Votre application Flutter Dr.Ai dispose maintenant de toutes les fonctionnalités avancées de votre chatbot médical Python, avec une interface utilisateur moderne et intuitive.

Les fonctionnalités principales incluent :
- ✅ Chat médical intelligent avec RAG
- ✅ Analyse d'images de lésions cutanées
- ✅ Recherche de lieux médicaux
- ✅ Géolocalisation automatique
- ✅ Interface utilisateur intuitive
- ✅ Stockage local des données
- ✅ Tests d'intégration
- ✅ Documentation complète
