"""
Modèles de données pour l'application d'audit de conformité.
Utilise SQLAlchemy comme ORM (Object-Relational Mapping).
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class User(Base):
    """
    Modèle représentant un utilisateur de la plateforme.
    
    Attributs:
        id: Identifiant unique auto-incrémenté
        email: Adresse email (unique, utilisée pour le login)
        hashed_password: Mot de passe hashé avec bcrypt
        remaining_credits: Nombre de crédits IA restants
        signup_date: Date et heure d'inscription (pour la période d'essai)
        is_active: Statut du compte (actif ou désactivé)
        created_at: Date de création de l'enregistrement
        updated_at: Date de dernière modification
    """
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    remaining_credits = Column(Integer, default=50, nullable=False)  # 50 crédits gratuits à l'inscription
    signup_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, credits={self.remaining_credits})>"
