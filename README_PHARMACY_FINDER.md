# 🏥 Module de Recherche de Lieux Médicaux

Ce module permet de trouver les pharmacies, hôpitaux, cliniques et médecins près de votre localisation en utilisant l'API OpenStreetMap (OSM).

## 🚀 Fonctionnalités

- **Géolocalisation automatique** : Utilise votre position GPS actuelle
- **Recherche par coordonnées** : Saisie manuelle des coordonnées GPS
- **Recherche automatique dans le chat** : Détecte automatiquement les demandes de recherche de médecins
- **Types de lieux supportés** :
  - 💊 **Pharmacies** : Pharmacies et officines
  - 🏥 **Hôpitaux** : Hôpitaux et centres hospitaliers
  - 🏨 **Cliniques** : Cliniques médicales
  - 👨‍⚕️ **Médecins** : Cabinets médicaux et médecins (toutes spécialités)
  - 🏥 **Centres médicaux** : Centres de santé

## 🎯 Recherche Automatique dans le Chat

### Comment ça marche

Le chatbot détecte automatiquement quand vous demandez à trouver un médecin et recherche les plus proches de vous :

**Exemples de demandes reconnues :**
- "Je cherche un cardiologue près de chez moi"
- "Trouver un dermatologue dans ma région"
- "Y a-t-il un pédiatre proche de moi ?"
- "Rechercher une pharmacie autour de moi"
- "Je veux un ophtalmologue le plus proche"
- "Trouver un médecin généraliste près de chez moi"

### Types de Médecins Supportés

- **Cardiologue** : Spécialiste du cœur
- **Dermatologue** : Spécialiste de la peau
- **Gynécologue** : Spécialiste de la santé féminine
- **Ophtalmologue** : Spécialiste des yeux
- **Orthopédiste** : Spécialiste des os et articulations
- **Pédiatre** : Médecin pour enfants
- **Psychiatre** : Spécialiste de la santé mentale
- **Neurologue** : Spécialiste du système nerveux
- **Gastroentérologue** : Spécialiste du système digestif
- **Rhumatologue** : Spécialiste des rhumatismes
- **Urologue** : Spécialiste de l'appareil urinaire
- **Endocrinologue** : Spécialiste des hormones
- **Médecin généraliste** : Médecin de famille
- **Dentiste** : Spécialiste des dents
- **Kinésithérapeute** : Spécialiste de la rééducation
- **Ostéopathe** : Spécialiste de l'ostéopathie
- **Chirurgien** : Spécialiste de la chirurgie

## 📋 Prérequis

1. **Dépendances Python** :
   ```bash
   pip install requests pandas streamlit
   ```

2. **Connexion Internet** : Nécessaire pour accéder à l'API OSM

## 🎯 Utilisation

### Interface Streamlit

1. **Lancer l'application** :
   ```bash
   streamlit run app.py
   ```

2. **Configurer votre localisation** :
   - Dans la sidebar, section "📍 Votre Localisation"
   - Entrez vos coordonnées GPS ou utilisez la géolocalisation

3. **Recherche automatique dans le chat** :
   - Allez dans l'onglet "🤖 Chat Médical"
   - Tapez une demande comme "Je cherche un cardiologue près de chez moi"
   - Le chatbot détectera automatiquement votre demande et affichera les résultats

4. **Recherche manuelle** :
   - Allez dans l'onglet "🏥 Trouver des Lieux Médicaux"
   - Utilisez l'interface dédiée pour la recherche

### Utilisation en Python

```python
from src.medical_search_integration import integrate_medical_search_in_chat

# Test d'une demande de recherche
message = "Je cherche un cardiologue près de chez moi"
lat, lon = 48.8566, 2.3522  # Paris

processed_message, medical_places = integrate_medical_search_in_chat(message, lat, lon)

if medical_places:
    print(f"Trouvé {len(medical_places)} cardiologue(s)")
    for place in medical_places:
        print(f"- {place.name} ({place.distance:.0f}m)")
```

## 🗺️ API Utilisée

Le module utilise l'**API Overpass** d'OpenStreetMap pour récupérer les données des lieux médicaux :

- **Endpoint** : `https://overpass-api.de/api/interpreter`
- **Format** : JSON
- **Limitations** : Respect des limites de taux de l'API OSM

## 🔧 Configuration

### Paramètres de recherche

- **Rayon de recherche** : 1000m à 20000m (1-20 km)
- **Types de lieux** : Sélection multiple disponible
- **Précision** : Coordonnées GPS avec 4 décimales

### Gestion des erreurs

- **Géolocalisation** : Messages d'erreur détaillés en cas d'échec
- **API OSM** : Gestion des timeouts et erreurs de connexion
- **Données manquantes** : Gestion gracieuse des informations incomplètes

## 🧪 Tests

Pour tester le module :

```bash
# Test de la recherche de pharmacies
python test_pharmacy_finder.py

# Test de l'intégration dans le chat
python test_medical_search_integration.py
```

Ces scripts testent :
- La création d'instances de la classe `PharmacyFinder`
- Le calcul de distances
- La recherche de lieux médicaux
- La détection automatique des demandes de recherche
- L'intégration dans le chat

## 📊 Structure des Données

### Classe MedicalPlace

```python
@dataclass
class MedicalPlace:
    name: str                    # Nom du lieu
    type: str                    # Type (pharmacy, hospital, etc.)
    latitude: float             # Latitude
    longitude: float            # Longitude
    address: Optional[str]      # Adresse
    phone: Optional[str]        # Téléphone
    website: Optional[str]      # Site web
    opening_hours: Optional[str] # Horaires d'ouverture
    distance: Optional[float]   # Distance depuis votre position
```

### Classe MedicalSearchRequest

```python
@dataclass
class MedicalSearchRequest:
    medical_type: str           # Type de médecin demandé
    location_mentioned: bool    # Si la localisation est mentionnée
    coordinates: Optional[Tuple[float, float]] = None  # Coordonnées GPS
    radius: int = 5000         # Rayon de recherche
```

## 🌐 Compatibilité

- **Navigateurs** : Chrome, Firefox, Safari, Edge
- **Systèmes** : Windows, macOS, Linux
- **Mobiles** : Compatible avec les navigateurs mobiles
- **HTTPS** : Recommandé pour la géolocalisation

## 🔒 Confidentialité

- **Géolocalisation** : Les coordonnées ne sont pas stockées
- **Données** : Aucune donnée personnelle n'est collectée
- **API** : Utilise uniquement des APIs publiques d'OpenStreetMap

## 🐛 Dépannage

### Problèmes courants

1. **Géolocalisation ne fonctionne pas** :
   - Vérifiez que HTTPS est activé
   - Autorisez l'accès à la localisation dans le navigateur
   - Utilisez la saisie manuelle en alternative

2. **Aucun résultat trouvé** :
   - Augmentez le rayon de recherche
   - Vérifiez les coordonnées saisies
   - Essayez avec différents types de lieux

3. **Erreur de connexion** :
   - Vérifiez votre connexion internet
   - L'API OSM peut être temporairement indisponible

4. **Recherche automatique ne fonctionne pas** :
   - Vérifiez que vous utilisez les bonnes phrases
   - Assurez-vous que votre localisation est configurée
   - Testez avec des exemples simples

### Problèmes de base de données Chroma

5. **Erreur "Le processus ne peut pas accéder au fichier"** :
   ```bash
   # Nettoyer la base de données
   python clean_chroma_db.py
   
   # Puis reconstruire l'index
   streamlit run app.py
   # Cliquez sur "Rebuild Index" dans la sidebar
   ```

6. **Erreur "no such column: collections.topic"** :
   ```bash
   # Diagnostiquer la base de données
   python diagnose_chroma.py
   
   # Si corrompue, nettoyer et reconstruire
   python clean_chroma_db.py
   ```

7. **Base de données corrompue** :
   - Fermez toutes les applications qui utilisent la base de données
   - Exécutez `python clean_chroma_db.py`
   - Relancez l'application et reconstruisez l'index

### Scripts utilitaires

- **`clean_chroma_db.py`** : Nettoie et réinitialise la base de données Chroma
- **`diagnose_chroma.py`** : Diagnostique l'état de la base de données
- **`test_pharmacy_finder.py`** : Teste le module de recherche de pharmacies
- **`test_medical_search_integration.py`** : Teste l'intégration dans le chat

## 📞 Support

Pour toute question ou problème :
1. Vérifiez la section dépannage
2. Consultez les logs de l'application
3. Testez avec le script de test

## 🔄 Mises à jour

Le module est régulièrement mis à jour pour :
- Améliorer la précision des recherches
- Ajouter de nouveaux types de lieux
- Optimiser les performances
- Corriger les bugs
- Améliorer la détection automatique dans le chat 