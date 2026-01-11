"""
Dépendances FastAPI réutilisables pour l'authentification et l'autorisation.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional

from .database import get_db
from .models import User
from .security import decode_access_token

# Schéma de sécurité pour extraire le token Bearer de l'en-tête Authorization
security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """
    Dépendance FastAPI pour obtenir l'utilisateur actuellement authentifié.
    
    Cette fonction:
    1. Extrait le token JWT de l'en-tête Authorization
    2. Décode et valide le token
    3. Récupère l'utilisateur correspondant en base de données
    4. Vérifie que le compte est actif
    
    Args:
        credentials: Les credentials Bearer extraits de l'en-tête
        db: La session de base de données
        
    Returns:
        L'objet User correspondant à l'utilisateur authentifié
        
    Raises:
        HTTPException: Si le token est invalide ou l'utilisateur n'existe pas
    """
    token = credentials.credentials
    
    # Décoder le token
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide ou expiré",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Extraire l'ID utilisateur du token
    user_id: Optional[int] = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Récupérer l'utilisateur en base de données
    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Utilisateur non trouvé",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Vérifier que le compte est actif
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Compte désactivé"
        )
    
    return user


def require_credits(min_credits: int):
    """
    Factory de dépendances pour vérifier qu'un utilisateur a suffisamment de crédits.
    
    Args:
        min_credits: Le nombre minimum de crédits requis
        
    Returns:
        Une fonction de dépendance qui vérifie le solde de crédits
    """
    def check_credits(current_user: User = Depends(get_current_user)) -> User:
        if current_user.remaining_credits < min_credits:
            raise HTTPException(
                status_code=status.HTTP_402_PAYMENT_REQUIRED,
                detail=f"Crédits insuffisants. Vous avez {current_user.remaining_credits} crédits, {min_credits} requis."
            )
        return current_user
    
    return check_credits
