# 🏥 GUIDE COMPLET - Réservation de Médecins

## ✅ Fonctionnalités implémentées

### 1. Consultation des médecins proches
- ✅ Affichage sur carte OpenStreetMap
- ✅ Recherche par rayon (1-50 km)
- ✅ Localisation automatique de l'utilisateur
- ✅ Affichage de la distance depuis l'utilisateur
- ✅ Liste des médecins avec informations détaillées

### 2. Sélection d'un médecin
- ✅ **Clic sur la carte** : Cliquer sur un marqueur de médecin sur la carte
- ✅ **Clic sur la liste** : Cliquer sur une carte de médecin dans la liste
- ✅ **Clic près d'un médecin** : Cliquer près d'un médecin sur la carte (dans un rayon de 500m)

### 3. Réservation
- ✅ Formulaire de réservation avec :
  - Sélection de la date
  - Sélection de l'heure
  - Raison de la consultation (optionnel)
- ✅ Validation de l'authentification
- ✅ Création de la réservation dans le backend
- ✅ Affichage des réservations de l'utilisateur

## 🚀 Comment utiliser

### Accéder à l'écran de réservation

#### Méthode 1: Depuis le chat
1. Ouvrir l'application
2. Aller dans le chat
3. Cliquer sur l'icône **calendrier** (📅) dans la barre d'outils
4. L'écran "Médecins Proches" s'ouvre

#### Méthode 2: Depuis le menu
Ajoutez un bouton dans votre menu de navigation pour accéder directement à l'écran.

### Utiliser l'écran de réservation

1. **Voir les médecins proches**
   - L'écran charge automatiquement votre position
   - Les médecins proches s'affichent sur la carte et dans la liste
   - Ajustez le rayon de recherche avec le slider (1-50 km)
   - Cliquez sur "Rechercher" pour actualiser

2. **Sélectionner un médecin**
   - **Option A** : Cliquer sur un marqueur de médecin sur la carte
   - **Option B** : Cliquer sur une carte de médecin dans la liste
   - **Option C** : Cliquer près d'un médecin sur la carte (dans un rayon de 500m)

3. **Créer une réservation**
   - Le formulaire de réservation s'ouvre
   - Sélectionner la date du rendez-vous
   - Sélectionner l'heure du rendez-vous
   - (Optionnel) Ajouter une raison de consultation
   - Cliquer sur "Créer la réservation"
   - Si vous n'êtes pas connecté, un message vous demandera de vous connecter

4. **Voir mes réservations**
   - Cliquer sur l'icône **calendrier** (📅) dans la barre d'outils de l'écran "Médecins Proches"
   - Toutes vos réservations s'affichent
   - Vous pouvez annuler les réservations en attente

## 📱 Interface utilisateur

### Écran "Médecins Proches"

```
┌─────────────────────────────────┐
│  Médecins Proches    [📅]       │
├─────────────────────────────────┤
│  Rayon: 5.0 km    [Rechercher]  │
│  [━━━━━━━━━━━━━━━━━━━━━━━━━━]   │
├─────────────────────────────────┤
│                                 │
│        [CARTE OPENSTREETMAP]     │
│     👤 (vous)  🏥 (médecins)    │
│                                 │
├─────────────────────────────────┤
│  🏥 Dr. Smith                   │
│     Médecine générale            │
│     📍 123 Rue Example           │
│     📞 +33123456789              │
│     [Réserver]                  │
│                                 │
│  🏥 Dr. Johnson                 │
│     Cardiologie                  │
│     📍 456 Avenue Test          │
│     [Réserver]                  │
└─────────────────────────────────┘
```

### Formulaire de réservation

```
┌─────────────────────────────────┐
│  Nouvelle Réservation           │
├─────────────────────────────────┤
│  🏥 Dr. Smith                   │
│     Médecine générale            │
│                                 │
│  Date du rendez-vous            │
│  [📅 Sélectionner une date]     │
│                                 │
│  Heure du rendez-vous           │
│  [🕐 Sélectionner une heure]    │
│                                 │
│  Raison (optionnel)             │
│  [___________________________]  │
│                                 │
│  [Créer la réservation]         │
└─────────────────────────────────┘
```

## 🔧 Configuration requise

### Backend
- ✅ API Flask démarrée (`python api/main.py`)
- ✅ Base de données initialisée
- ✅ Ngrok configuré (si accès depuis l'extérieur)

### Flutter
- ✅ Permissions de localisation activées
- ✅ Connexion Internet active
- ✅ Authentification backend (pour créer une réservation)

## 📋 Flux utilisateur complet

```
1. Utilisateur ouvre l'application
   ↓
2. Va dans le chat
   ↓
3. Clique sur l'icône calendrier (📅)
   ↓
4. Écran "Médecins Proches" s'ouvre
   ↓
5. Position automatiquement détectée
   ↓
6. Médecins proches chargés depuis OpenStreetMap
   ↓
7. Médecins affichés sur la carte et dans la liste
   ↓
8. Utilisateur sélectionne un médecin
   (clic sur carte OU clic sur liste)
   ↓
9. Formulaire de réservation s'ouvre
   ↓
10. Utilisateur remplit le formulaire
    ↓
11. Réservation créée dans le backend
    ↓
12. Confirmation affichée
    ↓
13. Utilisateur peut voir ses réservations
```

## 🎯 Fonctionnalités avancées

### Sélection depuis la carte
- Cliquer directement sur un marqueur de médecin
- Cliquer près d'un médecin (détection automatique dans un rayon de 500m)

### Informations affichées
- Nom du médecin
- Spécialité
- Adresse
- Téléphone
- Distance depuis l'utilisateur

### Gestion des réservations
- Voir toutes les réservations
- Statut des réservations (pending, confirmed, cancelled, completed)
- Annuler les réservations en attente
- Actualiser la liste

## ⚠️ Notes importantes

1. **Authentification requise** : Pour créer une réservation, l'utilisateur doit être connecté au backend
2. **Localisation** : L'application demande la permission de localisation
3. **Internet** : Une connexion Internet est nécessaire pour charger les médecins depuis OpenStreetMap
4. **Backend** : Le backend doit être démarré pour créer des réservations

## 🐛 Dépannage

### Aucun médecin trouvé
- Augmenter le rayon de recherche
- Vérifier la connexion Internet
- Vérifier que le backend est démarré

### Erreur lors de la réservation
- Vérifier que vous êtes connecté au backend
- Vérifier que le backend est démarré
- Vérifier les logs pour plus de détails

### La carte ne s'affiche pas
- Vérifier la connexion Internet
- Vérifier les permissions de localisation
- Redémarrer l'application

## 📚 Documentation technique

- `BACKEND_GUIDE.md` - Documentation du backend
- `INTEGRATION_FLUTTER.md` - Documentation des services Flutter
- `INSTALLATION_BACKEND.md` - Guide d'installation

