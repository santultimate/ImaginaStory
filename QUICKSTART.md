# 🚀 Démarrage Rapide - ImaginaStory

## Option 1 : Script Automatique (Recommandé)

```bash
./start.sh
```

Ce script va :
- ✅ Démarrer PostgreSQL avec Docker
- ✅ Configurer l'environnement Python
- ✅ Installer les dépendances
- ✅ Créer les migrations
- ✅ Créer un superutilisateur (admin/admin123)
- ✅ Créer les catégories par défaut
- ✅ Lancer Django et React

## Option 2 : Démarrage Manuel

### 1. Démarrer PostgreSQL

```bash
docker-compose up -d db
```

### 2. Backend Django

```bash
cd backend

# Créer et activer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Créer le fichier .env (si pas déjà fait)
cp .env.example .env
# Éditer .env et ajouter vos clés API

# Migrations
python manage.py makemigrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Créer les catégories
python scripts/create_categories.py

# Lancer le serveur
python manage.py runserver
```

Le backend sera sur **http://localhost:8000**

### 3. Frontend React (dans un nouveau terminal)

```bash
cd frontend

# Installer les dépendances
npm install

# Créer le fichier .env (si pas déjà fait)
cp .env.example .env

# Lancer le serveur de développement
npm run dev
```

Le frontend sera sur **http://localhost:3000**

## 📝 Accès

- **Site web** : http://localhost:3000
- **API Backend** : http://localhost:8000/api
- **Admin Django** : http://localhost:8000/admin
  - Utilisateur : `admin`
  - Mot de passe : `admin123` (ou celui que vous avez créé)

## ⚠️ Configuration Requise

### Fichier `backend/.env`

```env
SECRET_KEY=votre-clé-secrète
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=imaginastory
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
OPENAI_API_KEY=votre-clé-openai  # Optionnel pour tester sans génération IA
```

### Fichier `frontend/.env`

```env
REACT_APP_STRIPE_PUBLIC_KEY=votre-clé-stripe  # Optionnel
REACT_APP_API_URL=http://localhost:8000/api
```

## 🛑 Arrêter les Serveurs

```bash
./stop.sh
```

Ou manuellement :
- Ctrl+C dans les terminaux
- `docker-compose down` pour arrêter PostgreSQL

## 🐛 Dépannage

### Erreur de connexion à PostgreSQL
```bash
docker-compose up -d db
# Attendre quelques secondes
```

### Erreur de migration
```bash
cd backend
python manage.py makemigrations
python manage.py migrate
```

### Port déjà utilisé
- Django : Changer le port dans `python manage.py runserver 8001`
- React : Le port sera automatiquement changé par Vite

## ✅ Vérification

Une fois lancé, vous devriez voir :
- ✅ Page d'accueil sur http://localhost:3000
- ✅ API fonctionnelle sur http://localhost:8000/api
- ✅ Admin Django accessible

Bon développement ! 🎉




