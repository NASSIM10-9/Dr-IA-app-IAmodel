import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Groq API Configuration
    GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')
    
    # Model Configuration
    DEFAULT_MODEL = os.getenv('DEFAULT_MODEL', 'gemma2-9b-it')
    DEFAULT_TEMPERATURE = float(os.getenv('DEFAULT_TEMPERATURE', '0.0'))
    DEFAULT_K = int(os.getenv('DEFAULT_K', '4'))
    
    # File Paths
    KERAS_MODEL_PATH = os.getenv('KERAS_MODEL_PATH', './models/skin_cancer_model_resnet50_clean.keras')
    PERSIST_DIR = os.getenv('PERSIST_DIR', 'new_chroma_db')
    
    # API Configuration
    API_HOST = os.getenv('API_HOST', '0.0.0.0')
    API_PORT = int(os.getenv('API_PORT', '8000'))
    API_VERSION = os.getenv('API_VERSION', '1.0.0')
    
    # CORS Configuration
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')
    
    # Logging Configuration
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # Security
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here')
    
    # Database (if needed in future)
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./medical_chat.db')
