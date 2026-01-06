#!/bin/bash

# Script de démarrage pour ImaginaStory

echo "🚀 Démarrage d'ImaginaStory..."
echo ""

# Couleurs
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Vérifier si PostgreSQL est en cours d'exécution
echo -e "${BLUE}📦 Vérification de PostgreSQL...${NC}"
if ! docker ps | grep -q postgres; then
    echo -e "${YELLOW}⚠️  Démarrage de PostgreSQL avec Docker...${NC}"
    docker-compose up -d db
    echo "Attente de 5 secondes pour que PostgreSQL démarre..."
    sleep 5
else
    echo -e "${GREEN}✓ PostgreSQL est déjà en cours d'exécution${NC}"
fi

# Backend
echo ""
echo -e "${BLUE}🐍 Configuration du backend Django...${NC}"
cd backend

# Vérifier si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo -e "${YELLOW}⚠️  Création de l'environnement virtuel...${NC}"
    python3 -m venv venv
fi

# Activer l'environnement virtuel
source venv/bin/activate

# Installer les dépendances si nécessaire
if [ ! -f "venv/.installed" ]; then
    echo -e "${YELLOW}📦 Installation des dépendances Python...${NC}"
    pip install -r requirements.txt
    touch venv/.installed
fi

# Vérifier si .env existe
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  Création du fichier .env...${NC}"
    cat > .env << EOF
SECRET_KEY=$(python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=imaginastory
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
OPENAI_API_KEY=your-openai-api-key-here
STRIPE_PUBLIC_KEY=
STRIPE_SECRET_KEY=
ORANGE_MONEY_MERCHANT_ID=
ORANGE_MONEY_API_KEY=
EOF
    echo -e "${YELLOW}⚠️  N'oubliez pas de configurer vos clés API dans backend/.env${NC}"
fi

# Migrations
echo -e "${BLUE}🔄 Application des migrations...${NC}"
python manage.py makemigrations
python manage.py migrate

# Créer un superutilisateur si nécessaire
echo ""
echo -e "${BLUE}👤 Vérification du superutilisateur...${NC}"
python manage.py shell << EOF
from accounts.models import User
if not User.objects.filter(is_superuser=True).exists():
    print("Création d'un superutilisateur...")
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superutilisateur créé: admin / admin123")
else:
    print("Superutilisateur existe déjà")
EOF

# Créer les catégories
if [ -f "scripts/create_categories.py" ]; then
    echo -e "${BLUE}📚 Création des catégories...${NC}"
    python scripts/create_categories.py
fi

# Démarrer le serveur Django en arrière-plan
echo ""
echo -e "${GREEN}✅ Démarrage du serveur Django sur http://localhost:8000${NC}"
python manage.py runserver &
DJANGO_PID=$!
echo $DJANGO_PID > ../.django_pid

cd ..

# Frontend
echo ""
echo -e "${BLUE}⚛️  Configuration du frontend React...${NC}"
cd frontend

# Installer les dépendances si nécessaire
if [ ! -d "node_modules" ]; then
    echo -e "${YELLOW}📦 Installation des dépendances Node.js...${NC}"
    npm install
fi

# Vérifier si .env existe
if [ ! -f ".env" ]; then
    echo -e "${YELLOW}⚠️  Création du fichier .env...${NC}"
    cat > .env << EOF
REACT_APP_STRIPE_PUBLIC_KEY=
REACT_APP_API_URL=http://localhost:8000/api
EOF
fi

# Démarrer le serveur de développement
echo ""
echo -e "${GREEN}✅ Démarrage du serveur React sur http://localhost:3000${NC}"
echo ""
echo -e "${GREEN}🎉 ImaginaStory est maintenant accessible !${NC}"
echo ""
echo -e "${BLUE}📝 URLs importantes:${NC}"
echo -e "   Frontend: ${GREEN}http://localhost:3000${NC}"
echo -e "   Backend API: ${GREEN}http://localhost:8000/api${NC}"
echo -e "   Admin Django: ${GREEN}http://localhost:8000/admin${NC}"
echo -e "   (admin / admin123)"
echo ""
echo -e "${YELLOW}⚠️  Pour arrêter les serveurs, utilisez: ./stop.sh${NC}"
echo ""

npm run dev




