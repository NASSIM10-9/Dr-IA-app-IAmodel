#!/usr/bin/env python3
"""
Script de nettoyage du projet - Supprime tous les fichiers inutiles
"""
import os
import shutil
from pathlib import Path

def delete_file_or_dir(path):
    """Supprime un fichier ou un dossier"""
    try:
        if os.path.isdir(path):
            shutil.rmtree(path)
            print(f"✅ Supprimé: {path}/")
        else:
            os.remove(path)
            print(f"✅ Supprimé: {path}")
    except Exception as e:
        print(f"❌ Erreur lors de la suppression de {path}: {e}")

def cleanup():
    """Nettoie le projet"""
    project_root = Path(__file__).parent
    deleted_count = 0
    
    print("🧹 Nettoyage du projet...\n")
    
    # 1. Fichiers de logs
    print("📋 Suppression des fichiers de logs...")
    for log_file in project_root.rglob("*.log"):
        delete_file_or_dir(log_file)
        deleted_count += 1
    
    # 2. Dossiers __pycache__
    print("\n📋 Suppression des dossiers __pycache__...")
    for pycache in project_root.rglob("__pycache__"):
        delete_file_or_dir(pycache)
        deleted_count += 1
    
    # 3. Fichiers de test obsolètes dans api/
    print("\n📋 Suppression des fichiers de test obsolètes...")
    api_dir = project_root / "api"
    test_files = [
        "test_simple.py",
        "test_web.html",
        "main_simple.py",
        "test_api.py",
        "start_api.py"
    ]
    for test_file in test_files:
        file_path = api_dir / test_file
        if file_path.exists():
            delete_file_or_dir(file_path)
            deleted_count += 1
    
    # 4. Dossier build/ Flutter (sera régénéré)
    print("\n📋 Suppression du dossier build/ Flutter...")
    build_dir = project_root / "Dr.Ai-main" / "Dr.Ai-main" / "build"
    if build_dir.exists():
        delete_file_or_dir(build_dir)
        deleted_count += 1
    
    # 5. Dossier flutter/ (copie du SDK Flutter, inutile)
    print("\n📋 Suppression du dossier flutter/ (SDK Flutter inutile)...")
    flutter_sdk = project_root / "flutter"
    if flutter_sdk.exists():
        delete_file_or_dir(flutter_sdk)
        deleted_count += 1
    
    # 6. Fichiers temporaires et obsolètes à la racine
    print("\n📋 Suppression des fichiers temporaires...")
    root_files_to_delete = [
        "e -i 9b9f1d5^",  # Fichier étrange
        "flutter_01.log",
        "gradle.properties",  # Devrait être dans android/
        "packages.txt",
        "labels.txt",
        "app.py",  # Dupliqué, on a api/main.py
        "start_app.py",  # Obsolète
        "skin.py",  # Scripts de test
        "skin2.py",
        "skin3.py",
        "inspect_model.py",  # Script de debug
        "clean_chroma_db.py",  # Script utilitaire, peut être gardé mais on le supprime
        "diagnose_chroma.py",  # Script de debug
        "deploy.sh",  # Script de déploiement, peut être gardé mais on le supprime
        "best_skin_model.h5",  # Modèle obsolète
        "skin_cancer_model_resnet50.keras",  # Modèle obsolète (on a models/)
    ]
    for file_name in root_files_to_delete:
        file_path = project_root / file_name
        if file_path.exists():
            delete_file_or_dir(file_path)
            deleted_count += 1
    
    # 7. Dossiers de classification obsolètes
    print("\n📋 Suppression des dossiers de classification obsolètes...")
    obsolete_dirs = [
        "image_classifier",
        "skin_classifier",
        "output"
    ]
    for dir_name in obsolete_dirs:
        dir_path = project_root / dir_name
        if dir_path.exists():
            delete_file_or_dir(dir_path)
            deleted_count += 1
    
    # 8. Fichiers de logs Android
    print("\n📋 Suppression des fichiers de logs Android...")
    android_dir = project_root / "Dr.Ai-main" / "Dr.Ai-main" / "android"
    if android_dir.exists():
        for log_file in android_dir.glob("*.log"):
            delete_file_or_dir(log_file)
            deleted_count += 1
    
    # 9. Fichiers .iml (IntelliJ IDEA, peut être régénéré)
    print("\n📋 Suppression des fichiers .iml...")
    for iml_file in project_root.rglob("*.iml"):
        delete_file_or_dir(iml_file)
        deleted_count += 1
    
    # 10. Dossier lib/flutter/ dans Dr.Ai-main (inutile)
    print("\n📋 Suppression du dossier lib/flutter/...")
    lib_flutter = project_root / "Dr.Ai-main" / "Dr.Ai-main" / "lib" / "flutter"
    if lib_flutter.exists():
        delete_file_or_dir(lib_flutter)
        deleted_count += 1
    
    print(f"\n✨ Nettoyage terminé! {deleted_count} fichiers/dossiers supprimés.")
    print("\n📝 Note: Les dossiers build/ seront régénérés lors du prochain build.")
    print("📝 Note: Les fichiers .iml peuvent être régénérés par votre IDE.")

if __name__ == "__main__":
    response = input("⚠️  Êtes-vous sûr de vouloir supprimer tous les fichiers inutiles? (oui/non): ")
    if response.lower() in ['oui', 'o', 'yes', 'y']:
        cleanup()
    else:
        print("❌ Nettoyage annulé.")

