# Guide d'Installation - ImaginaStory

Ce guide vous aidera à installer et configurer ImaginaStory sur votre machine locale.

## Prérequis

- Python 3.9+
- Node.js 18+
- PostgreSQL 15+
- Git

## Installation

### 1. Cloner le projet

```bash
git clone <repository-url>
cd imaginastory
```

### 2. Configuration du Backend

```bash
cd backend

# Créer un environnement virtuel
python -m venv venv

# Activer l'environnement virtuel
# Sur macOS/Linux:
source venv/bin/activate
# Sur Windows:
venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Copier le fichier .env.example et le configurer
cp .env.example .env
# Éditer .env avec vos clés API

# Démarrer PostgreSQL (via Docker)
cd ..
docker-compose up -d db

# Créer les migrations
cd backend
python manage.py makemigrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Lancer le serveur de développement
python manage.py runserver
```

Le backend sera accessible sur http://localhost:8000

### 3. Configuration du Frontend

```bash
cd frontend

# Installer les dépendances
npm install

# Copier le fichier .env.example et le configurer
cp .env.example .env
# Éditer .env avec votre clé publique Stripe

# Lancer le serveur de développement
npm run dev
```

Le frontend sera accessible sur http://localhost:3000

## Configuration des Variables d'Environnement

### Backend (.env)

- `SECRET_KEY`: Clé secrète Django (générer avec `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`)
- `OPENAI_API_KEY`: Clé API OpenAI pour la génération d'histoires
- `STRIPE_SECRET_KEY`: Clé secrète Stripe pour les paiements
- `ORANGE_MONEY_MERCHANT_ID` et `ORANGE_MONEY_API_KEY`: Identifiants Orange Money

### Frontend (.env)

- `REACT_APP_STRIPE_PUBLIC_KEY`: Clé publique Stripe

## Structure du Projet

```
imaginastory/
├── backend/          # Application Django
│   ├── accounts/     # Gestion des utilisateurs
│   ├── stories/     # Gestion des histoires
│   ├── donations/   # Gestion des dons
│   └── dashboard/   # Tableau de bord admin
├── frontend/         # Application React
│   └── src/
│       ├── pages/   # Pages de l'application
│       ├── components/  # Composants réutilisables
│       └── contexts/    # Contextes React
└── docker-compose.yml  # Configuration PostgreSQL
```

## Prochaines Étapes

1. Configurer vos clés API (OpenAI, Stripe, Orange Money)
2. Créer des catégories d'histoires via l'admin Django
3. Tester la génération d'histoires
4. Configurer les webhooks Stripe pour la production

## Support

Pour toute question, consultez le README principal ou ouvrez une issue sur le dépôt.




