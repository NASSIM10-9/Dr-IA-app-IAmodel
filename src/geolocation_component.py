import streamlit as st
import streamlit.components.v1 as components
import json

def geolocation_component():
    """
    Composant personnalisé pour la géolocalisation
    """
    
    # Code HTML/JavaScript pour la géolocalisation
    geolocation_html = """
    <div id="geolocation-container">
        <button id="geolocation-btn" style="
            background-color: #4CAF50;
            border: none;
            color: white;
            padding: 10px 20px;
            text-align: center;
            text-decoration: none;
            display: inline-block;
            font-size: 16px;
            margin: 4px 2px;
            cursor: pointer;
            border-radius: 4px;
        ">📍 Obtenir ma localisation</button>
        
        <div id="geolocation-result" style="margin-top: 10px;"></div>
        
        <script>
        document.getElementById('geolocation-btn').addEventListener('click', function() {
            const resultDiv = document.getElementById('geolocation-result');
            resultDiv.innerHTML = '<div style="padding: 10px; background-color: #fff3cd; border: 1px solid #ffeaa7; border-radius: 4px;">🔍 Demande de géolocalisation en cours...</div>';
            
            if (navigator.geolocation) {
                const options = {
                    enableHighAccuracy: true,
                    timeout: 10000,
                    maximumAge: 0
                };
                
                navigator.geolocation.getCurrentPosition(
                    function(position) {
                        const lat = position.coords.latitude;
                        const lon = position.coords.longitude;
                        const accuracy = position.coords.accuracy;
                        
                        resultDiv.innerHTML = `
                            <div style="padding: 10px; background-color: #e8f5e8; border: 1px solid #4CAF50; border-radius: 4px; margin: 5px 0;">
                                ✅ <strong>Localisation trouvée!</strong><br>
                                Latitude: ${lat.toFixed(4)}<br>
                                Longitude: ${lon.toFixed(4)}<br>
                                Précision: ${accuracy}m
                            </div>
                        `;
                        
                        // Stocker les coordonnées dans localStorage pour les récupérer côté Streamlit
                        localStorage.setItem('geolocation_lat', lat);
                        localStorage.setItem('geolocation_lon', lon);
                        localStorage.setItem('geolocation_accuracy', accuracy);
                        
                        // Déclencher un événement personnalisé
                        const event = new CustomEvent('geolocationSuccess', {
                            detail: { lat: lat, lon: lon, accuracy: accuracy }
                        });
                        document.dispatchEvent(event);
                        
                    },
                    function(error) {
                        let errorMessage = "Erreur de géolocalisation: ";
                        switch(error.code) {
                            case error.PERMISSION_DENIED:
                                errorMessage += "Accès refusé. Veuillez autoriser l'accès à votre localisation dans les paramètres de votre navigateur.";
                                break;
                            case error.POSITION_UNAVAILABLE:
                                errorMessage += "Informations de localisation indisponibles. Vérifiez votre connexion GPS.";
                                break;
                            case error.TIMEOUT:
                                errorMessage += "Délai d'attente dépassé. Vérifiez votre connexion internet.";
                                break;
                            default:
                                errorMessage += "Erreur inconnue: " + error.message;
                        }
                        
                        resultDiv.innerHTML = `
                            <div style="padding: 10px; background-color: #ffebee; border: 1px solid #f44336; border-radius: 4px; margin: 5px 0;">
                                ❌ <strong>Erreur:</strong> ${errorMessage}
                            </div>
                        `;
                    },
                    options
                );
            } else {
                resultDiv.innerHTML = `
                    <div style="padding: 10px; background-color: #ffebee; border: 1px solid #f44336; border-radius: 4px; margin: 5px 0;">
                        ❌ La géolocalisation n'est pas supportée par ce navigateur.
                    </div>
                `;
            }
        });
        </script>
    </div>
    """
    
    # Afficher le composant
    components.html(geolocation_html, height=200)

def get_geolocation_from_session():
    """
    Récupère les coordonnées de géolocalisation depuis la session
    """
    if 'geolocation_lat' in st.session_state and 'geolocation_lon' in st.session_state:
        return st.session_state.geolocation_lat, st.session_state.geolocation_lon
    return None, None

def set_geolocation_in_session(lat: float, lon: float):
    """
    Stocke les coordonnées de géolocalisation dans la session
    """
    st.session_state.geolocation_lat = lat
    st.session_state.geolocation_lon = lon 