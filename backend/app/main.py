"""
Point d'entrée principal de l'API FastAPI.
Configure l'application, les middlewares et les routes.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models import Base
from .database import engine
from .routes import users

# Créer les tables en base de données au démarrage
Base.metadata.create_all(bind=engine)

# Initialiser l'application FastAPI
app = FastAPI(
    title="API Audit de Conformité E-invoicing",
    description="API pour l'audit de conformité et la génération de factures électroniques conformes",
    version="1.0.0"
)

# Configuration CORS pour permettre au frontend React de communiquer avec l'API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://frontend:3000"],  # URLs du frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enregistrer les routes
app.include_router(users.router)


@app.get("/")
def read_root():
    """
    Route de base pour vérifier que l'API fonctionne.
    """
    return {
        "message": "API Audit de Conformité E-invoicing",
        "version": "1.0.0",
        "status": "operational"
    }


@app.get("/health")
def health_check():
    """
    Route de santé pour les vérifications de disponibilité.
    """
    return {"status": "healthy"}
