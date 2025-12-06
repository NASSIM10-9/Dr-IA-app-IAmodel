import os
import time
from typing import List, Tuple, Optional
import requests
import numpy as np
from PIL import Image
import pandas as pd
from dotenv import load_dotenv
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.applications.resnet50 import preprocess_input
from pathlib import Path
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import logging
import subprocess
import chromadb
import torch
import base64
import io
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import re
from typing import Optional

# Suppress TensorFlow warnings
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
logging.getLogger('tensorflow').setLevel(logging.ERROR)

# Disable Chroma telemetry
os.environ['ANONYMIZED_TELEMETRY'] = 'False'

import sys
from pathlib import Path

# Ajouter le répertoire parent au PATH pour importer les modules src
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

from src.pharmacy_finder import PharmacyFinder, find_nearby_medical_places
from src.medical_search_integration import integrate_medical_search_in_chat, format_medical_search_results, MedicalSearchDetector
from src.chatbot import build_chain, detect_language, SUPPORTED_LANGUAGES
from database import init_db, get_db, User, Doctor, Reservation
from auth import (
    create_user, authenticate_user, create_access_token, 
    verify_token, get_user_by_id, update_user_profile, get_user_by_email
)
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime, timedelta

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

# Configuration
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

# File paths resolved relative to project root (regardless of CWD)
PROJECT_ROOT = Path(__file__).resolve().parent.parent
KERAS_MODEL_PATH = PROJECT_ROOT / "models" / "skin_cancer_model_resnet50_clean.keras"
PERSIST_DIR = PROJECT_ROOT / "new_chroma_db"

# Labels for display, matching training script
LABELS = ['akiec', 'bcc', 'bkl', 'df', 'mel', 'nv', 'vasc']
LABEL_MAPPING = {
    'akiec': 'Pigmented Actinic Keratosis',
    'bcc': 'Basal Cell Carcinoma',
    'bkl': 'Benign Keratosis',
    'df': 'Dermatofibroma',
    'mel': 'Melanoma',
    'nv': 'Melanocytic Nevus',
    'vasc': 'Vascular Lesion'
}

# Pydantic models
class ChatRequest(BaseModel):
    message: str
    user_lat: float = 48.8566
    user_lon: float = 2.3522
    chat_history: List[Tuple[str, str]] = []

class ChatResponse(BaseModel):
    response: str
    sources: List[str] = []
    medical_places: Optional[List[dict]] = None

class ImageAnalysisResponse(BaseModel):
    predicted_class: str
    confidence: float
    probabilities: dict
    display_class: str

class MedicalPlacesRequest(BaseModel):
    lat: float
    lon: float
    radius: int = 5000
    place_types: List[str] = ['pharmacy', 'hospital', 'clinic', 'doctors']

class MedicalPlacesResponse(BaseModel):
    places: List[dict]
    count: int

# Modèles pour l'authentification
class SignupRequest(BaseModel):
    email: str
    password: str
    full_name: Optional[str] = None

class SignupResponse(BaseModel):
    message: str
    user_id: int
    email: str
    access_token: str

class LoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict

class UpdateProfileRequest(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    date_of_birth: Optional[str] = None
    address: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    phone: Optional[str]
    date_of_birth: Optional[str]
    address: Optional[str]
    created_at: datetime
    updated_at: datetime

# Modèles pour les réservations
class CreateReservationRequest(BaseModel):
    doctor_id: int
    appointment_date: str  # Format: "YYYY-MM-DD"
    appointment_time: str  # Format: "HH:MM"
    reason: Optional[str] = None

class ReservationResponse(BaseModel):
    id: int
    user_id: int
    doctor_id: int
    doctor_name: str
    doctor_specialty: Optional[str]
    doctor_address: Optional[str]
    appointment_date: datetime
    appointment_time: str
    reason: Optional[str]
    status: str
    created_at: datetime

class DoctorResponse(BaseModel):
    id: int
    name: str
    specialty: Optional[str]
    address: Optional[str]
    latitude: float
    longitude: float
    phone: Optional[str]
    website: Optional[str]
    distance: Optional[float] = None  # Distance en km depuis l'utilisateur

# Initialize FastAPI app
app = FastAPI(
    title="Medical RAG Chatbot API",
    description="API for medical chatbot with RAG, image analysis, and medical places search",
    version="1.0.0"
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()
    logger.info("Database initialized")

# Security
security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """Récupère l'utilisateur actuel depuis le token JWT"""
    token = credentials.credentials
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide ou expiré",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user_id: int = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user = get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Utilisateur non trouvé",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*", "ngrok-skip-browser-warning", "User-Agent"],  # Support ngrok free plan
)

# Global variables for caching
_embeddings = None
_vectorstore = None
_chain = None

# Cache embeddings model
def get_embeddings():
    global _embeddings
    if _embeddings is None:
        logger.info("Initializing HuggingFaceEmbeddings with sentence-transformers/all-MiniLM-L6-v2")
        _embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'device': 'cpu'}
        )
    return _embeddings

# Define focal loss to match skin.py
def focal_loss(gamma=2.0, alpha=0.25):
    def focal_loss_fixed(y_true, y_pred):
        epsilon = tf.keras.backend.epsilon()
        y_pred = tf.clip_by_value(y_pred, epsilon, 1.0 - epsilon)
        cross_entropy = -y_true * tf.math.log(y_pred)
        weight = alpha * y_true * tf.pow(1 - y_pred, gamma)
        loss = weight * cross_entropy
        return tf.reduce_mean(tf.reduce_sum(loss, axis=1))
    return focal_loss_fixed

# Preprocess image to match training script
def resize_with_padding(image, target_size=(224, 224)):
    try:
        if not isinstance(image, Image.Image):
            raise ValueError("L'image fournie n'est pas valide.")
        
        if image.mode != 'RGB':
            image = image.convert('RGB')

        original_width, original_height = image.size
        target_width, target_height = target_size
        ratio = min(target_width / original_width, target_height / original_height)
        new_width = int(original_width * ratio)
        new_height = int(original_height * ratio)
        image = image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        new_image = Image.new('RGB', target_size, (0, 0, 0))
        new_image.paste(image, ((target_width - new_width) // 2,
                                (target_height - new_height) // 2))
        image_array = np.asarray(new_image, dtype=np.float32)
        image_array = preprocess_input(image_array)
        image_array = image_array.reshape(1, target_width, target_height, 3)
        logger.info(f"Image preprocessed successfully: shape {image_array.shape}")
        return image_array
    except Exception as e:
        logger.error(f"Image preprocessing error: {str(e)}")
        return None

# Inference with Keras model
def predict_with_keras(model_path, image_array, labels):
    try:
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Fichier du modèle {model_path} non trouvé.")

        logger.info(f"TensorFlow version: {tf.__version__}")
        logger.info(f"Loading model from {model_path}...")

        # Charger le modèle selon son type
        if str(model_path).endswith('.h5'):
            # Pour les modèles .h5, charger directement
            model = load_model(model_path)
        else:
            # Pour les modèles .keras, essayer avec custom_objects
            try:
                model = load_model(
                    model_path,
                    custom_objects={'focal_loss_fixed': focal_loss()}
                )
            except Exception as e:
                logger.warning(f"Failed to load with custom_objects: {e}")
                logger.info("Trying to load model without custom_objects...")
                model = load_model(model_path)

        if len(labels) != model.output_shape[-1]:
            raise ValueError(
                f"Le nombre de labels ({len(labels)}) ne correspond pas "
                f"à la sortie du modèle ({model.output_shape[-1]})."
            )

        probabilities = model.predict(image_array, verbose=0)[0]
        predicted_class_idx = np.argmax(probabilities)
        predicted_class = labels[predicted_class_idx]
        confidence = probabilities[predicted_class_idx]

        logger.info(f"Prediction completed: {predicted_class} ({confidence:.2%})")
        return predicted_class, confidence, probabilities

    except FileNotFoundError as e:
        logger.error(str(e))
        return None, None, None
    except ValueError as e:
        logger.error(f"Model validation error: {str(e)}")
        return None, None, None
    except Exception as e:
        logger.error(f"Unexpected inference error: {str(e)}")
        return None, None, None

# Get location from IP
def get_location_from_ip():
    services = [
        {'url': 'https://ipapi.co/json/', 'name': 'ipapi.co', 'timeout': 15},
        {'url': 'https://api.myip.com', 'name': 'myip.com', 'timeout': 10},
        {'url': 'https://ip.seeip.org/json', 'name': 'seeip.org', 'timeout': 10}
    ]
    
    headers = {'User-Agent': 'MedicalChatbot/1.0'}
    
    for service in services:
        try:
            response = requests.get(service['url'], timeout=service['timeout'], headers=headers)
            response.raise_for_status()
            data = response.json()
            
            lat = None
            lon = None
            city = "Inconnu"
            country = "Inconnu"
            
            if service['name'] == 'ipapi.co':
                lat = data.get('latitude')
                lon = data.get('longitude')
                city = data.get('city', 'Inconnu')
                country = data.get('country_name', 'Inconnu')
            elif service['name'] == 'myip.com':
                lat = data.get('lat')
                lon = data.get('lon')
                city = data.get('city', 'Inconnu')
                country = data.get('country', 'Inconnu')
            elif service['name'] == 'seeip.org':
                lat = data.get('latitude')
                lon = data.get('longitude')
                city = data.get('city', 'Inconnu')
                country = data.get('country', 'Inconnu')
            
            if lat and lon:
                return {
                    'latitude': lat,
                    'longitude': lon,
                    'city': city,
                    'country': country,
                    'success': True,
                    'service': service['name']
                }
        except requests.exceptions.RequestException as e:
            logger.warning(f"Error with {service['name']}: {str(e)[:50]}...")
            continue
    
    return {'success': False, 'error': 'Aucun service de géolocalisation disponible'}

# Auto-detect location and search doctors
def auto_detect_location_and_search_doctors(prompt: str, user_lat: Optional[float] = None, user_lon: Optional[float] = None):
    """
    Détecte automatiquement si l'utilisateur cherche un médecin
    et lance une recherche géolocalisée si nécessaire.
    """

    # Normalisation du texte
    text = prompt.lower().strip()

    # 🧠 1️⃣ Mots-clés de recherche explicite
    intent_patterns = [
        r'\b(trouver|chercher|rechercher|localiser|besoin de|où est|où trouver|où se trouve)\b.*\b(médecin|docteur|clinique|hôpital|pharmacie|spécialiste)\b',
        r'\b(médecin|docteur|clinique|hôpital|pharmacie|spécialiste)\b.*\b(proche|près|autour|environs|disponible)\b',
        r'\b(rendez[- ]?vous|consultation)\b.*\b(médecin|docteur|spécialiste)\b',
        r'\b(find|search|locate|near|closest|nearest|around)\b.*\b(doctor|clinic|hospital|pharmacy|specialist)\b',
        r'\b(doctor|clinic|hospital|pharmacy)\b.*\b(near|close|around|location|available)\b'
    ]

    # 🩺 2️⃣ Mots-clés médicaux généraux (qu'on NE veut pas confondre avec une recherche)
    medical_only_keywords = [
        "symptôme", "toux", "fièvre", "fatigue", "douleur", "nausée", "éruption", "diagnostic",
        "traitement", "remède", "allergie", "infection", "migraine", "rhume", "grippe", "asthme"
    ]

    # 🧩 3️⃣ Vérification : si le texte contient des symptômes → ce n’est pas une recherche
    if any(word in text for word in medical_only_keywords):
        return None  # le chatbot doit traiter ça comme une question médicale, pas géographique

    # ⚙️ 4️⃣ Détection d’intention via expressions régulières
    if any(re.search(pattern, text) for pattern in intent_patterns):
        if user_lat and user_lon:
            # Appel à ta fonction de recherche (à adapter à ton projet)
            from src.pharmacy_finder import find_nearby_medical_places
            place_types = ["doctor", "clinic", "hospital", "pharmacy"]
            results = find_nearby_medical_places(user_lat, user_lon, 10000, place_types)
            if results:
                top_results = results[:5]
                formatted = "\n".join([f"🏥 {p['name']} — {p['type']}" for p in top_results])
                return f"Voici les établissements médicaux proches de vous :\n\n{formatted}"
            else:
                return "Je n’ai trouvé aucun médecin ou établissement médical proche de votre position."
        else:
            return "Pouvez-vous me partager votre position (latitude/longitude) pour chercher les médecins les plus proches ?"

    # 🧘 Sinon : ce n’est pas une recherche de médecin
    return None
    
    specialist_keywords = {
        'cardiologue': ['cardiologue', 'cardiologie', 'cœur', 'cardiaque'],
        'dermatologue': ['dermatologue', 'dermatologie', 'peau'],
        'gynécologue': ['gynécologue', 'gynécologie', 'femme'],
        'pédiatre': ['pédiatre', 'pédiatrie', 'enfant', 'bébé'],
        'orthopédiste': ['orthopédiste', 'orthopédie', 'os', 'articulation'],
        'neurologue': ['neurologue', 'neurologie', 'cerveau', 'nerf'],
        'psychiatre': ['psychiatre', 'psychiatrie', 'psychologue', 'mental'],
        'ophtalmologue': ['ophtalmologue', 'ophtalmologie', 'œil', 'vue'],
        'dentiste': ['dentiste', 'dentaire', 'dent', 'bouche']
    }
    
    prompt_lower = prompt.lower()
    is_doctor_search = any(keyword in prompt_lower for keyword in doctor_keywords)
    
    if is_doctor_search:
        requested_specialist = None
        for specialist, keywords in specialist_keywords.items():
            if any(keyword in prompt_lower for keyword in keywords):
                requested_specialist = specialist
                break
        
        current_lat = user_lat
        current_lon = user_lon
        
        if user_lat == 48.8566 and user_lon == 2.3522:
            location_data = get_location_from_ip()
            if location_data['success']:
                current_lat = location_data['latitude']
                current_lon = location_data['longitude']
        
        try:
            place_types = ['doctors', 'medical_centre', 'clinic', 'hospital']
            places = find_nearby_medical_places(current_lat, current_lon, 10000, place_types)
            
            if places:
                places.sort(key=lambda x: x.distance)
                
                if requested_specialist:
                    filtered_places = [p for p in places if any(keyword in p.name.lower() for keyword in specialist_keywords[requested_specialist])]
                    places = filtered_places[:5] if filtered_places else places[:5]
                else:
                    places = places[:5]
                
                results = f"## 🏥 Médecins les plus proches\n\n📍 **Localisation:** {current_lat:.4f}, {current_lon:.4f}\n\n"
                if requested_specialist:
                    results += f"🎯 **Spécialité:** {requested_specialist.title()}\n\n"
                
                for i, place in enumerate(places, 1):
                    results += f"### {i}. {place.name}\n"
                    results += f"- **Type:** {place.type.title()}\n"
                    results += f"- **Distance:** {place.distance:.0f}m\n"
                    if place.address:
                        results += f"- **Adresse:** {place.address}\n"
                    if place.phone:
                        results += f"- **Téléphone:** {place.phone}\n"
                    if place.website:
                        results += f"- **Site web:** {place.website}\n"
                    results += "\n"
                
                results += "💡 **Conseil:** Contactez directement le médecin pour prendre rendez-vous."
                return results
            else:
                return "❌ Aucun médecin trouvé dans votre région."
        except Exception as e:
            return f"❌ Erreur lors de la recherche: {str(e)}"
    
    return None

# Initialize vector store
def initialize_vectorstore():
    global _vectorstore
    if _vectorstore is None:
        try:
            if not PERSIST_DIR.exists():
                raise FileNotFoundError("Vector database not found. Please run ingest.py.")

            embeddings = get_embeddings()

            # Simpler load path: let LangChain manage Chroma client under the hood
            try:
                _vectorstore = Chroma(
                    collection_name="medical_knowledge_base",
                    embedding_function=embeddings,
                    persist_directory=str(PERSIST_DIR),
                )
            except Exception as e:
                logger.error(f"Chroma load failed: {e}")
                raise

        except Exception as e:
            logger.error(f"Error loading vectorstore: {e}")
            raise HTTPException(status_code=500, detail=f"Error loading vectorstore: {e}")
    
    return _vectorstore

# Dictionnaire pour stocker les chaînes par langue
_chains_by_language = {}

# Initialize chain
def initialize_chain(language: str = 'fr'):
    """
    Initialise ou récupère la chaîne pour une langue donnée.
    
    Args:
        language: Code de langue (fr, en, it, ar)
    
    Returns:
        ConversationalRetrievalChain configuré pour la langue
    """
    global _chains_by_language
    
    # Vérifier si la langue est supportée
    if language not in SUPPORTED_LANGUAGES:
        logger.warning(f"Langue non supportée: {language}. Utilisation du français par défaut.")
        language = 'fr'
    
    # Si la chaîne pour cette langue n'existe pas, la créer
    if language not in _chains_by_language:
        try:
            vectorstore = initialize_vectorstore()
            _chains_by_language[language] = build_chain(
                model=GROQ_MODEL,
                temperature=0.0,
                k=4,
                vectorstore=vectorstore,
                language=language
            )
            logger.info(f"Chain initialized successfully for language: {SUPPORTED_LANGUAGES[language]}")
        except Exception as e:
            logger.error(f"Error initializing chain for language {language}: {e}")
            raise HTTPException(status_code=500, detail=f"Error initializing chain: {e}")
    
    return _chains_by_language[language]

# API Endpoints
@app.get("/")
async def root():
    return {"message": "Medical RAG Chatbot API", "status": "running"}

@app.get("/health")
async def health_check():
    try:
        # Check if model exists
        model_exists = KERAS_MODEL_PATH.exists()
        # Check if vectorstore is accessible
        vectorstore = initialize_vectorstore()
        vectorstore_ready = vectorstore is not None
        
        # Vérifier les langues supportées
        supported_languages = list(SUPPORTED_LANGUAGES.keys())
        
        return {
            "status": "healthy",
            "model_available": model_exists,
            "vectorstore_ready": vectorstore_ready,
            "supported_languages": supported_languages,
            "timestamp": time.time()
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e),
            "timestamp": time.time()
        }

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        # Détecter la langue du message
        detected_lang = detect_language(request.message)
        logger.info(f"Message reçu en {SUPPORTED_LANGUAGES.get(detected_lang, 'français')}")
        
        # Initialiser la chaîne pour la langue détectée
        chain = initialize_chain(detected_lang)
        
        # Check for doctor search
        auto_search_result = auto_detect_location_and_search_doctors(
            request.message, 
            request.user_lat, 
            request.user_lon
        )
        
        if auto_search_result:
            return ChatResponse(response=auto_search_result)
        
        # Process with RAG
        processed_message, medical_places = integrate_medical_search_in_chat(
            request.message, 
            request.user_lat, 
            request.user_lon
        )
        
        if medical_places is not None:
            if medical_places:
                detector = MedicalSearchDetector()
                search_request = detector.detect_medical_search(request.message)
                
                # Adapter le type médical selon la langue
                medical_type_translations = {
                    'fr': 'médecin',
                    'en': 'doctor',
                    'it': 'medico',
                    'ar': 'طبيب'
                }
                medical_type = medical_type_translations.get(detected_lang, 'médecin')
                
                results = format_medical_search_results(medical_places, medical_type)
                
                # Convert medical places to dict format
                places_dict = []
                for place in medical_places:
                    places_dict.append({
                        "name": place.name,
                        "type": place.type,
                        "latitude": place.latitude,
                        "longitude": place.longitude,
                        "address": place.address,
                        "phone": place.phone,
                        "website": place.website,
                        "distance": place.distance
                    })
                
                return ChatResponse(response=results, medical_places=places_dict)
            else:
                # Messages d'erreur multilingues
                error_messages = {
                    'fr': "❌ Aucun médecin trouvé dans votre région.",
                    'en': "❌ No doctor found in your area.",
                    'it': "❌ Nessun medico trovato nella tua zona.",
                    'ar': "❌ لم يتم العثور على طبيب في منطقتك."
                }
                return ChatResponse(response=error_messages.get(detected_lang, error_messages['fr']))
        else:
            result = chain({
                "question": request.message,
                "chat_history": request.chat_history,
            })
            answer = result.get("answer") or result.get("result")
            sources = result.get("source_documents", [])

            return ChatResponse(response=answer)
            
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

@app.post("/analyze-image", response_model=ImageAnalysisResponse)
async def analyze_image(file: UploadFile = File(...)):
    try:
        if not KERAS_MODEL_PATH.exists():
            raise HTTPException(status_code=404, detail="Model file not found")
        
        # Read and process image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))
        
        # Preprocess image
        image_array = resize_with_padding(image)
        if image_array is None:
            raise HTTPException(status_code=400, detail="Failed to preprocess image")
        
        # Make prediction
        predicted_class, confidence, probabilities = predict_with_keras(
            KERAS_MODEL_PATH, image_array, LABELS
        )
        
        if predicted_class is None:
            raise HTTPException(status_code=500, detail="Failed to analyze image")
        
        # Format response
        display_class = LABEL_MAPPING.get(predicted_class, predicted_class)
        probabilities_dict = {
            LABEL_MAPPING.get(label, label): float(prob) 
            for label, prob in zip(LABELS, probabilities)
        }
        
        return ImageAnalysisResponse(
            predicted_class=predicted_class,
            confidence=float(confidence),
            probabilities=probabilities_dict,
            display_class=display_class
        )
        
    except Exception as e:
        logger.error(f"Error in image analysis: {e}")
        raise HTTPException(status_code=500, detail=f"Error analyzing image: {str(e)}")

# New endpoint for base64 images (web compatibility)
@app.post("/analyze-image-base64", response_model=ImageAnalysisResponse)
async def analyze_image_base64(request: dict):
    try:
        if not KERAS_MODEL_PATH.exists():
            raise HTTPException(status_code=404, detail="Model file not found")
        
        # Handle base64 image
        if 'image' not in request:
            raise HTTPException(status_code=400, detail="No image provided")
        
        import base64
        image_data = base64.b64decode(request['image'])
        image = Image.open(io.BytesIO(image_data))
        
        # Preprocess image
        image_array = resize_with_padding(image)
        if image_array is None:
            raise HTTPException(status_code=400, detail="Failed to preprocess image")
        
        # Make prediction
        predicted_class, confidence, probabilities = predict_with_keras(
            KERAS_MODEL_PATH, image_array, LABELS
        )
        
        if predicted_class is None:
            raise HTTPException(status_code=500, detail="Failed to analyze image")
        
        # Format response
        display_class = LABEL_MAPPING.get(predicted_class, predicted_class)
        probabilities_dict = {
            LABEL_MAPPING.get(label, label): float(prob) 
            for label, prob in zip(LABELS, probabilities)
        }
        
        return ImageAnalysisResponse(
            predicted_class=predicted_class,
            confidence=float(confidence),
            probabilities=probabilities_dict,
            display_class=display_class
        )
        
    except Exception as e:
        logger.error(f"Error in analyze-image-base64 endpoint: {e}")
        raise HTTPException(status_code=500, detail=f"Error analyzing image: {str(e)}")

@app.post("/find-medical-places", response_model=MedicalPlacesResponse)
async def find_medical_places(request: MedicalPlacesRequest):
    try:
        logger.info(f"Recherche de lieux médicaux: lat={request.lat}, lon={request.lon}, radius={request.radius}m")
        
        places = find_nearby_medical_places(
            request.lat, 
            request.lon, 
            request.radius, 
            request.place_types
        )
        
        logger.info(f"✅ {len(places)} lieux médicaux trouvés par l'API")
        
        places_dict = []
        for place in places:
            # Convertir la distance en km si elle est en mètres
            distance_km = place.distance / 1000.0 if place.distance and place.distance > 100 else (place.distance or 0.0)
            
            places_dict.append({
                "name": place.name,
                "type": place.type,
                "latitude": place.latitude,
                "longitude": place.longitude,
                "address": place.address or "",
                "phone": place.phone or "",
                "website": place.website,
                "distance_km": distance_km,
                "distance": distance_km,  # Pour compatibilité
                "rating": 0.0,  # Par défaut
                "isOpen": True,  # Par défaut
            })
        
        logger.info(f"📦 Retour de {len(places_dict)} lieux au client")
        return MedicalPlacesResponse(places=places_dict, count=len(places_dict))
        
    except Exception as e:
        logger.error(f"❌ Erreur lors de la recherche de lieux médicaux: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error finding medical places: {str(e)}")

@app.get("/location/ip")
async def get_location_from_ip_endpoint():
    try:
        location_data = get_location_from_ip()
        return location_data
    except Exception as e:
        logger.error(f"Error getting location from IP: {e}")
        raise HTTPException(status_code=500, detail=f"Error getting location: {str(e)}")

# ==================== ENDPOINTS D'AUTHENTIFICATION ====================

@app.post("/auth/signup", response_model=SignupResponse)
async def signup(request: SignupRequest, db: Session = Depends(get_db)):
    """Créer un nouveau compte utilisateur"""
    try:
        # Vérifier si l'email existe déjà
        existing_user = get_user_by_email(db, request.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cet email est déjà utilisé"
            )
        
        # Créer l'utilisateur
        user = create_user(db, request.email, request.password, request.full_name)
        
        # Créer le token JWT
        access_token = create_access_token(data={"sub": user.id})
        
        return SignupResponse(
            message="Compte créé avec succès",
            user_id=user.id,
            email=user.email,
            access_token=access_token
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during signup: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de la création du compte: {str(e)}"
        )

@app.post("/auth/login", response_model=LoginResponse)
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    """Connecter un utilisateur"""
    try:
        user = authenticate_user(db, request.email, request.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email ou mot de passe incorrect",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Créer le token JWT
        access_token = create_access_token(data={"sub": user.id})
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            user={
                "id": user.id,
                "email": user.email,
                "full_name": user.full_name,
                "phone": user.phone,
                "date_of_birth": user.date_of_birth,
                "address": user.address
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during login: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de la connexion: {str(e)}"
        )

@app.get("/auth/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Récupérer les informations de l'utilisateur connecté"""
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        full_name=current_user.full_name,
        phone=current_user.phone,
        date_of_birth=current_user.date_of_birth,
        address=current_user.address,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at
    )

@app.put("/auth/profile", response_model=UserResponse)
async def update_profile(
    request: UpdateProfileRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Mettre à jour le profil de l'utilisateur"""
    try:
        updated_user = update_user_profile(
            db,
            current_user.id,
            full_name=request.full_name,
            phone=request.phone,
            date_of_birth=request.date_of_birth,
            address=request.address
        )
        
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Utilisateur non trouvé"
            )
        
        return UserResponse(
            id=updated_user.id,
            email=updated_user.email,
            full_name=updated_user.full_name,
            phone=updated_user.phone,
            date_of_birth=updated_user.date_of_birth,
            address=updated_user.address,
            created_at=updated_user.created_at,
            updated_at=updated_user.updated_at
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating profile: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de la mise à jour du profil: {str(e)}"
        )

# ==================== ENDPOINTS DE RÉSERVATION ====================

@app.get("/doctors/nearby", response_model=List[DoctorResponse])
async def get_nearby_doctors(
    lat: float,
    lon: float,
    radius: int = 5000,
    db: Session = Depends(get_db)
):
    """Récupérer les médecins proches depuis OpenStreetMap"""
    try:
        # Utiliser l'endpoint existant pour trouver les médecins
        places = find_nearby_medical_places(lat, lon, radius, ['doctors'])
        
        doctors_list = []
        for place in places:
            # Vérifier si le médecin existe déjà dans la base de données
            doctor = db.query(Doctor).filter(Doctor.osm_id == str(place.get('osm_id', ''))).first()
            
            if not doctor:
                # Créer un nouveau médecin dans la base de données
                doctor = Doctor(
                    name=place.get('name', 'Médecin'),
                    specialty=place.get('specialty'),
                    address=place.get('address'),
                    latitude=place.get('lat', lat),
                    longitude=place.get('lon', lon),
                    phone=place.get('phone'),
                    website=place.get('website'),
                    osm_id=str(place.get('osm_id', ''))
                )
                db.add(doctor)
                db.commit()
                db.refresh(doctor)
            
            # Calculer la distance
            from math import radians, cos, sin, asin, sqrt
            def haversine(lon1, lat1, lon2, lat2):
                lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
                dlon = lon2 - lon1
                dlat = lat2 - lat1
                a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
                c = 2 * asin(sqrt(a))
                r = 6371  # Rayon de la Terre en km
                return c * r
            
            distance = haversine(lon, lat, doctor.longitude, doctor.latitude)
            
            doctors_list.append(DoctorResponse(
                id=doctor.id,
                name=doctor.name,
                specialty=doctor.specialty,
                address=doctor.address,
                latitude=doctor.latitude,
                longitude=doctor.longitude,
                phone=doctor.phone,
                website=doctor.website,
                distance=round(distance, 2)
            ))
        
        # Trier par distance
        doctors_list.sort(key=lambda x: x.distance if x.distance else float('inf'))
        
        return doctors_list
    except Exception as e:
        logger.error(f"Error finding nearby doctors: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de la recherche de médecins: {str(e)}"
        )

@app.post("/reservations", response_model=ReservationResponse)
async def create_reservation(
    request: CreateReservationRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Créer une nouvelle réservation"""
    try:
        # Vérifier que le médecin existe
        doctor = db.query(Doctor).filter(Doctor.id == request.doctor_id).first()
        if not doctor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Médecin non trouvé"
            )
        
        # Parser la date
        appointment_datetime = datetime.strptime(
            f"{request.appointment_date} {request.appointment_time}",
            "%Y-%m-%d %H:%M"
        )
        
        # Vérifier que la date n'est pas dans le passé
        if appointment_datetime < datetime.now():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="La date de rendez-vous ne peut pas être dans le passé"
            )
        
        # Créer la réservation
        reservation = Reservation(
            user_id=current_user.id,
            doctor_id=request.doctor_id,
            appointment_date=appointment_datetime,
            appointment_time=request.appointment_time,
            reason=request.reason,
            status="pending"
        )
        db.add(reservation)
        db.commit()
        db.refresh(reservation)
        
        return ReservationResponse(
            id=reservation.id,
            user_id=reservation.user_id,
            doctor_id=reservation.doctor_id,
            doctor_name=doctor.name,
            doctor_specialty=doctor.specialty,
            doctor_address=doctor.address,
            appointment_date=reservation.appointment_date,
            appointment_time=reservation.appointment_time,
            reason=reservation.reason,
            status=reservation.status,
            created_at=reservation.created_at
        )
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Format de date invalide: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Error creating reservation: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de la création de la réservation: {str(e)}"
        )

@app.get("/reservations", response_model=List[ReservationResponse])
async def get_my_reservations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Récupérer toutes les réservations de l'utilisateur"""
    try:
        reservations = db.query(Reservation).filter(
            Reservation.user_id == current_user.id
        ).order_by(Reservation.appointment_date.desc()).all()
        
        result = []
        for reservation in reservations:
            doctor = db.query(Doctor).filter(Doctor.id == reservation.doctor_id).first()
            result.append(ReservationResponse(
                id=reservation.id,
                user_id=reservation.user_id,
                doctor_id=reservation.doctor_id,
                doctor_name=doctor.name if doctor else "Médecin inconnu",
                doctor_specialty=doctor.specialty if doctor else None,
                doctor_address=doctor.address if doctor else None,
                appointment_date=reservation.appointment_date,
                appointment_time=reservation.appointment_time,
                reason=reservation.reason,
                status=reservation.status,
                created_at=reservation.created_at
            ))
        
        return result
    except Exception as e:
        logger.error(f"Error getting reservations: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de la récupération des réservations: {str(e)}"
        )

@app.put("/reservations/{reservation_id}/cancel")
async def cancel_reservation(
    reservation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Annuler une réservation"""
    try:
        reservation = db.query(Reservation).filter(
            Reservation.id == reservation_id,
            Reservation.user_id == current_user.id
        ).first()
        
        if not reservation:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Réservation non trouvée"
            )
        
        reservation.status = "cancelled"
        reservation.updated_at = datetime.utcnow()
        db.commit()
        
        return {"message": "Réservation annulée avec succès"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error cancelling reservation: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Erreur lors de l'annulation: {str(e)}"
        )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
