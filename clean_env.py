#!/usr/bin/env python3
"""
Nettoie le fichier .env en supprimant les doublons de MEDICAL_CHAT_API_BASE_URL
"""
from pathlib import Path

def clean_env_file():
    """Nettoie le fichier .env"""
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
        seen_medical_chat = False
        
        for line in lines:
            stripped = line.strip()
            
            # Ignorer les lignes vides et les commentaires
            if not stripped or stripped.startswith('#'):
                new_lines.append(line)
                continue
            
            # Gérer MEDICAL_CHAT_API_BASE_URL
            if stripped.startswith('MEDICAL_CHAT_API_BASE_URL='):
                if not seen_medical_chat:
                    # Garder la première occurrence qui contient ngrok ou https
                    url_value = stripped.split('=', 1)[1].strip() if '=' in stripped else ''
                    if 'ngrok' in url_value or 'https://' in url_value:
                        new_lines.append(line)
                        seen_medical_chat = True
                        print(f"✅ Gardé: {stripped}")
                    else:
                        # Ignorer localhost, on va le remplacer
                        print(f"🗑️  Supprimé (localhost): {stripped}")
                else:
                    # Ignorer les doublons
                    print(f"🗑️  Supprimé (doublon): {stripped}")
            else:
                new_lines.append(line)
        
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
    print("🧹 Nettoyage du fichier .env...")
    print()
    clean_env_file()

