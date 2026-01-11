"""
Utilitaires de sécurité pour l'authentification et l'autorisation.
Gère le hachage des mots de passe et la génération/validation des tokens JWT.
"""

from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
import os

# Configuration du contexte de hachage de mots de passe (bcrypt)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Clé secrète pour signer les JWT (doit être dans les variables d'environnement en production)
SECRET_KEY = os.getenv("SECRET_KEY", "votre-cle-secrete-a-changer-en-production-utilisez-openssl-rand-hex-32")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 jours


def hash_password(password: str) -> str:
    """
    Hache un mot de passe en clair avec bcrypt.
    
    Args:
        password: Le mot de passe en clair
        
    Returns:
        Le mot de passe haché
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Vérifie qu'un mot de passe en clair correspond au hash stocké.
    
    Args:
        plain_password: Le mot de passe en clair fourni par l'utilisateur
        hashed_password: Le hash stocké en base de données
        
    Returns:
        True si le mot de passe est correct, False sinon
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Crée un token JWT pour authentifier l'utilisateur.
    
    Args:
        data: Les données à encoder dans le token (typiquement {"sub": user_id})
        expires_delta: Durée de validité du token (optionnel)
        
    Returns:
        Le token JWT encodé
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    Décode et valide un token JWT.
    
    Args:
        token: Le token JWT à décoder
        
    Returns:
        Les données contenues dans le token si valide, None sinon
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None
