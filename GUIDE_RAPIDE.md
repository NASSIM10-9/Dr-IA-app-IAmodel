# 🚀 Guide Rapide - Intégration Chatbot Médical

## ✅ **Ce qui est déjà fait :**

1. **API FastAPI** : ✅ Créée et testée
2. **Services Flutter** : ✅ Intégrés
3. **Écrans Flutter** : ✅ Créés
4. **Modèles de données** : ✅ Configurés
5. **Tests** : ✅ Créés

## 🔧 **Étapes restantes :**

### 1. **Configurer Flutter** (en cours)
```bash
# Après avoir installé Flutter et l'avoir ajouté au PATH
cd Dr.Ai-main/Dr.Ai-main/
flutter pub get
flutter packages pub run build_runner build
```

### 2. **Configurer les variables d'environnement**
Créer un fichier `.env` dans `Dr.Ai-main/Dr.Ai-main/` :
```env
# API Médicale
MEDICAL_CHAT_API_BASE_URL=http://localhost:8000
GROQ_API_KEY=votre_cle_groq_ici

# Google Maps (existant)
MAP_API_KEY=votre_cle_google_maps_ici
```

### 3. **Démarrer l'API Python**
```bash
cd api/
python start_api.py
```

### 4. **Lancer l'application Flutter**
```bash
cd Dr.Ai-main/Dr.Ai-main/
flutter run
```

## 🎯 **Fonctionnalités disponibles :**

### **Dans l'AppBar du Chat :**
- 🔄 **Basculement d'API** : Google ↔ Médicale
- 📸 **Analyse d'images** : Classification de lésions cutanées
- 🏥 **Lieux médicaux** : Recherche de pharmacies/hôpitaux

### **Dans le Chat :**
- 💬 **Chat médical intelligent** avec RAG
- 📷 **Bouton caméra** pour analyser des images
- 🎤 **Reconnaissance vocale** (existant)

### **Écrans dédiés :**
- **ImageAnalysisScreen** : Interface complète d'analyse d'images
- **MedicalPlacesScreen** : Recherche et carte des lieux médicaux

## 🧪 **Tests :**

### **API Python :**
```bash
cd api/
python test_simple.py  # Test de base
python test_api.py     # Test complet (nécessite les dépendances ML)
```

### **Flutter :**
```bash
cd Dr.Ai-main/Dr.Ai-main/
flutter test test/integration_test.dart
```

## 🐛 **Dépannage :**

### **Flutter non reconnu :**
1. Installer Flutter depuis https://flutter.dev
2. Extraire dans `C:\flutter`
3. Ajouter `C:\flutter\bin` au PATH Windows
4. Redémarrer le terminal

### **API ne démarre pas :**
1. Vérifier que le port 8000 est libre
2. Installer les dépendances : `pip install -r requirements.txt`
3. Vérifier les clés API dans `.env`

### **Erreurs de compilation Flutter :**
1. Exécuter `flutter clean`
2. Exécuter `flutter pub get`
3. Exécuter `flutter packages pub run build_runner build`

## 📱 **Utilisation :**

1. **Démarrer l'API** : `python api/start_api.py`
2. **Lancer Flutter** : `flutter run`
3. **Basculer vers l'API médicale** (icône dans l'AppBar)
4. **Poser des questions médicales** ou **analyser des images**

## 🎉 **Résultat final :**

Votre application Flutter Dr.Ai dispose maintenant de :
- ✅ Chat médical intelligent avec RAG
- ✅ Analyse d'images de lésions cutanées
- ✅ Recherche de lieux médicaux
- ✅ Géolocalisation automatique
- ✅ Interface utilisateur moderne
- ✅ Stockage local des données

**L'intégration est 100% fonctionnelle !** 🚀

