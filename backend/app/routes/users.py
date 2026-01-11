"""
Routes API pour la gestion des utilisateurs.
Gère l'inscription, la connexion et la consultation du profil.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from ..database import get_db
from ..models import User
from ..schemas import UserCreate, UserLogin, UserResponse, TokenResponse, CreditBalance
from ..security import hash_password, verify_password, create_access_token
from ..dependencies import get_current_user

router = APIRouter(prefix="/api/users", tags=["users"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Inscription d'un nouvel utilisateur.
    
    Processus:
    1. Vérifie que l'email n'est pas déjà utilisé
    2. Hache le mot de passe
    3. Crée l'utilisateur avec 50 crédits gratuits
    4. Génère un token JWT pour connexion automatique
    
    Args:
        user_data: Les données d'inscription (email, mot de passe)
        db: La session de base de données
        
    Returns:
        Un token d'authentification et les informations de l'utilisateur
        
    Raises:
        HTTPException 400: Si l'email est déjà utilisé
    """
    # Vérifier si l'email existe déjà
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cet email est déjà utilisé"
        )
    
    # Créer le nouvel utilisateur
    new_user = User(
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
        remaining_credits=50,  # Crédits gratuits à l'inscription
        signup_date=datetime.utcnow(),
        is_active=True
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Générer un token pour connexion automatique
    access_token = create_access_token(data={"sub": new_user.id})
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse.from_orm(new_user)
    )


@router.post("/login", response_model=TokenResponse)
def login_user(credentials: UserLogin, db: Session = Depends(get_db)):
    """
    Connexion d'un utilisateur existant.
    
    Processus:
    1. Vérifie que l'email existe
    2. Vérifie que le mot de passe est correct
    3. Génère un token JWT
    
    Args:
        credentials: Les identifiants de connexion (email, mot de passe)
        db: La session de base de données
        
    Returns:
        Un token d'authentification et les informations de l'utilisateur
        
    Raises:
        HTTPException 401: Si les identifiants sont incorrects
    """
    # Rechercher l'utilisateur par email
    user = db.query(User).filter(User.email == credentials.email).first()
    
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Compte désactivé"
        )
    
    # Générer un token
    access_token = create_access_token(data={"sub": user.id})
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=UserResponse.from_orm(user)
    )


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Récupère les informations de l'utilisateur actuellement connecté.
    
    Route protégée : nécessite un token JWT valide.
    
    Args:
        current_user: L'utilisateur authentifié (injecté par la dépendance)
        
    Returns:
        Les informations de l'utilisateur
    """
    return UserResponse.from_orm(current_user)


@router.get("/credits", response_model=CreditBalance)
def get_credit_balance(current_user: User = Depends(get_current_user)):
    """
    Récupère le solde de crédits de l'utilisateur et le statut de la période d'essai.
    
    Route protégée : nécessite un token JWT valide.
    
    Args:
        current_user: L'utilisateur authentifié
        
    Returns:
        Le solde de crédits et les informations sur la période d'essai
    """
    # Calculer si la période d'essai de 14 jours est encore active
    trial_end_date = current_user.signup_date + timedelta(days=14)
    is_trial_active = datetime.utcnow() < trial_end_date
    
    days_remaining = None
    if is_trial_active:
        days_remaining = (trial_end_date - datetime.utcnow()).days
    
    return CreditBalance(
        remaining_credits=current_user.remaining_credits,
        is_trial_active=is_trial_active,
        days_remaining_in_trial=days_remaining
    )
