#!/usr/bin/env python3
"""
Vérifie rapidement si l'API Flask est démarrée et accessible
"""
import requests
import sys

def check_api():
    """Vérifie si l'API Flask est accessible"""
    urls_to_test = [
        "http://localhost:8000/health",
        "http://127.0.0.1:8000/health",
    ]
    
    print("🔍 Vérification de l'API Flask...")
    print()
    
    for url in urls_to_test:
        try:
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                print(f"✅ API Flask est accessible: {url}")
                print(f"   Réponse: {response.json()}")
                return True
        except requests.exceptions.ConnectionError:
            print(f"❌ API Flask n'est pas accessible: {url}")
            print("   → L'API Flask n'est pas démarrée")
        except requests.exceptions.Timeout:
            print(f"⚠️  Timeout: {url}")
        except Exception as e:
            print(f"❌ Erreur: {url} - {e}")
    
    print()
    print("💡 Pour démarrer l'API Flask:")
    print("   cd api")
    print("   python main.py")
    print()
    print("   Ou utilisez: start_api_server.bat")
    return False

if __name__ == "__main__":
    success = check_api()
    sys.exit(0 if success else 1)

