# 🚀 Démarrer ImaginaStory - Guide Simple

## 📋 Prérequis

- ✅ Python 3.9+ (déjà installé)
- ✅ Node.js et npm
- ✅ Pas besoin de Docker (on utilise SQLite)

## 🎯 Démarrage en 2 Étapes

### Terminal 1 : Backend Django

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python scripts/create_categories.py
python manage.py runserver
```

**✅ Backend sur http://localhost:8000**

### Terminal 2 : Frontend React

```bash
cd frontend
npm install
npm run dev
```

**✅ Frontend sur http://localhost:3000**

## 🎉 C'est tout !

Ouvrez votre navigateur sur **http://localhost:3000**

## 👤 Compte Admin

- URL : http://localhost:8000/admin
- Utilisateur : celui créé avec `createsuperuser`
- Mot de passe : celui que vous avez défini

## 📝 Note

Le site utilise SQLite par défaut (pas besoin de PostgreSQL).
Pour utiliser PostgreSQL, ajoutez `USE_POSTGRES=True` dans `backend/.env`




