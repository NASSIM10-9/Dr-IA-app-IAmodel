import re
import logging
from typing import List, Optional, Tuple, Dict
from dataclasses import dataclass

from .pharmacy_finder import find_nearby_medical_places, MedicalPlace

logger = logging.getLogger(__name__)

@dataclass
class MedicalSearchRequest:
    """Représente une demande de recherche médicale détectée dans le chat"""
    medical_type: str
    location_mentioned: bool
    coordinates: Optional[Tuple[float, float]] = None
    radius: int = 5000

class MedicalSearchDetector:
    """Détecte les demandes de recherche de médecins dans le chat"""
    
    def __init__(self):
        # Types de médecins et leurs variations
        self.medical_types = {
            'cardiologue': ['cardiologue', 'cardiologie', 'cœur', 'cardiaque'],
            'dermatologue': ['dermatologue', 'dermatologie', 'peau', 'dermatose'],
            'gynécologue': ['gynécologue', 'gynécologie', 'femme', 'gynéco'],
            'ophtalmologue': ['ophtalmologue', 'ophtalmologie', 'yeux', 'vue', 'ophtalmo'],
            'orthopédiste': ['orthopédiste', 'orthopédie', 'os', 'articulation'],
            'pédiatre': ['pédiatre', 'pédiatrie', 'enfant', 'bébé'],
            'psychiatre': ['psychiatre', 'psychiatrie', 'mental', 'psychologie'],
            'neurologue': ['neurologue', 'neurologie', 'cerveau', 'nerf'],
            'gastroentérologue': ['gastroentérologue', 'gastroentérologie', 'estomac', 'intestin'],
            'rhumatologue': ['rhumatologue', 'rhumatologie', 'rhumatisme', 'articulation'],
            'urologue': ['urologue', 'urologie', 'urinaire'],
            'endocrinologue': ['endocrinologue', 'endocrinologie', 'hormone', 'diabète'],
            'médecin_généraliste': ['médecin généraliste', 'généraliste', 'médecin de famille', 'docteur'],
            'pharmacie': ['pharmacie', 'pharmacien', 'médicament'],
            'hôpital': ['hôpital', 'centre hospitalier', 'urgence'],
            'clinique': ['clinique', 'centre médical'],
            'dentiste': ['dentiste', 'dentaire', 'dent'],
            'kinésithérapeute': ['kinésithérapeute', 'kiné', 'physiothérapie'],
            'ostéopathe': ['ostéopathe', 'ostéopathie'],
            'chirurgien': ['chirurgien', 'chirurgie']
        }
        
        # Mots-clés pour détecter une demande de recherche
        self.search_keywords = [
            'trouver', 'chercher', 'rechercher', 'près de', 'proche de', 'autour de',
            'dans les environs', 'dans le coin', 'dans ma région', 'dans ma ville',
            'le plus proche', 'le plus près', 'le plus près de moi', 'près de chez moi',
            'dans ma zone', 'dans mon quartier', 'dans ma localité'
        ]
        
        # Mots-clés pour la localisation
        self.location_keywords = [
            'près de', 'proche de', 'autour de', 'dans les environs', 'dans le coin',
            'dans ma région', 'dans ma ville', 'près de chez moi', 'dans ma zone',
            'dans mon quartier', 'dans ma localité', 'le plus proche', 'le plus près'
        ]
    
    def detect_medical_search(self, message: str) -> Optional[MedicalSearchRequest]:
        """
        Détecte si le message contient une demande de recherche de médecin
        """
        message_lower = message.lower()
        
        # Vérifier s'il y a des mots-clés de recherche
        has_search_keywords = any(keyword in message_lower for keyword in self.search_keywords)
        
        if not has_search_keywords:
            return None
        
        # Détecter le type de médecin
        detected_type = None
        for medical_type, keywords in self.medical_types.items():
            if any(keyword in message_lower for keyword in keywords):
                detected_type = medical_type
                break
        
        if not detected_type:
            return None
        
        # Vérifier s'il y a une mention de localisation
        location_mentioned = any(keyword in message_lower for keyword in self.location_keywords)
        
        return MedicalSearchRequest(
            medical_type=detected_type,
            location_mentioned=location_mentioned
        )
    
    def extract_location_from_message(self, message: str) -> Optional[Tuple[float, float]]:
        """
        Extrait les coordonnées GPS du message si elles sont mentionnées
        """
        # Pattern pour les coordonnées GPS (latitude, longitude)
        coord_pattern = r'(-?\d+\.\d+)[,\s]+(-?\d+\.\d+)'
        match = re.search(coord_pattern, message)
        
        if match:
            try:
                lat = float(match.group(1))
                lon = float(match.group(2))
                if -90 <= lat <= 90 and -180 <= lon <= 180:
                    return (lat, lon)
            except ValueError:
                pass
        
        return None

def integrate_medical_search_in_chat(
    message: str, 
    user_lat: float = 48.8566, 
    user_lon: float = 2.3522,
    radius: int = 5000
) -> Tuple[str, Optional[List[MedicalPlace]]]:
    """
    Intègre la recherche de médecins dans le chat
    
    Returns:
        Tuple[str, Optional[List[MedicalPlace]]]: (message_processed, places_found)
    """
    detector = MedicalSearchDetector()
    
    # Détecter si c'est une demande de recherche médicale
    search_request = detector.detect_medical_search(message)
    
    if not search_request:
        return message, None
    
    # Extraire les coordonnées du message ou utiliser celles par défaut
    coordinates = detector.extract_location_from_message(message)
    if coordinates:
        lat, lon = coordinates
    else:
        lat, lon = user_lat, user_lon
    
    # Mapper le type de médecin vers les types de lieux OSM
    type_mapping = {
        'cardiologue': ['doctors'],
        'dermatologue': ['doctors'],
        'gynécologue': ['doctors'],
        'ophtalmologue': ['doctors'],
        'orthopédiste': ['doctors'],
        'pédiatre': ['doctors'],
        'psychiatre': ['doctors'],
        'neurologue': ['doctors'],
        'gastroentérologue': ['doctors'],
        'rhumatologue': ['doctors'],
        'urologue': ['doctors'],
        'endocrinologue': ['doctors'],
        'médecin_généraliste': ['doctors'],
        'pharmacie': ['pharmacy'],
        'hôpital': ['hospital'],
        'clinique': ['clinic'],
        'dentiste': ['doctors'],
        'kinésithérapeute': ['doctors'],
        'ostéopathe': ['doctors'],
        'chirurgien': ['doctors']
    }
    
    place_types = type_mapping.get(search_request.medical_type, ['doctors'])
    
    try:
        # Rechercher les lieux médicaux
        places = find_nearby_medical_places(lat, lon, radius, place_types)
        
        if places:
            # Filtrer par type de médecin si nécessaire
            if search_request.medical_type in ['cardiologue', 'dermatologue', 'gynécologue', 'ophtalmologue', 'orthopédiste', 'pédiatre', 'psychiatre', 'neurologue', 'gastroentérologue', 'rhumatologue', 'urologue', 'endocrinologue', 'médecin_généraliste', 'dentiste', 'kinésithérapeute', 'ostéopathe', 'chirurgien']:
                # Pour les spécialistes, on garde tous les médecins car OSM ne distingue pas toujours les spécialités
                filtered_places = places
            else:
                filtered_places = places
            
            return message, filtered_places[:5]  # Limiter à 5 résultats
        else:
            return message, []
            
    except Exception as e:
        logger.error(f"Erreur lors de la recherche de lieux médicaux: {e}")
        return message, None

def format_medical_search_results(places: List[MedicalPlace], medical_type: str) -> str:
    """
    Formate les résultats de recherche pour l'affichage dans le chat
    """
    if not places:
        return f"❌ Aucun {medical_type} trouvé dans votre région. Essayez d'augmenter le rayon de recherche ou vérifiez votre localisation."
    
    result = f"🏥 **{medical_type.title()}s trouvés près de vous :**\n\n"
    
    for i, place in enumerate(places[:5], 1):
        distance_str = f"{place.distance:.0f}m" if place.distance else "Distance inconnue"
        
        result += f"**{i}. {place.name}**\n"
        result += f"📍 Distance: {distance_str}\n"
        
        if place.address:
            result += f"🏠 Adresse: {place.address}\n"
        
        if place.phone:
            result += f"📞 Téléphone: {place.phone}\n"
        
        if place.website:
            result += f"🌐 Site web: {place.website}\n"
        
        if place.opening_hours:
            result += f"🕒 Horaires: {place.opening_hours}\n"
        
        result += "\n"
    
    result += "💡 *Ces résultats sont basés sur les données OpenStreetMap. Vérifiez les informations avant de vous déplacer.*"
    
    return result 