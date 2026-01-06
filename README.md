# ImaginaStory

Plateforme en ligne pour générer des histoires et comptines éducatives pour enfants avec intelligence artificielle.

## 🎯 Fonctionnalités Principales

- ✨ **Génération d'histoires avec IA** : Créez des histoires personnalisées en quelques clics
- 🎨 **Illustrations automatiques** : Chaque histoire est accompagnée d'une illustration générée par IA
- 📚 **Bibliothèque personnelle** : Sauvegardez et organisez vos histoires
- 🌍 **Multilinguisme** : Histoires disponibles en français, anglais et bambara
- 🎵 **Version audio** : Écoutez les histoires (gratuit en bambara)
- 📥 **Téléchargements** : Formats ePub et PDF disponibles
- 💝 **Système de dons** : Soutenez le projet via carte bancaire ou mobile money
- 📊 **Tableau de bord admin** : Suivez les statistiques et KPI

## 🛠 Technologies

- **Backend**: Django 4.2 + Django REST Framework
- **Frontend**: React 18 + Vite + Tailwind CSS
- **Base de données**: PostgreSQL 15
- **IA**: OpenAI (GPT-4, DALL-E)
- **Paiements**: Stripe, Orange Money, MTN Money
- **Audio**: gTTS (Google Text-to-Speech)

## 📋 Prérequis

- Python 3.9+
- Node.js 18+
- PostgreSQL 15+ (ou Docker)
- Clés API : OpenAI, Stripe (optionnel)

## 🚀 Installation Rapide

Consultez le [Guide d'Installation](INSTALLATION.md) pour les instructions détaillées.

### Installation Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configurer .env avec vos clés API
cp .env.example .env

# Démarrer PostgreSQL
cd ..
docker-compose up -d db

# Migrations
cd backend
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# Créer les catégories par défaut
python scripts/create_categories.py

# Lancer le serveur
python manage.py runserver
```

### Installation Frontend

```bash
cd frontend
npm install

# Configurer .env avec votre clé Stripe publique
cp .env.example .env

# Lancer le serveur de développement
npm run dev
```

## 📁 Structure du Projet

```
imaginastory/
├── backend/
│   ├── accounts/        # Gestion des utilisateurs
│   ├── stories/         # Gestion des histoires et génération IA
│   ├── donations/       # Gestion des dons
│   ├── dashboard/       # Tableau de bord admin
│   └── scripts/         # Scripts utilitaires
├── frontend/
│   ├── src/
│   │   ├── pages/       # Pages de l'application
│   │   ├── components/  # Composants React
│   │   └── contexts/    # Contextes (Auth, etc.)
│   └── package.json
├── docker-compose.yml   # Configuration PostgreSQL
└── README.md
```

## 🔑 Configuration

### Variables d'Environnement Backend

- `SECRET_KEY`: Clé secrète Django
- `OPENAI_API_KEY`: Clé API OpenAI (requis)
- `STRIPE_SECRET_KEY`: Clé secrète Stripe (optionnel)
- `ORANGE_MONEY_MERCHANT_ID`: ID marchand Orange Money (optionnel)

### Variables d'Environnement Frontend

- `REACT_APP_STRIPE_PUBLIC_KEY`: Clé publique Stripe (optionnel)

## 📖 Documentation

- [Guide d'Installation](INSTALLATION.md) : Instructions détaillées d'installation
- API Documentation : Disponible sur `/api/` une fois le serveur lancé

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une issue ou une pull request.

## 📝 Licence

Ce projet est sous licence MIT.

## 🙏 Remerciements

Merci à tous ceux qui soutiennent ImaginaStory et contribuent à rendre l'éducation accessible à tous les enfants.

