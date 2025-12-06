# 📱 INTÉGRATION FLUTTER - Services et Écrans

## ✅ Services créés

### 1. AuthBackendService (`lib/services/auth_backend_service.dart`)

Service pour l'authentification backend (Flask API).

**Méthodes disponibles :**
- `signup()` - Créer un nouveau compte
- `login()` - Se connecter
- `getProfile()` - Récupérer le profil
- `updateProfile()` - Mettre à jour le profil
- `logout()` - Se déconnecter
- `isAuthenticated()` - Vérifier si l'utilisateur est connecté
- `saveToken()` / `getStoredToken()` - Gestion du token JWT

**Exemple d'utilisation :**
```dart
// Login
final result = await AuthBackendService.login(
  email: 'user@example.com',
  password: 'password123',
);

// Get Profile
final profile = await AuthBackendService.getProfile();

// Update Profile
await AuthBackendService.updateProfile(
  fullName: 'John Doe',
  phone: '+33123456789',
);
```

### 2. ReservationService (`lib/services/reservation_service.dart`)

Service pour la gestion des réservations de médecins.

**Méthodes disponibles :**
- `getNearbyDoctors()` - Récupérer les médecins proches (OpenStreetMap)
- `createReservation()` - Créer une réservation
- `getMyReservations()` - Récupérer toutes les réservations
- `cancelReservation()` - Annuler une réservation

**Exemple d'utilisation :**
```dart
// Get Nearby Doctors
final doctors = await ReservationService.getNearbyDoctors(
  lat: 48.8566,
  lon: 2.3522,
  radius: 5000,
);

// Create Reservation
final reservation = await ReservationService.createReservation(
  doctorId: 1,
  appointmentDate: '2024-12-25',
  appointmentTime: '14:30',
  reason: 'Consultation générale',
);
```

## 📱 Écrans créés

### 1. DoctorReservationScreen (`lib/view/screen/chat/doctor_reservation_screen.dart`)

Écran pour afficher les médecins proches et permettre la réservation.

**Fonctionnalités :**
- Affichage des médecins proches sur une carte OpenStreetMap
- Liste des médecins avec distance
- Recherche par rayon (1-50 km)
- Navigation vers le formulaire de réservation
- Accès aux réservations de l'utilisateur

**Utilisation :**
```dart
Navigator.push(
  context,
  MaterialPageRoute(
    builder: (context) => const DoctorReservationScreen(),
  ),
);
```

### 2. ReservationFormScreen (`lib/view/screen/chat/reservation_form_screen.dart`)

Écran pour créer une nouvelle réservation.

**Fonctionnalités :**
- Sélection de la date du rendez-vous
- Sélection de l'heure du rendez-vous
- Champ pour la raison de la consultation (optionnel)
- Validation de l'authentification
- Création de la réservation

**Utilisation :**
```dart
Navigator.push(
  context,
  MaterialPageRoute(
    builder: (context) => ReservationFormScreen(doctor: doctor),
  ),
);
```

### 3. MyReservationsScreen (`lib/view/screen/chat/my_reservations_screen.dart`)

Écran pour afficher les réservations de l'utilisateur.

**Fonctionnalités :**
- Liste de toutes les réservations
- Affichage du statut (pending, confirmed, cancelled, completed)
- Annulation des réservations en attente
- Actualisation de la liste

**Utilisation :**
```dart
Navigator.push(
  context,
  MaterialPageRoute(
    builder: (context) => const MyReservationsScreen(),
  ),
);
```

## 📦 Modèles de données

### ReservationModel (`lib/data/source/local/reservation_model.dart`)

Modèle pour une réservation.

**Propriétés :**
- `id` - ID de la réservation
- `userId` - ID de l'utilisateur
- `doctorId` - ID du médecin
- `doctorName` - Nom du médecin
- `doctorSpecialty` - Spécialité du médecin
- `appointmentDate` - Date du rendez-vous
- `appointmentTime` - Heure du rendez-vous
- `reason` - Raison de la consultation
- `status` - Statut (pending, confirmed, cancelled, completed)

### DoctorModel (`lib/data/source/local/reservation_model.dart`)

Modèle pour un médecin.

**Propriétés :**
- `id` - ID du médecin
- `name` - Nom du médecin
- `specialty` - Spécialité
- `address` - Adresse
- `latitude` / `longitude` - Coordonnées GPS
- `phone` - Téléphone
- `website` - Site web
- `distance` - Distance depuis l'utilisateur (km)

## 🔗 Intégration dans l'application

### Ajouter un bouton dans le menu

Pour accéder à l'écran de réservation, ajoutez un bouton dans votre navigation :

```dart
ListTile(
  leading: Icon(Icons.local_hospital),
  title: Text('Réserver un médecin'),
  onTap: () {
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) => const DoctorReservationScreen(),
      ),
    );
  },
),
```

### Intégrer avec l'authentification existante

Les services vérifient automatiquement l'authentification. Si l'utilisateur n'est pas connecté, un message d'erreur s'affiche.

Pour intégrer avec Firebase Auth, vous pouvez :
1. Créer un compte backend après la création Firebase
2. Se connecter au backend après la connexion Firebase
3. Synchroniser les profils

## 🧪 Test des services

### Test de l'authentification

```dart
// Test signup
final signupResult = await AuthBackendService.signup(
  email: 'test@example.com',
  password: 'password123',
  fullName: 'Test User',
);
print('Signup: $signupResult');

// Test login
final loginResult = await AuthBackendService.login(
  email: 'test@example.com',
  password: 'password123',
);
print('Login: $loginResult');

// Test get profile
final profile = await AuthBackendService.getProfile();
print('Profile: $profile');
```

### Test des réservations

```dart
// Test get nearby doctors
final doctors = await ReservationService.getNearbyDoctors(
  lat: 48.8566,
  lon: 2.3522,
  radius: 5000,
);
print('Found ${doctors.length} doctors');

// Test create reservation
final reservation = await ReservationService.createReservation(
  doctorId: 1,
  appointmentDate: '2024-12-25',
  appointmentTime: '14:30',
  reason: 'Consultation générale',
);
print('Reservation created: $reservation');

// Test get reservations
final reservations = await ReservationService.getMyReservations();
print('My reservations: ${reservations.length}');
```

## 📝 Prochaines étapes

1. ✅ Services créés
2. ✅ Écrans créés
3. ⏳ Intégrer dans la navigation principale
4. ⏳ Ajouter les routes dans le router
5. ⏳ Tester avec le backend

## 🔧 Configuration

Assurez-vous que :
- Le backend Flask est démarré (`python api/main.py`)
- L'URL du backend est configurée dans `.env` (`MEDICAL_CHAT_API_BASE_URL`)
- Les dépendances sont installées (`flutter pub get`)

## 📚 Documentation

- `BACKEND_GUIDE.md` - Documentation complète du backend
- `INSTALLATION_BACKEND.md` - Guide d'installation du backend

