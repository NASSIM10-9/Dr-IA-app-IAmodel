#!/usr/bin/env python3
"""
Script simple pour mettre à jour automatiquement le fichier .env avec l'URL ngrok
"""
import requests
import sys
from pathlib import Path

def get_ngrok_url():
    """Récupère l'URL ngrok depuis l'API locale"""
    try:
        response = requests.get('http://127.0.0.1:4040/api/tunnels', timeout=2)
        if response.status_code == 200:
            data = response.json()
            tunnels = data.get('tunnels', [])
            for tunnel in tunnels:
                if tunnel.get('proto') == 'https':
                    public_url = tunnel.get('public_url')
                    config = tunnel.get('config', {})
                    addr = config.get('addr', '')
                    # Vérifier que c'est bien le port 8000
                    if ':8000' in addr or addr.endswith(':8000'):
                        return public_url
                    elif ':80' in addr or addr.endswith(':80'):
                        print("⚠️  Ngrok redirige vers le port 80 au lieu de 8000!")
                        print("   Redémarrez ngrok avec: ngrok http 8000")
                        return None
    except requests.exceptions.ConnectionError:
        print("❌ Ngrok n'est pas actif ou l'API n'est pas accessible")
        return None
    except Exception as e:
        print(f"❌ Erreur lors de la récupération de l'URL ngrok: {e}")
        return None
    return None

def update_env_file(ngrok_url):
    """Met à jour le fichier .env avec l'URL ngrok"""
    env_file = Path("Dr.Ai-main/Dr.Ai-main/.env")
    
    if not env_file.exists():
        print(f"❌ Fichier .env non trouvé: {env_file}")
        print("   Créez le fichier avec: MEDICAL_CHAT_API_BASE_URL=...")
        return False
    
    try:
        # Lire le fichier avec différents encodages
        content = None
        for encoding in ['utf-8', 'latin-1', 'cp1252']:
            try:
                content = env_file.read_text(encoding=encoding)
                break
            except UnicodeDecodeError:
                continue
        
        if content is None:
            print("❌ Impossible de lire le fichier .env")
            return False
        
        # Mettre à jour la ligne MEDICAL_CHAT_API_BASE_URL
        lines = content.split('\n')
        updated = False
        new_lines = []
        
        for line in lines:
            if line.startswith('MEDICAL_CHAT_API_BASE_URL='):
                new_lines.append(f'MEDICAL_CHAT_API_BASE_URL={ngrok_url}')
                updated = True
                print(f"✅ Ligne mise à jour: {line.strip()} → MEDICAL_CHAT_API_BASE_URL={ngrok_url}")
            else:
                new_lines.append(line)
        
        if not updated:
            # Ajouter la ligne si elle n'existe pas
            new_lines.append(f'MEDICAL_CHAT_API_BASE_URL={ngrok_url}')
            print(f"✅ Ligne ajoutée: MEDICAL_CHAT_API_BASE_URL={ngrok_url}")
        
        # Écrire le fichier
        env_file.write_text('\n'.join(new_lines), encoding='utf-8')
        print(f"✅ Fichier .env mis à jour: {env_file}")
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la mise à jour du fichier .env: {e}")
        return False

def main():
    print("=" * 60)
    print("🔧 MISE À JOUR AUTOMATIQUE DU FICHIER .env")
    print("=" * 60)
    print()
    
    # Récupérer l'URL ngrok
    print("📡 Récupération de l'URL ngrok...")
    ngrok_url = get_ngrok_url()
    
    if not ngrok_url:
        print("\n❌ Impossible de récupérer l'URL ngrok")
        print("\n💡 Actions à effectuer:")
        print("   1. Démarrer ngrok: ngrok http 8000")
        print("   2. Relancer ce script: python update_env.py")
        sys.exit(1)
    
    print(f"✅ URL ngrok trouvée: {ngrok_url}")
    print()
    
    # Mettre à jour le fichier .env
    print("📝 Mise à jour du fichier .env...")
    success = update_env_file(ngrok_url)
    
    if success:
        print()
        print("=" * 60)
        print("✅ SUCCÈS!")
        print("=" * 60)
        print()
        print("📱 Prochaines étapes:")
        print("   1. Redémarrer l'application Flutter")
        print("   2. Tester la connexion depuis le téléphone")
        print()
        print(f"   L'application utilisera maintenant: {ngrok_url}")
    else:
        print()
        print("❌ Échec de la mise à jour")
        print("   Mettez à jour manuellement le fichier .env:")
        print(f"   MEDICAL_CHAT_API_BASE_URL={ngrok_url}")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Opération interrompue")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

