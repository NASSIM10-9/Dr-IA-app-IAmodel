# Technologies Utilisées dans le Projet Medical Chatbot

## 📋 Table des Matières
1. [Backend - Framework & Serveur](#backend---framework--serveur)
2. [Backend - Intelligence Artificielle & Machine Learning](#backend---intelligence-artificielle--machine-learning)
3. [Backend - Base de Données](#backend---base-de-données)
4. [Backend - Authentification & Sécurité](#backend---authentification--sécurité)
5. [Backend - Traitement de Données](#backend---traitement-de-données)
6. [Backend - APIs Externes](#backend---apis-externes)
7. [Frontend - Framework Mobile](#frontend---framework-mobile)
8. [Frontend - UI/UX](#frontend---uiux)
9. [Frontend - Services & Intégrations](#frontend---services--intégrations)
10. [DevOps & Outils de Développement](#devops--outils-de-développement)
11. [Services Externes & APIs](#services-externes--apis)

---

## Backend - Framework & Serveur

### Framework Web
- **FastAPI** (≥0.104.1) - Framework web moderne et rapide pour Python
- **Uvicorn** (≥0.24.0) - Serveur ASGI pour FastAPI
- **Python** (3.9+) - Langage de programmation principal

### Utilitaires
- **python-multipart** (≥0.0.6) - Gestion des uploads de fichiers
- **python-dotenv** (≥1.0.0) - Gestion des variables d'environnement
- **Pydantic** (≥2.5.0) - Validation de données et modèles

---

## Backend - Intelligence Artificielle & Machine Learning

### Frameworks ML
- **TensorFlow** (≥2.17.0) - Framework de deep learning
  - **TensorFlow Keras** - API haut niveau pour TensorFlow
  - **ResNet50** - Architecture de réseau neuronal pré-entraîné
- **PyTorch** (≥2.1.0) - Framework de deep learning alternatif
- **Transformers** (≥4.35.0) - Bibliothèque Hugging Face pour modèles NLP
- **Hugging Face Hub** (≥0.23.0) - Accès aux modèles pré-entraînés

### RAG (Retrieval-Augmented Generation)
- **LangChain** (≥0.1.0) - Framework pour applications LLM
- **LangChain Community** (≥0.0.20) - Extensions communautaires
- **LangChain HuggingFace** (≥0.0.3) - Intégration Hugging Face
- **LangChain Chroma** (≥0.1.0) - Intégration avec ChromaDB
- **LangChain Groq** (≥0.0.1) - Intégration avec Groq API

### Embeddings & Vectorisation
- **Sentence Transformers** (≥3.0.1) - Modèles pour embeddings de texte
- **ChromaDB** (≥0.4.0) - Base de données vectorielle
- **HuggingFace Embeddings** - Modèles d'embeddings

### LLM (Large Language Models)
- **Groq API** - Service d'inférence LLM ultra-rapide
  - Modèles supportés : Llama 3.1, Gemma, etc.

### Détection de Langue
- **langdetect** (≥1.0.9) - Détection automatique de langue

### Optimisation ML
- **Accelerate** (≥0.25.0) - Accélération des modèles
- **Safetensors** (≥0.4.1) - Format sécurisé pour les tenseurs
- **Tokenizers** (≥0.15.0) - Tokenisation rapide

---

## Backend - Base de Données

### Base de Données Relationnelle
- **SQLite** - Base de données SQL embarquée
- **SQLAlchemy** (≥2.0.0) - ORM (Object-Relational Mapping) pour Python

### Base de Données Vectorielle
- **ChromaDB** (≥0.4.0) - Base de données vectorielle pour RAG
  - Stockage des embeddings
  - Recherche sémantique

---

## Backend - Authentification & Sécurité

### Authentification
- **Passlib** (≥1.7.4) - Hachage de mots de passe
  - **bcrypt** - Algorithme de hachage
- **python-jose** (≥3.3.0) - JWT (JSON Web Tokens)
  - **cryptography** - Support cryptographique
- **HTTPBearer** - Authentification Bearer Token

### Sécurité
- **CORS Middleware** - Gestion Cross-Origin Resource Sharing

---

## Backend - Traitement de Données

### Calcul Scientifique
- **NumPy** (≥1.26.4) - Calcul numérique
- **Pandas** (≥2.2.2) - Manipulation de données
- **scikit-learn** (≥1.5.1) - Machine learning classique

### Traitement d'Images
- **Pillow (PIL)** (≥10.4.0) - Traitement d'images
- **OpenCV** (implicite via TensorFlow) - Vision par ordinateur

### Requêtes HTTP
- **Requests** (≥2.31.0) - Client HTTP Python

---

## Backend - APIs Externes

### Géolocalisation
- **OpenStreetMap Overpass API** - Recherche de lieux médicaux
  - Serveurs : overpass-api.de, overpass.kumi.systems, overpass.openstreetmap.fr
- **IP Geolocation Services** - Détection de localisation par IP
  - ipapi.co
  - api.myip.com
  - ip.seeip.org

---

## Frontend - Framework Mobile

### Framework Principal
- **Flutter** (SDK ≥3.2.1) - Framework de développement mobile
- **Dart** (≥3.2.1) - Langage de programmation Flutter

### Architecture
- **BLoC Pattern** (bloc ^9.0.0) - Gestion d'état
- **flutter_bloc** (^9.1.1) - Implémentation BLoC pour Flutter

---

## Frontend - UI/UX

### Navigation & Interface
- **animated_bottom_navigation_bar** (^1.3.0) - Barre de navigation animée
- **easy_stepper** (^0.8.3) - Indicateur de progression
- **skeletonizer** (^2.1.0) - Effets de chargement skeleton
- **loading_indicator** (^3.1.1) - Indicateurs de chargement

### Animations
- **lottie** (^2.7.0) - Animations Lottie
- **avatar_glow** (^3.0.1) - Effets de lueur sur avatars

### Images & Assets
- **cached_network_image** (^3.3.1) - Cache d'images réseau
- **flutter_svg** (^2.0.10+1) - Support SVG
- **image_picker** (^1.0.4) - Sélection d'images

### Textes & Polices
- **formatted_text** (^4.0.1) - Formatage de texte avancé
- **intl** (^0.20.2) - Internationalisation
- **flutter_localizations** - Localisations Flutter

### Layout & Responsive
- **flutter_screenutil** (^5.9.0) - Adaptation multi-écrans
- **gap** (^3.0.1) - Espacement

### Composants UI
- **dropdown_button2** (^2.3.6) - Menu déroulant amélioré
- **search_choices** (^2.0.0) - Recherche dans listes
- **modal_progress_hud_nsn** (^0.5.1) - Modales de progression

---

## Frontend - Services & Intégrations

### Authentification
- **firebase_auth** (^5.5.4) - Authentification Firebase
- **firebase_core** (^3.13.1) - Core Firebase
- **google_sign_in** (^6.1.6) - Connexion Google
- **flutter_facebook_auth** (^7.1.2) - Connexion Facebook
- **sign_in_with_apple** (^7.0.1) - Connexion Apple

### Base de Données Cloud
- **cloud_firestore** (^5.6.8) - Base de données NoSQL Firebase

### Stockage Local
- **shared_preferences** (^2.2.2) - Stockage clé-valeur
- **hive** (^2.2.3) - Base de données NoSQL locale
- **hive_flutter** (^1.1.0) - Intégration Hive pour Flutter
- **path_provider** (^2.1.3) - Chemins de fichiers système

### Réseau & API
- **dio** (^5.4.0) - Client HTTP avancé
- **http** (^1.1.0) - Client HTTP simple
- **flutter_dotenv** (^5.1.0) - Variables d'environnement

### Géolocalisation & Cartes
- **google_maps_flutter** (^2.5.3) - Cartes Google Maps
- **flutter_map** (^7.0.2) - Cartes OpenStreetMap
- **latlong2** (^0.9.1) - Calculs géographiques
- **location** (^5.0.3) - Géolocalisation GPS
- **geocoding** (^3.0.0) - Géocodage adresses
- **flutter_polyline_points** (^2.0.0) - Traçage de routes

### Multimédia
- **flutter_tts** (^4.2.3) - Text-to-Speech
- **speech_to_text** (^7.0.0) - Speech-to-Text

### Fichiers
- **file_picker** (^8.0.0+1) - Sélection de fichiers
- **open_filex** (^4.7.0) - Ouverture de fichiers
- **share_plus** (^11.0.0) - Partage de contenu

### Web & Navigation
- **webview_flutter** (^4.10.0) - Affichage web
- **url_launcher** (^6.2.4) - Lancement d'URLs

### NFC
- **flutter_nfc_kit** (^3.6.0) - Communication NFC

### Permissions & Système
- **permission_handler** (^12.0.0+1) - Gestion des permissions
- **device_info_plus** (^11.3.0) - Informations sur l'appareil

### Utilitaires
- **uuid** (^4.3.3) - Génération d'UUID
- **meta** (^1.10.0) - Annotations Dart

### IA Générative
- **google_generative_ai** (^0.4.3) - Google Gemini AI

---

## DevOps & Outils de Développement

### Conteneurisation
- **Docker** - Conteneurisation de l'application
  - Image de base : Python 3.9-slim
  - Port exposé : 8000

### Build Tools
- **build_runner** (^2.4.11) - Génération de code Dart
- **hive_generator** (^2.0.1) - Génération de code Hive

### Linting & Formatting
- **flutter_lints** (^5.0.0) - Règles de linting Flutter

### Icons & Assets
- **flutter_launcher_icons** (^0.14.3) - Génération d'icônes d'application

### Tests
- **flutter_test** - Framework de test Flutter

---

## Services Externes & APIs

### Services Cloud
- **Groq API** - Service d'inférence LLM
- **Firebase** - Backend as a Service
  - Authentication
  - Firestore
- **Google Services**
  - Google Maps API
  - Google Sign-In
  - Google Generative AI (Gemini)

### APIs Open Source
- **OpenStreetMap** - Données géographiques
  - Overpass API - Requêtes de données
- **Hugging Face** - Modèles ML pré-entraînés
  - Modèles d'embeddings
  - Transformers

### Services de Géolocalisation
- **IP Geolocation APIs**
  - ipapi.co
  - api.myip.com
  - seeip.org

---

## Résumé par Catégorie

### Backend (Python)
- **Framework** : FastAPI, Uvicorn
- **ML/AI** : TensorFlow, PyTorch, LangChain, ChromaDB
- **Base de données** : SQLite, SQLAlchemy
- **Auth** : JWT, bcrypt
- **Traitement** : NumPy, Pandas, Pillow

### Frontend (Flutter/Dart)
- **Framework** : Flutter, Dart
- **Architecture** : BLoC Pattern
- **UI** : Material Design, animations Lottie
- **Services** : Firebase, Google Maps, Dio
- **Stockage** : Hive, SharedPreferences

### Infrastructure
- **Conteneurisation** : Docker
- **APIs Externes** : Groq, Firebase, OpenStreetMap
- **Géolocalisation** : Google Maps, OSM

---

## Versions Clés

- **Python** : 3.9+
- **Flutter SDK** : ≥3.2.1
- **Dart** : ≥3.2.1
- **TensorFlow** : 2.17.0
- **FastAPI** : ≥0.104.1
- **SQLAlchemy** : ≥2.0.0

---

*Document généré automatiquement à partir de l'analyse du projet*

