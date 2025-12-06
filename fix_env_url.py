#!/usr/bin/env python3
"""
Script pour nettoyer le fichier .env et ne garder que l'URL ngrok
"""
from pathlib import Path

def fix_env_file():
    """Nettoie le fichier .env et ne garde que l'URL ngrok"""
    env_file = Path("Dr.Ai-main/Dr.Ai-main/.env")
    
    if not env_file.exists():
        print("❌ Fichier .env non trouvé")
        return False
    
    try:
        # Lire avec différents encodages
        content = None
        for encoding in ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']:
            try:
                content = env_file.read_text(encoding=encoding)
                break
            except UnicodeDecodeError:
                continue
        
        if content is None:
            print("❌ Impossible de lire le fichier .env")
            return False
        
        lines = content.split('\n')
        new_lines = []
        ngrok_url = None
        
        # Trouver l'URL ngrok
        for line in lines:
            stripped = line.strip()
            if stripped.startswith('MEDICAL_CHAT_API_BASE_URL='):
                url_value = stripped.split('=', 1)[1].strip() if '=' in stripped else ''
                if 'ngrok' in url_value or 'https://' in url_value:
                    ngrok_url = url_value
                    break
        
        # Reconstruire le fichier
        for line in lines:
            stripped = line.strip()
            
            # Ignorer les lignes vides et les commentaires
            if not stripped or stripped.startswith('#'):
                new_lines.append(line)
                continue
            
            # Gérer MEDICAL_CHAT_API_BASE_URL
            if stripped.startswith('MEDICAL_CHAT_API_BASE_URL='):
                if ngrok_url:
                    # Remplacer toutes les occurrences par l'URL ngrok
                    new_lines.append(f'MEDICAL_CHAT_API_BASE_URL={ngrok_url}')
                    print(f"✅ URL ngrok configurée: {ngrok_url}")
                    ngrok_url = None  # Ne garder qu'une seule occurrence
                else:
                    # Ignorer les autres occurrences
                    print(f"🗑️  Supprimé: {stripped}")
            else:
                new_lines.append(line)
        
        # Si aucune URL ngrok trouvée, essayer de la récupérer depuis ngrok
        if not any('MEDICAL_CHAT_API_BASE_URL=' in line for line in new_lines):
            try:
                import requests
                response = requests.get('http://127.0.0.1:4040/api/tunnels', timeout=2)
                if response.status_code == 200:
                    data = response.json()
                    tunnels = data.get('tunnels', [])
                    for tunnel in tunnels:
                        if tunnel.get('proto') == 'https':
                            ngrok_url = tunnel.get('public_url')
                            new_lines.append(f'MEDICAL_CHAT_API_BASE_URL={ngrok_url}')
                            print(f"✅ URL ngrok récupérée depuis ngrok: {ngrok_url}")
                            break
            except:
                pass
        
        # Écrire le fichier nettoyé
        new_content = '\n'.join(new_lines)
        env_file.write_text(new_content, encoding='utf-8')
        print(f"✅ Fichier .env nettoyé: {env_file}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🔧 Nettoyage du fichier .env...")
    print()
    fix_env_file()

