"""
Configuration de la connexion à la base de données PostgreSQL.
Gère la session SQLAlchemy et fournit une fonction de dépendance pour FastAPI.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
import os

# URL de connexion à PostgreSQL (sera fournie via variable d'environnement)
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@db:5432/audit_conformite"
)

# Création du moteur SQLAlchemy
engine = create_engine(DATABASE_URL)

# Configuration de la session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Fonction de dépendance FastAPI pour obtenir une session de base de données.
    Garantit que la session est fermée après chaque requête.
    
    Yields:
        Session: Une session SQLAlchemy
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
