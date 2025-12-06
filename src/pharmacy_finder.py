import requests
import json
import logging
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
import time

logger = logging.getLogger(__name__)

@dataclass
class MedicalPlace:
    """Classe pour représenter un lieu médical"""
    name: str
    type: str  # 'pharmacy', 'hospital', 'doctor', 'clinic'
    latitude: float
    longitude: float
    address: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    opening_hours: Optional[str] = None
    distance: Optional[float] = None

class PharmacyFinder:
    """Classe pour trouver les lieux médicaux près d'une localisation"""
    
    def __init__(self):
        # Plusieurs serveurs Overpass en fallback
        self.base_urls = [
            "https://overpass-api.de/api/interpreter",
            "https://overpass.kumi.systems/api/interpreter",
            "https://overpass.openstreetmap.fr/api/interpreter",
        ]
        self.current_url_index = 0
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'MedicalChatbot/1.0 (https://github.com/your-repo)'
        })
        # Timeout plus long pour les grandes requêtes
        self.timeout = 60
    
    def _build_overpass_query(self, lat: float, lon: float, radius: int = 5000, place_types: List[str] = None) -> str:
        """
        Construit la requête Overpass optimisée pour trouver les lieux médicaux
        """
        if place_types is None:
            place_types = ['pharmacy', 'hospital', 'clinic', 'doctors']
        
        # Requête optimisée : utiliser une seule requête avec regex pour tous les types
        # Timeout adaptatif selon le rayon
        timeout = min(180, max(60, radius // 1000))  # 60s minimum, 180s maximum
        
        # Construire une requête plus efficace avec union
        query = f"""
[out:json][timeout:{timeout}];
(
  node["amenity"~"^(pharmacy|hospital|clinic|doctors|medical_centre)$"](around:{radius},{lat},{lon});
  way["amenity"~"^(pharmacy|hospital|clinic|doctors|medical_centre)$"](around:{radius},{lat},{lon});
  relation["amenity"~"^(pharmacy|hospital|clinic|doctors|medical_centre)$"](around:{radius},{lat},{lon});
  node["healthcare"~"^(doctor|hospital|clinic|pharmacy)$"](around:{radius},{lat},{lon});
  way["healthcare"~"^(doctor|hospital|clinic|pharmacy)$"](around:{radius},{lat},{lon});
);
out center tags;
"""
        return query
    
    def _parse_osm_response(self, data: Dict) -> List[MedicalPlace]:
        """Parse la réponse OSM et extrait les informations des lieux médicaux"""
        places = []
        
        if 'elements' not in data:
            return places
        
        for element in data['elements']:
            if element['type'] not in ['node', 'way', 'relation']:
                continue
            
            tags = element.get('tags', {})
            
            # Déterminer le type de lieu (vérifier amenity et healthcare)
            place_type = None
            amenity = tags.get('amenity', '').lower()
            healthcare = tags.get('healthcare', '').lower()
            
            # Priorité aux tags amenity
            if amenity == 'pharmacy':
                place_type = 'pharmacy'
            elif amenity == 'hospital':
                place_type = 'hospital'
            elif amenity == 'clinic' or amenity == 'medical_centre':
                place_type = 'clinic'
            elif amenity == 'doctors':
                place_type = 'doctors'
            # Sinon vérifier healthcare
            elif healthcare in ['doctor', 'doctors', 'general_practitioner']:
                place_type = 'doctors'
            elif healthcare == 'hospital':
                place_type = 'hospital'
            elif healthcare == 'clinic':
                place_type = 'clinic'
            elif healthcare == 'pharmacy':
                place_type = 'pharmacy'
            
            if not place_type:
                continue
            
            # Extraire les coordonnées
            lat = lon = None
            if element['type'] == 'node':
                lat = element.get('lat')
                lon = element.get('lon')
            elif element['type'] in ['way', 'relation'] and 'center' in element:
                lat = element['center'].get('lat')
                lon = element['center'].get('lon')
            
            if lat is None or lon is None:
                continue
            
            # Construire l'adresse complète
            address_parts = []
            if tags.get('addr:housenumber'):
                address_parts.append(tags.get('addr:housenumber'))
            if tags.get('addr:street'):
                address_parts.append(tags.get('addr:street'))
            if tags.get('addr:city'):
                address_parts.append(tags.get('addr:city'))
            if tags.get('addr:postcode'):
                address_parts.append(tags.get('addr:postcode'))
            
            full_address = tags.get('addr:full') or ' '.join(address_parts) if address_parts else None
            
            # Créer l'objet MedicalPlace
            place = MedicalPlace(
                name=tags.get('name') or tags.get('operator') or f"{place_type.title()} (Sans nom)",
                type=place_type,
                latitude=lat,
                longitude=lon,
                address=full_address,
                phone=tags.get('phone') or tags.get('contact:phone') or tags.get('contact:mobile'),
                website=tags.get('website') or tags.get('contact:website'),
                opening_hours=tags.get('opening_hours')
            )
            places.append(place)
        
        return places
    
    def find_medical_places(self, lat: float, lon: float, radius: int = 5000, 
                           place_types: List[str] = None, max_retries: int = 3) -> List[MedicalPlace]:
        """
        Trouve les lieux médicaux près d'une localisation donnée avec retry automatique
        
        Args:
            lat: Latitude
            lon: Longitude
            radius: Rayon de recherche en mètres (défaut: 5000m)
            place_types: Types de lieux à rechercher (défaut: tous)
            max_retries: Nombre maximum de tentatives avec différents serveurs
        
        Returns:
            Liste des lieux médicaux trouvés
        """
        logger.info(f"Recherche de lieux médicaux près de ({lat}, {lon}) dans un rayon de {radius}m")
        
        query = self._build_overpass_query(lat, lon, radius, place_types)
        
        # Essayer avec chaque serveur jusqu'à ce qu'un fonctionne
        for attempt in range(max_retries):
            for url_index, base_url in enumerate(self.base_urls):
                try:
                    logger.info(f"Tentative {attempt + 1}/{max_retries} avec serveur {url_index + 1}: {base_url}")
                    
                    response = self.session.post(
                        base_url, 
                        data={'data': query},
                        timeout=self.timeout,
                        stream=False
                    )
                    response.raise_for_status()
                    
                    data = response.json()
                    
                    # Vérifier si la réponse contient une erreur
                    if 'remark' in data and 'runtime' in data.get('remark', '').lower():
                        logger.warning(f"Erreur runtime du serveur: {data.get('remark')}")
                        continue
                    
                    places = self._parse_osm_response(data)
                    
                    logger.info(f"✅ Trouvé {len(places)} lieux médicaux avec {base_url}")
                    self.current_url_index = url_index  # Mémoriser le serveur qui fonctionne
                    return places
                    
                except requests.exceptions.Timeout as e:
                    logger.warning(f"Timeout avec {base_url}: {e}")
                    continue
                except requests.exceptions.HTTPError as e:
                    if e.response.status_code == 504:
                        logger.warning(f"Gateway Timeout avec {base_url}, essai suivant...")
                        continue
                    logger.warning(f"Erreur HTTP {e.response.status_code} avec {base_url}: {e}")
                    continue
                except requests.exceptions.RequestException as e:
                    logger.warning(f"Erreur de requête avec {base_url}: {e}")
                    continue
                except json.JSONDecodeError as e:
                    logger.warning(f"Erreur de parsing JSON avec {base_url}: {e}")
                    continue
                except Exception as e:
                    logger.warning(f"Erreur inattendue avec {base_url}: {e}")
                    continue
            
            # Attendre avant de réessayer
            if attempt < max_retries - 1:
                wait_time = (attempt + 1) * 2  # 2s, 4s, 6s...
                logger.info(f"Attente de {wait_time}s avant nouvelle tentative...")
                time.sleep(wait_time)
        
        logger.error(f"❌ Échec après {max_retries} tentatives avec tous les serveurs")
        return []
    
    def calculate_distance(self, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calcule la distance entre deux points (formule de Haversine)
        """
        import math
        
        R = 6371000  # Rayon de la Terre en mètres
        
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = (math.sin(delta_lat / 2) ** 2 + 
             math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        
        return R * c
    
    def find_medical_places_with_distance(self, lat: float, lon: float, radius: int = 5000,
                                        place_types: List[str] = None) -> List[MedicalPlace]:
        """
        Trouve les lieux médicaux avec calcul de distance
        """
        places = self.find_medical_places(lat, lon, radius, place_types)
        
        # Calculer les distances
        for place in places:
            place.distance = self.calculate_distance(lat, lon, place.latitude, place.longitude)
        
        # Trier par distance
        places.sort(key=lambda x: x.distance if x.distance else float('inf'))
        
        return places
    
    def get_place_info(self, place: MedicalPlace) -> str:
        """
        Retourne une description formatée d'un lieu médical
        """
        distance_str = f"{place.distance:.0f}m" if place.distance else "Distance inconnue"
        
        info = f"🏥 **{place.name}** ({place.type.title()})\n"
        info += f"📍 Distance: {distance_str}\n"
        
        if place.address:
            info += f"📍 Adresse: {place.address}\n"
        
        if place.phone:
            info += f"📞 Téléphone: {place.phone}\n"
        
        if place.website:
            info += f"🌐 Site web: {place.website}\n"
        
        if place.opening_hours:
            info += f"🕒 Horaires: {place.opening_hours}\n"
        
        return info

def find_nearby_medical_places(lat: float, lon: float, radius: int = 5000, 
                             place_types: List[str] = None) -> List[MedicalPlace]:
    """
    Fonction utilitaire pour trouver les lieux médicaux près d'une localisation
    """
    finder = PharmacyFinder()
    return finder.find_medical_places_with_distance(lat, lon, radius, place_types) 