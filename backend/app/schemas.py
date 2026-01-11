"""
Schémas Pydantic pour la validation et la sérialisation des données.
Ces schémas définissent la structure des données échangées via l'API.
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    """
    Schéma pour la création d'un nouvel utilisateur (inscription).
    """
    email: EmailStr = Field(..., description="Adresse email de l'utilisateur")
    password: str = Field(..., min_length=8, description="Mot de passe (minimum 8 caractères)")


class UserLogin(BaseModel):
    """
    Schéma pour la connexion d'un utilisateur.
    """
    email: EmailStr = Field(..., description="Adresse email de l'utilisateur")
    password: str = Field(..., description="Mot de passe de l'utilisateur")


class UserResponse(BaseModel):
    """
    Schéma pour la réponse contenant les informations d'un utilisateur.
    N'inclut jamais le mot de passe hashé.
    """
    id: int
    email: str
    remaining_credits: int
    signup_date: datetime
    is_active: bool
    
    class Config:
        from_attributes = True  # Permet la conversion depuis un modèle SQLAlchemy


class TokenResponse(BaseModel):
    """
    Schéma pour la réponse après une connexion réussie.
    """
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class CreditBalance(BaseModel):
    """
    Schéma pour afficher le solde de crédits d'un utilisateur.
    """
    remaining_credits: int
    is_trial_active: bool
    days_remaining_in_trial: Optional[int] = None
