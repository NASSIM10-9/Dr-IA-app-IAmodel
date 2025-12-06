"""
Base de données pour l'application - Utilisateurs et Réservations
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime
from pathlib import Path

# Chemin de la base de données
DB_PATH = Path(__file__).parent.parent / "database.db"
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Créer le moteur de base de données
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Modèle Utilisateur
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    date_of_birth = Column(String, nullable=True)
    address = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = Column(Integer, default=1)  # 1 = active, 0 = inactive
    
    # Relations
    reservations = relationship("Reservation", back_populates="user", cascade="all, delete-orphan")


# Modèle Médecin (depuis OpenStreetMap)
class Doctor(Base):
    __tablename__ = "doctors"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    specialty = Column(String, nullable=True)
    address = Column(String, nullable=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    phone = Column(String, nullable=True)
    website = Column(String, nullable=True)
    osm_id = Column(String, unique=True, nullable=True)  # ID OpenStreetMap
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relations
    reservations = relationship("Reservation", back_populates="doctor", cascade="all, delete-orphan")


# Modèle Réservation
class Reservation(Base):
    __tablename__ = "reservations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    appointment_date = Column(DateTime, nullable=False)
    appointment_time = Column(String, nullable=False)  # Format "HH:MM"
    reason = Column(Text, nullable=True)
    status = Column(String, default="pending")  # pending, confirmed, cancelled, completed
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    user = relationship("User", back_populates="reservations")
    doctor = relationship("Doctor", back_populates="reservations")


# Créer toutes les tables
def init_db():
    """Initialise la base de données et crée les tables"""
    Base.metadata.create_all(bind=engine)
    print(f"✅ Base de données initialisée: {DB_PATH}")


# Obtenir une session de base de données
def get_db():
    """Générateur pour obtenir une session de base de données"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Initialiser la base de données au démarrage
if __name__ == "__main__":
    init_db()
    print("✅ Base de données créée avec succès!")

