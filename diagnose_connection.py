#!/usr/bin/env python3
"""
Script de diagnostic pour vérifier la connexion entre l'application Flutter et l'API Flask
"""
import requests
import subprocess
import json
import sys
from pathlib import Path

def check_ngrok():
    """Vérifie si ngrok est en cours d'exécution et récupère l'URL"""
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
                    return public_url, addr
    except:
        pass
    return None, None

def test_api_connection(url):
    """Teste la connexion à l'API"""
    try:
        headers = {
            'ngrok-skip-browser-warning': 'true',
            'User-Agent': 'DrAI-Mobile-App/1.0',
        }
        response = requests.get(f'{url}/health', headers=headers, timeout=5)
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, f"Status code: {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "Connection refused - L'API n'est pas démarrée"
    except requests.exceptions.Timeout:
        return False, "Timeout - L'API ne répond pas"
    except Exception as e:
        return False, f"Erreur: {str(e)}"

def get_local_ip():
    """Récupère l'IP locale du PC"""
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return None

def main():
    print("=" * 70)
    print("🔍 DIAGNOSTIC DE CONNEXION - Flutter App ↔ Flask API")
    print("=" * 70)
    
    # 1. Vérifier ngrok
    print("\n📡 Étape 1: Vérification de ngrok...")
    ngrok_url, ngrok_addr = check_ngrok()
    if ngrok_url:
        print(f"✅ Ngrok est actif")
        print(f"   URL publique: {ngrok_url}")
        print(f"   Redirige vers: {ngrok_addr}")
        
        if ':80' in ngrok_addr or ngrok_addr.endswith(':80'):
            print("   ⚠️  ATTENTION: Ngrok redirige vers le port 80!")
            print("   ⚠️  Vous devez redémarrer ngrok avec: ngrok http 8000")
        else:
            print("   ✅ Port correct")
    else:
        print("❌ Ngrok n'est pas actif")
        print("   💡 Pour démarrer: ngrok http 8000")
    
    # 2. Vérifier l'IP locale
    print("\n🌐 Étape 2: IP locale du PC...")
    local_ip = get_local_ip()
    if local_ip:
        print(f"✅ IP locale: {local_ip}")
        local_url = f"http://{local_ip}:8000"
        print(f"   URL locale: {local_url}")
    else:
        print("❌ Impossible de déterminer l'IP locale")
        local_url = None
    
    # 3. Lire le fichier .env
    print("\n📄 Étape 3: Configuration dans .env...")
    env_file = Path("Dr.Ai-main/Dr.Ai-main/.env")
    env_url = None
    if env_file.exists():
        try:
            content = env_file.read_text(encoding='utf-8')
            for line in content.split('\n'):
                if line.startswith('MEDICAL_CHAT_API_BASE_URL='):
                    env_url = line.split('=', 1)[1].strip()
                    print(f"✅ URL trouvée dans .env: {env_url}")
                    break
        except Exception as e:
            print(f"❌ Erreur lors de la lecture de .env: {e}")
    else:
        print("❌ Fichier .env non trouvé")
    
    # 4. Tester les connexions
    print("\n🧪 Étape 4: Tests de connexion...")
    
    urls_to_test = []
    if ngrok_url:
        urls_to_test.append(("Ngrok (URL publique)", ngrok_url))
    if local_url:
        urls_to_test.append(("IP locale", local_url))
    if env_url and env_url not in [ngrok_url, local_url]:
        urls_to_test.append(("URL du .env", env_url))
    
    working_urls = []
    for name, url in urls_to_test:
        print(f"\n   Test: {name} ({url})")
        success, result = test_api_connection(url)
        if success:
            print(f"   ✅ Connexion réussie!")
            working_urls.append((name, url))
        else:
            print(f"   ❌ Échec: {result}")
    
    # 5. Recommandations
    print("\n" + "=" * 70)
    print("💡 RECOMMANDATIONS")
    print("=" * 70)
    
    if not working_urls:
        print("\n❌ Aucune connexion fonctionnelle trouvée!")
        print("\n📋 Actions à effectuer:")
        print("   1. Démarrer l'API Flask:")
        print("      cd api")
        print("      python main.py")
        print("\n   2. Démarrer ngrok (dans un autre terminal):")
        print("      ngrok http 8000")
        print("\n   3. Mettre à jour le fichier .env avec l'URL ngrok:")
        print("      MEDICAL_CHAT_API_BASE_URL=https://votre-url-ngrok.ngrok-free.dev")
    else:
        best_name, best_url = working_urls[0]
        print(f"\n✅ URL recommandée: {best_url} ({best_name})")
        
        if env_url != best_url:
            print(f"\n⚠️  L'URL dans .env ({env_url}) ne correspond pas à l'URL fonctionnelle!")
            print(f"\n📝 Mettez à jour le fichier .env:")
            print(f"   MEDICAL_CHAT_API_BASE_URL={best_url}")
            
            # Proposer de mettre à jour automatiquement
            if env_file.exists():
                try:
                    content = env_file.read_text(encoding='utf-8')
                    new_content = []
                    updated = False
                    for line in content.split('\n'):
                        if line.startswith('MEDICAL_CHAT_API_BASE_URL='):
                            new_content.append(f'MEDICAL_CHAT_API_BASE_URL={best_url}')
                            updated = True
                        else:
                            new_content.append(line)
                    
                    if updated:
                        env_file.write_text('\n'.join(new_content), encoding='utf-8')
                        print(f"   ✅ Fichier .env mis à jour automatiquement!")
                except Exception as e:
                    print(f"   ❌ Erreur lors de la mise à jour: {e}")
                    print(f"   📝 Mettez à jour manuellement le fichier .env")
    
    # 6. Vérifications spécifiques pour le téléphone
    print("\n" + "=" * 70)
    print("📱 VÉRIFICATIONS POUR LE TÉLÉPHONE")
    print("=" * 70)
    
    if env_url and 'localhost' in env_url:
        print("\n❌ PROBLÈME DÉTECTÉ: .env contient 'localhost'")
        print("   Le téléphone ne peut pas accéder à 'localhost'!")
        print("   Utilisez l'URL ngrok ou l'IP locale du PC")
    
    if ngrok_url:
        print(f"\n✅ Pour le téléphone, utilisez l'URL ngrok: {ngrok_url}")
        print("   Cette URL fonctionne depuis n'importe quel réseau")
    elif local_url:
        print(f"\n⚠️  Pour le téléphone sur le même Wi-Fi, utilisez: {local_url}")
        print("   Assurez-vous que le téléphone et le PC sont sur le même réseau")
    
    print("\n" + "=" * 70)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Diagnostic interrompu")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Erreur lors du diagnostic: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

