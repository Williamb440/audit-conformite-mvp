# Outil d'Audit de Conformité E-invoicing

Application web complète pour l'audit de conformité et la génération de factures électroniques conformes à la réforme française de la facturation électronique.

## 🎯 Fonctionnalités du MVP

### ✅ Module Utilisateurs & Freemium (Implémenté)
- ✓ Inscription avec email/mot de passe sécurisé (bcrypt)
- ✓ Connexion avec génération de token JWT
- ✓ **50 crédits gratuits** offerts à l'inscription
- ✓ Période d'essai de **14 jours**
- ✓ Affichage du solde de crédits en temps réel
- ✓ Système de protection des routes

### 🔜 Fonctionnalités à venir
- 🔍 **Analyseur de Factures IA** (OCR + analyse de conformité)
- 📄 **Générateur de Factures Factur-X** (format conforme PPF/PDP)
- ✅ **Diagnostic de Conformité** (checklist interactive)
- 💳 **Intégration Stripe** (paiements et abonnements)

## 🏗️ Architecture Technique

### Stack Technologique
- **Backend:** Python 3.11 + FastAPI
- **Frontend:** React 18 + TypeScript
- **Base de données:** PostgreSQL 15
- **Proxy:** Nginx (Reverse Proxy)
- **Conteneurisation:** Docker + Docker Compose

### Structure du Projet

```
audit-conformite-app/
├── backend/                 # API FastAPI
│   ├── app/
│   │   ├── models.py       # Modèles SQLAlchemy (User, etc.)
│   │   ├── schemas.py      # Schémas Pydantic (validation)
│   │   ├── security.py     # Hachage, JWT
│   │   ├── database.py     # Configuration PostgreSQL
│   │   ├── dependencies.py # Dépendances FastAPI (auth)
│   │   ├── routes/
│   │   │   └── users.py    # Routes utilisateurs
│   │   └── main.py         # Point d'entrée
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/                # Application React
│   ├── src/
│   │   ├── contexts/       # Contextes React (AuthContext)
│   │   ├── services/       # Services API (axios)
│   │   ├── pages/          # Pages (Register, Login, Dashboard)
│   │   ├── components/     # Composants réutilisables
│   │   ├── styles/         # Fichiers CSS
│   │   ├── App.tsx         # Composant principal + routeur
│   │   └── index.tsx       # Point d'entrée
│   ├── public/
│   ├── Dockerfile
│   ├── package.json
│   └── tsconfig.json
│
├── proxy/                   # Reverse Proxy Nginx
│   ├── nginx.conf
│   └── Dockerfile
│
└── docker-compose.yml       # Orchestration des services
```

## 🚀 Installation et Lancement

### Prérequis
- Docker et Docker Compose installés
- Ports 80, 3000, 5432, 8000 disponibles

### Lancement en une commande

```bash
cd audit-conformite-app
docker-compose up --build
```

### Accès à l'application
- **Interface utilisateur:** http://localhost
- **API Backend:** http://localhost/api
- **Documentation API (Swagger):** http://localhost/api/docs

## 🔐 Sécurité

- ✓ Mots de passe hachés avec bcrypt (salt automatique)
- ✓ Authentification JWT (tokens signés)
- ✓ Proxy Nginx pour isoler le backend
- ✓ Validation stricte des données (Pydantic)
- ✓ Protection CORS configurée
- ✓ Variables d'environnement pour les secrets

## 💳 Modèle de Crédits

| Action | Coût en Crédits |
|--------|-----------------|
| Analyse d'une facture (OCR + IA) | 10 crédits |
| Génération d'une facture Factur-X | 5 crédits |
| Génération d'une recommandation IA | 2 crédits |
| Diagnostic de conformité | Gratuit |

### Offre Freemium
- **50 crédits gratuits** à l'inscription
- Période d'essai de **14 jours**
- Possibilité de recharger ou de passer à un abonnement

## 📊 Base de Données

### Table `users`
```sql
- id (INTEGER, PRIMARY KEY)
- email (VARCHAR, UNIQUE)
- hashed_password (VARCHAR)
- remaining_credits (INTEGER, DEFAULT 50)
- signup_date (TIMESTAMP)
- is_active (BOOLEAN, DEFAULT TRUE)
- created_at (TIMESTAMP)
- updated_at (TIMESTAMP)
```

## 🧪 Tests

Les tests unitaires sont écrits pour les fonctions critiques :
- Hachage et vérification des mots de passe
- Génération et validation des tokens JWT
- Décompte des crédits
- Validation des données d'entrée

## 📝 Prochaines Étapes

1. ✅ ~~Module Utilisateurs & Freemium~~ (Terminé)
2. 🔄 Intégration Google Cloud Vision API (OCR)
3. 🔄 Développement de l'analyseur de factures
4. 🔄 Création du générateur Factur-X
5. 🔄 Implémentation du diagnostic de conformité
6. 🔄 Intégration Stripe pour les paiements

## 📄 Licence

Propriétaire - Tous droits réservés

## 👨‍💻 Développé par

Manus AI - Assistant de développement autonome
